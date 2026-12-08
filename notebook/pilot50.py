"""Hỗ trợ kiểm kê/xuất pilot; ý nghĩa, vai và nhãn do agent đọc từng bản chỉ định.

Không dùng từ khóa xác nhận yêu cầu/nhãn. Lưu checkpoint theo document_id,
không ghi đè nguồn hoặc tự xác nhận kiểm tra của người.
"""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter, defaultdict
import argparse
import csv
import hashlib
import json
import sys
import unicodedata

ROOT=Path(__file__).resolve().parents[1]
FLAGS={'review_status':'draft','training_ready':False}
FIELDS=['plaintiff_statements','defendant_statements','other_statements','evidence','agreed_facts','request']
ROLE_KEYS={'p':'plaintiff_statements','d':'defendant_statements','o':'other_statements','e':'evidence','a':'agreed_facts'}


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def read(path):return json.loads(path.read_text(encoding='utf-8'))
def dump(path,value):
    temporary=path.with_suffix(path.suffix+'.tmp')
    temporary.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    temporary.replace(path)
def csv_out(path,rows,keys):
    with path.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(rows)
def jsonl(path,rows):
    with path.open('w',encoding='utf-8',newline='\n') as f:
        for row in rows:f.write(json.dumps(row,ensure_ascii=False)+'\n')


def inventory():
    records=[];errors=[];ids=defaultdict(list);raw_hashes=defaultdict(list);norm_hashes=defaultdict(list)
    source=ROOT/'dataset/dataset.jsonl'
    for n,line in enumerate(source.open(encoding='utf-8'),1):
        try:
            if not line.strip():raise ValueError('Dòng trống')
            r=json.loads(line)
            if not isinstance(r,dict):raise ValueError('Bản ghi không phải object')
            s=r['source_record'];doc=s['doc_name'];raw=s['markdown']
            if not isinstance(doc,str) or not doc or Path(doc).name!=doc:raise ValueError('Mã nguồn không hợp lệ')
            if not isinstance(raw,str) or not raw.strip():raise ValueError('Thiếu toàn văn')
            path=ROOT/'dataset/markdown'/f'{doc}.md'
            if path.read_bytes().decode('utf-8')!=raw:raise ValueError('Markdown và JSONL không khớp')
            digest=sha(path);ids[doc].append(digest);raw_hashes[digest].append(doc)
            normalized=' '.join(unicodedata.normalize('NFC',raw).split())
            norm_hashes[hashlib.sha256(normalized.encode('utf-8')).hexdigest()].append(doc)
            records.append((n,doc,r))
        except (ValueError,KeyError,TypeError,OSError) as exc:errors.append(dict(line=n,error=str(exc)))
    return records,dict(total_records=len(records),read_errors=errors,
        duplicate_ids={k:v for k,v in ids.items() if len(v)>1},
        conflicting_ids={k:v for k,v in ids.items() if len(set(v))>1},
        exact_duplicate_groups=[v for v in raw_hashes.values() if len(v)>1],
        normalized_duplicate_groups=[v for v in norm_hashes.values() if len(v)>1],
        normalization='Unicode NFC và khoảng trắng; không bỏ dấu/số/dấu câu.',
        near_duplicate_and_same_dispute_review='Chưa xác nhận toàn bộ nhóm cùng vụ; không dùng pilot làm test cuối.')


def init():
    records,checks=inventory()
    if checks['read_errors'] or checks['duplicate_ids']:raise RuntimeError(json.dumps(checks,ensure_ascii=False))
    stamp=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S_%fZ')
    out=ROOT/'dataset/pilot_50'/stamp;out.mkdir(parents=True,exist_ok=False)
    for name in ['annotations','reading']:(out/name).mkdir()
    assignment=ROOT/'reports/phan_cong_1000_20261208T072611_194360Z/nguoi_Viet.csv'
    with assignment.open(encoding='utf-8-sig',newline='') as f:
        own={r['document_id'] for r in csv.DictReader(f) if r['my_role']=='chia_truong'}
    candidates=sorted([r for _,d,r in records if d in own],key=lambda r:(len(r['source_record']['markdown']),r['source_record']['doc_name']))
    chosen=[]
    for q,count in enumerate([13,13,12,12]):
        group=sorted(candidates[q*len(candidates)//4:(q+1)*len(candidates)//4],key=lambda r:int(r['source_record']['doc_name']))
        for i in range(count):chosen.append(dict(document_id=group[(2*i+1)*len(group)//(2*count)]['source_record']['doc_name'],length_stratum=q+1))
    cfg=dict(run_id=stamp,selection=chosen,rejected=[],
             selection_method='Từ phần Viet chia trường: bốn tầng độ dài 13/13/12/12; lấy cách đều theo thứ tự mã nguồn trong từng tầng, trước khi xem nhãn. Kiểm tra nội dung và thay bản ngoài phạm vi.',
             inventory=checks,source_sha256=sha(ROOT/'dataset/dataset.jsonl'),
             guide_sha256={p:sha(ROOT/p) for p in ['README.md','AGENTS.md','rule.md']},
             source_snapshot={f'dataset/markdown/{d}.md':sha(ROOT/f'dataset/markdown/{d}.md') for _,d,_ in records},
             status='in_progress',**FLAGS)
    dump(out/'run_manifest.json',cfg)
    csv_out(out/'read_errors.csv',checks['read_errors'],['line','error'])
    print(out.relative_to(ROOT).as_posix())
    return out


def export(out):
    manifest=read(out/'run_manifest.json')
    assert sha(ROOT/'dataset/dataset.jsonl')==manifest['source_sha256']
    for p,h in manifest['guide_sha256'].items():assert sha(ROOT/p)==h,p
    record_map={d:(n,r) for n,d,r in inventory()[0]}
    documents=[];samples=[];labels=[];unresolved=[];checklist=[];selection=[]
    for choice in manifest['selection']:
        doc=choice['document_id'];path=out/'annotations'/f'{doc}.json'
        if not path.exists():
            selection.append(dict(document_id=doc,length_stratum=choice['length_stratum'],selection_status='pending_content_review',reason='Ứng viên theo cấu hình chọn trước nhãn.',sample_count=0,**FLAGS));continue
        spec=read(path)
        review_path=out/'second_pass'/f'{doc}.json'
        if review_path.exists():
            second=read(review_path)
            assert second['document_id']==doc and second['notes']
            spec.update(second.get('corrections',{}))
            spec['requests']=[r for i,r in enumerate(spec['requests']) if i not in second.get('remove_request_indices',[])]
            spec['agent_review_status']='second_pass_source_checked'
            spec['second_pass_notes']=second['notes']
        raw=(ROOT/f'dataset/markdown/{doc}.md').read_bytes().decode('utf-8')
        lines=raw.splitlines(keepends=True);offsets=[0]
        for line in lines:offsets.append(offsets[-1]+len(line))
        roles=['mixed_unknown']*len(lines)
        previous=1
        for a,b,role in spec['sections']:
            assert a==previous and a<=b<=len(lines),(doc,a,b,previous)
            roles[a-1:b]=[role]*(b-a+1);previous=b+1
        assert previous==len(lines)+1,(doc,previous,len(lines))
        segments=[dict(document_id=doc,segment_id=f'{doc}:D{i+1:05d}',text=text,role=roles[i],
                       start=offsets[i],end=offsets[i+1],line=i+1,**FLAGS) for i,text in enumerate(lines)]
        def quote(ref,input_only=False):
            a,b=ref;assert 1<=a<=b<=len(lines),(doc,ref)
            if input_only:assert all(r in ['plaintiff_statement','defendant_statement','other_statement'] for r in roles[a-1:b]),(doc,ref,roles[a-1:b])
            return dict(text=''.join(lines[a-1:b]),text_type='quote',source_refs=[s['segment_id'] for s in segments[a-1:b]],start=offsets[a-1],end=offsets[b],start_line=a,end_line=b)
        fields={key:[] for key in FIELDS[:-1]}
        for key,field in ROLE_KEYS.items():
            for part in spec.get(key,[]):
                speaker,ref=part[:2];q=quote(ref,True)
                entry=dict(text=q['text'],text_type='quote',source_refs=q['source_refs'])
                if key=='e':entry.update(reported_by=speaker,availability=part[2],document_type=None)
                else:entry['speaker']=speaker
                fields[field].append(entry)
        source_line,record=record_map[doc]
        document=dict(document_id=doc,case_id=None,metadata=dict(source_jsonl_line=source_line,
           source_record_metadata={k:v for k,v in record['source_record'].items() if k in ['official_document_id','issued_date','court','instance_level','web_url','pdf_url']},
           source_metadata_verified=False,scope_note=spec['scope']),
           participants=[dict(role=p[0],quote=quote(p[1])) for p in spec.get('participants',[])],
           source_segments=segments,prediction_cutoff=spec.get('cutoff','Thông tin và yêu cầu trước phát biểu VKS, trước nghị án sơ thẩm; tái dựng từ bản án công bố.'),
           prosecutor_opinion=[quote([a,b]) for a,b,r in spec['sections'] if r=='prosecutor_opinion'],
           court_reasoning=[quote([a,b]) for a,b,r in spec['sections'] if r=='court_reasoning'],
           court_decision=[quote([a,b]) for a,b,r in spec['sections'] if r=='court_decision'],
           review=dict(agent_review_status=spec.get('agent_review_status','first_pass_prepared'),human_review_completed=False,**FLAGS),**FLAGS)
        documents.append(document)
        review=[f'# Đối chiếu {doc}','','**CÓ ĐÁP ÁN — không dùng toàn bộ file làm input dự đoán.**','',
                'review_status: draft; training_ready: false. Không phải E1/E2 mù đáp án.',spec['scope'],'',
                '## Cấu trúc nguồn','']
        for a,b,role in spec['sections']:review.append(f'- L{a}–L{b}: {role}')
        for index,r in enumerate(spec['requests'],1):
            sid=f'{doc}_R{index:02d}';rq=r['request']
            request={key:rq[key] for key in ['claimant','respondents','claim_type','text','condition','status']}
            assert request['claim_type'] in ['main_claim','counterclaim','independent_claim','unknown']
            assert request['status'] in ['maintained','withdrawn','modified','unknown']
            request_quotes=[quote(ref,True) for ref in r['refs']]
            request['source_refs']=list(dict.fromkeys(s for q in request_quotes for s in q['source_refs']))
            inp=dict(sample_id=sid,document_id=doc,case_id=None,source_version=manifest['run_id'],input={**fields,'request':request},
                     prediction_cutoff=document['prediction_cutoff'],review=dict(agent_review_status=spec.get('agent_review_status','first_pass_prepared'),human_review_completed=False,notes=spec.get('notes',[]),**FLAGS),**FLAGS)
            target=r['target'];assert target['label'] in [None,'accepted','partially_accepted','not_accepted']
            decision=[quote(ref) for ref in r.get('decision',[])]
            for ref in r.get('decision',[]):assert all(roles[i]=='court_decision' for i in range(ref[0]-1,ref[1]))
            if target['label'] is not None:assert decision
            answer=dict(sample_id=sid,document_id=doc,source_version=manifest['run_id'],target=target,
                 annotation_evidence=dict(request_quote=request_quotes,decision_quote=decision,mapping_explanation=r['mapping']),
                 review=dict(agent_review_status=spec.get('agent_review_status','first_pass_prepared'),human_review_completed=False,**FLAGS),**FLAGS)
            samples.append(inp);labels.append(answer)
            review+=['',f'## {sid}: {request["text"]}','',f'Chủ thể: {request["claimant"]}; bị yêu cầu: {request["respondents"]}.',
                f'Loại: {request["claim_type"]}; trạng thái: {request["status"]}; điều kiện: {request["condition"]}.','',
                f'Nhãn đề xuất: {target["label"]}; disposition: {target["disposition"]}.',r['mapping'],'']
            for field,items in inp['input'].items():
                review+=['### '+field,'']
                if field=='request':review+=[request['text'],''];continue
                if not items:review+=['[] — không có mục được xác lập riêng trong bản nháp; xem ghi chú.','']
                for entry in items:
                    review += [str(entry.get('speaker',entry.get('reported_by')))+'; '+', '.join(entry['source_refs']),'']
                    if field=='evidence':review += ['availability: '+entry['availability'],'']
                    review += ['> '+t for t in entry['text'].splitlines()];review+=['']
            for title,quotes in [('Yêu cầu nguyên văn',request_quotes),('Quyết định nguyên văn',decision)]:
                review+=['### '+title,'']
                if not quotes:review+=['Chưa ghép được quyết định riêng; không thay bằng VKS hoặc nhận định.','']
                for q in quotes:review += [f'L{q["start_line"]}–L{q["end_line"]}: '+', '.join(q['source_refs']),'',*['> '+t for t in q['text'].splitlines()],'']
            if target['label'] is None:unresolved.append(dict(document_id=doc,sample_id=sid,category='null_label',detail=r['mapping'],**FLAGS))
        review+=['## Điểm cần rà soát','']
        for note in spec.get('notes',[]):
            review+=['- '+note];unresolved.append(dict(document_id=doc,sample_id='',category='document_note',detail=note,**FLAGS))
        review+=['','## Tự kiểm tra lần hai','',*spec.get('second_pass_notes',['Chưa hoàn tất lượt đối chiếu lần hai.']),'',f'[Nguồn Markdown](../../../../dataset/markdown/{doc}.md)','']
        (out/'reading'/f'{doc}.md').write_text('\n'.join(review),encoding='utf-8')
        selection.append(dict(document_id=doc,length_stratum=choice['length_stratum'],selection_status='selected_agent_read',reason=spec['scope'],sample_count=len(spec['requests']),**FLAGS))
        checklist.append(dict(document_id=doc,source_quote_checks='passed',agent_review_status=spec.get('agent_review_status','first_pass_prepared'),
            semantic_review_notes=' | '.join(spec.get('second_pass_notes',[])),human_reviewer='',human_review_completed=False,**FLAGS))
    for rejection in manifest.get('rejected',[]):selection.append(dict(document_id=rejection['document_id'],length_stratum=rejection.get('length_stratum',''),selection_status='excluded',reason=rejection['reason'],sample_count=0,**FLAGS))
    jsonl(out/'documents_segmented.jsonl',documents);jsonl(out/'claim_samples_draft.jsonl',samples);jsonl(out/'labels_draft.jsonl',labels)
    csv_out(out/'pilot_manifest.csv',selection,['document_id','length_stratum','selection_status','reason','sample_count',*FLAGS])
    csv_out(out/'review_checklist.csv',checklist,['document_id','source_quote_checks','agent_review_status','semantic_review_notes','human_reviewer','human_review_completed',*FLAGS])
    csv_out(out/'unresolved_cases.csv',unresolved,['document_id','sample_id','category','detail',*FLAGS])
    manifest.update(documents_processed=len(documents),request_samples=len(samples),labels=dict(Counter('null' if a['target']['label'] is None else a['target']['label'] for a in labels)),
        second_pass_completed=sum(d['review']['agent_review_status']=='second_pass_source_checked' for d in documents),
        unresolved_items=len(unresolved),builder_sha256=sha(Path(__file__)),status='complete' if len(documents)==50 and all(d['review']['agent_review_status']=='second_pass_source_checked' for d in documents) else 'in_progress')
    dump(out/'run_manifest.json',manifest)
    null_reasons=Counter(a['target']['disposition'] for a in labels if a['target']['label'] is None)
    per_doc=Counter(x['document_id'] for x in samples)
    report=['# Báo cáo pilot 50 bản án đất đai sơ thẩm','',
        f'Run: `{manifest["run_id"]}`. Trạng thái: **{manifest["status"]}**. Mọi bản ghi giữ `review_status=draft`, `training_ready=false`.','',
        '## Số lượng','',
        f'- Tài liệu đã đọc và chia nháp: {len(documents)}/50 (thay thế 3 bản không phù hợp, xem pilot_manifest.csv).',
        '- Nhóm tranh chấp (case_id): chưa xác nhận; mỗi tài liệu được coi là một đơn vị tài liệu, không khẳng định là vụ độc lập.',
        f'- Yêu cầu/mẫu nháp: {len(samples)} (trung bình {len(samples)/max(1,len(documents)):.2f} mẫu/bản; nhiều nhất {max(per_doc.values())}).',
        f'- Nhãn đề xuất: {json.dumps(manifest["labels"],ensure_ascii=False)}.',
        f'- Nhãn null có disposition riêng: {sum(null_reasons.values())} mẫu (rút/đình chỉ, phạm vi chưa khớp, kiến nghị hành chính, thỏa thuận...).',
        f'- Mục cần rà soát trong unresolved_cases.csv: {len(unresolved)}.','',
        '## Cách chọn','',manifest['selection_method'],'',
        '## Kiểm tra',' ',
        '- Lượt hai là agent tự đối chiếu với nguồn, không phải hai người gán nhãn độc lập, không phải kiểm tra của người.',
        '- Kiểm tra kỹ thuật: JSON/JSONL, ID, ghép sample-label theo sample_id, source_refs, quote và offset khớp nguồn, vai trò đoạn của input chỉ là lời trình bày. Quét từ khóa không chứng minh hết lộ đáp án; vẫn cần người đọc.',
        '- Đã sửa khoảng trắng bị mất trong chuỗi diễn giải của agent (request.text, mapping, notes): log trong `agent_text_spacing_repair_log*.csv`, `agent_edits_log.csv`; bản trước khi sửa trong `annotations_before_*`. Một số chuỗi mapping/notes còn dính chữ; không ảnh hưởng quote nguồn.',
        '- Đã bỏ ứng viên R02 của 474640 (chỉ ủng hộ cùng yêu cầu), bỏ cụm tổng 5,60m² khỏi request.text của 1660704 vì chỉ có ở nhận định, và thêm source_refs cho 7 yêu cầu.','',
        '## Giới hạn','',
        '- Đây là dữ liệu phát triển phương pháp, không dùng làm test cuối; không phải kết quả E1/E2 mù đáp án.',
        '- Nhiều nhãn null là có chủ ý khi quyết định không ghép được yêu cầu tại prediction_cutoff.',
        '- Chưa có người xác nhận nguồn, vai, yêu cầu hay nhãn.','',
        'Xem reading/ để đối chiếu từng bản (có đáp án, không dùng làm input) và unresolved_cases.csv để xem vấn đề.','']
    (out/'pilot_report.md').write_text(chr(10).join(report),encoding='utf-8')

if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    parser=argparse.ArgumentParser();parser.add_argument('action',choices=['init','export']);parser.add_argument('--run')
    args=parser.parse_args()
    if args.action=='init':init()
    else:export(ROOT/args.run)
