# Quy tắc chia trường bản án cho nhóm nghiên cứu

**Phiên bản:** 1.0 — 08/12/2026.  
**Phạm vi:** chuẩn bị và rà soát pilot; không phải hướng dẫn chia train/validation/test.  
**Trạng thái:** quy ước làm việc cần kiểm tra trên pilot trước khi mở rộng.

> Mỗi thông tin phải trả lời được: ai nói, nói điều gì, nằm ở đâu trong nguồn và có được dùng trước thời điểm dự đoán không?

## 1. Mục tiêu

Nhóm tổ chức nội dung bản án để dự đoán kết quả sơ thẩm đối với từng yêu cầu trong tranh chấp đất đai Việt Nam. Không gom mọi lời trình bày thành sự thật đã được chứng minh. Không lấy đánh giá của tòa để làm dữ kiện dự đoán chính kết quả của tòa.

Một bản án có thể tạo nhiều mẫu. Mỗi mẫu ứng với một yêu cầu có phạm vi giải quyết xác định, không phải mỗi đoạn có từ “yêu cầu”.

## 2. Hai lớp thông tin cần lưu

| Lớp | Nội dung | Mục đích |
|---|---|---|
| Tài liệu nguồn | Metadata, người tham gia, toàn văn có mã đoạn, các phần của bản án | Bảo toàn và đối chiếu |
| Mẫu dự đoán | Sáu trường input, yêu cầu cụ thể; đáp án được lưu riêng | Chuẩn bị đầu vào và đánh giá |

Không xóa nhận định hoặc quyết định khỏi bản gốc. Chỉ loại chúng khỏi input của thiết lập dự đoán chính.

## 3. Bước 1 — Đọc và phân đoạn tài liệu

Đọc toàn bộ để xác định cấu trúc; không chỉ cắt bằng tiêu đề.

| Phần | Cách xử lý |
|---|---|
| Tòa, số hiệu, ngày, loại tranh chấp | Lưu metadata |
| Đương sự, đại diện, nhân chứng | Lưu participants, xác định vai trò |
| Lời trình bày và tài liệu được mô tả | Nguồn ứng viên cho input, cần kiểm tra nội dung |
| Phát biểu Viện kiểm sát | Lưu prosecutor_opinion riêng |
| Nhận định của tòa | Lưu court_reasoning riêng |
| Quyết định | Lưu court_decision riêng để ghép nhãn |
| Án phí, kháng cáo, thi hành án | Giữ nguồn; không đưa vào dự đoán yêu cầu nội dung |
| Phần pha trộn/chưa xác định | Gắn cờ và rà soát trước khi dùng |

Gắn mã đoạn ổn định như D001, D002. Mã luôn đi cùng document_id. Giữ nguyên text của từng đoạn. Chỉ ghi trang hoặc offset nếu đã xác định và kiểm tra được; không tự tạo vị trí.

## 4. Bước 2 — Xác định phạm vi đầu vào

Thiết lập chính dùng thông tin và yêu cầu có trước phát biểu VKS, trước nghị án sơ thẩm, được tái dựng từ bản án công bố. Không mô tả đây là toàn bộ hồ sơ thực tế trước xét xử.

- Loại khỏi input ý kiến VKS, nhận định, quyết định và kết quả xét xử được kể lại ở bất kỳ phần nào.
- Không lấy câu “không có căn cứ”, “đã chứng minh” hoặc “cần chấp nhận” từ đánh giá của tòa/VKS rồi viết lại thành dữ kiện.
- Tiêu đề “Nội dung vụ án” không bảo đảm mọi câu bên dưới đều được dùng: có thể chứa đề nghị VKS hoặc kết quả trước đó.
- Nếu có dữ kiện được kể ở vị trí khác nhưng rõ ràng có trước cutoff, kiểm tra nguồn và vai trò trước khi giữ. Vị trí trang không tự xác định thời điểm thông tin.
- Nếu yêu cầu thay đổi sau cutoff hoặc không xác định được ranh giới, ghi chú; không ghép yêu cầu cũ với kết quả của yêu cầu mới như cùng một đối tượng.
- Trong thực nghiệm trích xuất chính thức, LLM chỉ nhận nguồn đã được cho phép. Người/agent đọc toàn văn để chuẩn bị tham chiếu không được mô tả là model trích xuất mù đáp án.

## 5. Bước 3 — Chia input thành sáu trường

### 5.1. plaintiff_statements — Lời nguyên đơn

Giữ lời trình bày, khẳng định, lập luận, diễn biến và lịch sử yêu cầu của nguyên đơn liên quan đến tranh chấp.

- Viết rõ “bà A trình bày”, “ông B cho rằng” khi đó là lời của một bên.
- Không tự biến lời khai thành kết luận khách quan.
- Lời người đại diện được ghi rõ người phát biểu và người được đại diện khi nguồn cho biết.

**Ví dụ giả định:** nguồn ghi “Bà A cho rằng ông B lấn 50 m²”. Trích “Bà A cho rằng ông B lấn 50 m²”; không viết “Ông B đã lấn 50 m²”.

### 5.2. defendant_statements — Lời bị đơn

Giữ lời giải thích, thừa nhận, phản đối và lập luận của bị đơn.

- Thừa nhận việc nào chỉ áp dụng cho việc đó.
- Không đồng ý yêu cầu không đồng nghĩa yêu cầu chắc chắn bị bác.
- Không bỏ lời phản đối chỉ vì đã giữ lời nguyên đơn.

**Ví dụ bản án hụi:** bà A thừa nhận từng chơi hụi với bà M nhưng phủ nhận dây ngày 15/7/2015. Phải giữ cả hai vế; không viết “bà A thừa nhận dây hụi đang tranh chấp”.

### 5.3. other_statements — Lời người khác

Giữ nội dung phát biểu thực sự được mô tả của người liên quan, nhân chứng hoặc đại diện cơ quan; ghi đúng tên/vai trò.

- Chỉ có tên nhân chứng hoặc tình trạng có mặt/vắng mặt: lưu participants, không tạo lời khai.
- UBND trình bày hoặc đề nghị xử lý: giữ rõ là ý kiến UBND, không phải quyết định của tòa.
- Chưa rõ ai nói: ghi speaker = null và đưa vào rà soát; không ép sang lời nguyên đơn/bị đơn.

### 5.4. evidence — Chứng cứ/tài liệu được viện dẫn hoặc mô tả

Giữ hợp đồng, giấy chứng nhận, biên bản đo đạc, thẩm định, nguồn lời khai hoặc tài liệu khác được nguồn đề cập. Không tự kết luận chúng xác lập quyền hoặc nghĩa vụ.

| availability | Cách hiểu |
|---|---|
| mentioned_only | Phần nguồn được phép chỉ nhắc đến, không mô tả nội dung cụ thể |
| content_described | Phần nguồn được phép mô tả nội dung cụ thể |
| unknown | Chưa xác định được mức thông tin |

- Ghi reported_by để biết ai viện dẫn/mô tả.
- mentioned_only không có nghĩa tài liệu không tồn tại hoặc chưa nộp trong hồ sơ.
- content_described không có nghĩa tài liệu xác thực, hợp pháp hoặc đủ chứng minh.
- Một bên viện dẫn nhân chứng chưa tương đương có lời khai xác nhận.
- Không đưa kết luận đánh giá chứng cứ của tòa vào evidence.

**Ví dụ:** “Bà M viện dẫn sổ hụi” → mentioned_only nếu phần đầu vào không mô tả nội dung sổ. Không viết “Sổ hụi xác nhận bà A nợ tiền”.

### 5.5. agreed_facts — Dữ kiện được cùng thừa nhận

Chỉ ghi khi nguồn thể hiện rõ các bên liên quan cùng thừa nhận sự kiện cụ thể, đúng phạm vi.

- Không suy ra từ im lặng, bản tóm tắt không ghi phản đối hoặc nhận định của tòa.
- Một bên thừa nhận không tự động thành mọi bên thừa nhận.
- Nếu nguồn chỉ ghi một số bên, giữ rõ ai thừa nhận; không mở rộng sang bên khác.
- Không chắc chắn thì giữ phát biểu trong trường của người nói và để agreed_facts = [].

**Ví dụ giả định:** “Hai bên đều thừa nhận đã ký giấy ngày X” có thể là agreed_fact về việc ký giấy. Không suy ra giấy có hiệu lực hoặc đã thanh toán đủ.

### 5.6. request — Yêu cầu cụ thể cần dự đoán

Ghi chủ thể, người bị yêu cầu, nội dung, điều kiện, trạng thái và nguồn.

```json
{
  "claimant": null,
  "respondents": [],
  "claim_type": "unknown",
  "text": null,
  "condition": null,
  "status": "unknown",
  "source_refs": []
}
```

- claim_type: main_claim / counterclaim / independent_claim / unknown.
- status: maintained / withdrawn / modified / unknown. Chỉ điền khi nguồn hỗ trợ; không giả định đã xác nhận tại phiên tòa.
- condition: giữ đúng điều kiện dự phòng; không tự khẳng định điều kiện đã xảy ra. Nếu không rõ có điều kiện hay không, ghi review note.
- Không tự thêm lãi, bồi thường hoặc nghĩa vụ không được yêu cầu.
- Lưu lịch sử sửa/rút trong lời trình bày và ghi chú; request thể hiện đúng yêu cầu tại cutoff.
- Phản tố không làm đổi vai trò tố tụng gốc: bị đơn vẫn ở defendant_statements; request.claimant là người đưa phản tố.

## 6. Mẫu cấu trúc mỗi mục nội dung

Với lời trình bày:

```json
{
  "speaker": "Chủ thể trong nguồn",
  "text": "Nội dung được diễn giải trung thành",
  "source_refs": ["D001"]
}
```

Với evidence:

```json
{
  "document_type": "Loại tài liệu hoặc null",
  "reported_by": "Chủ thể viện dẫn hoặc mô tả",
  "text": "Nội dung nguồn cho phép xác định",
  "availability": "mentioned_only",
  "source_refs": ["D002"]
}
```

Các giá trị trên là minh họa schema, không phải dữ kiện thật. Năm trường đầu là danh sách; request là object của một mẫu. Có thể dùng cùng đoạn nguồn cho nhiều vai trò phù hợp, nhưng không coi đó là các chứng cứ độc lập hoặc lặp toàn bộ nội dung không cần thiết.

Không bắt buộc tách thêm từng tên thửa đất, ngày, số tiền, diện tích thành trường riêng. Giữ chúng chính xác trong text; chỉ thêm thuộc tính chuyên biệt khi nhóm thống nhất có mục đích rõ.

## 7. Bước 4 — Xác định mẫu theo yêu cầu

1. Liệt kê yêu cầu và diễn biến thay đổi/rút.
2. Phân biệt yêu cầu chính, phản tố và yêu cầu độc lập.
3. Xác định chủ thể, đối tượng và kết quả có thể đối chiếu riêng.
4. Tạo sample_id riêng cho mỗi yêu cầu đủ rõ; tất cả dẫn về cùng document_id.

Không chia chỉ theo số câu hoặc từ khóa. Không tách mỗi khoản tiền thành mẫu khi chúng tạo một tổng yêu cầu được quyết định chung. Không tạo mẫu án phí nếu nhiệm vụ đang hỏi yêu cầu nội dung.

Giữ đủ ngữ cảnh chung cần thiết giữa các yêu cầu; không cắt mất thông tin chỉ vì nó cũng liên quan đến mẫu khác.

## 8. Bước 5 — Lưu nhãn và phần bị loại khỏi input

| Trường/file đối chiếu | Nội dung |
|---|---|
| prosecutor_opinion | Phát biểu VKS, không gửi vào input chính |
| court_reasoning | Nhận định của tòa, chỉ hỗ trợ rà soát |
| court_decision | Quyết định nguyên văn |
| target | Nhãn của đúng yêu cầu |
| annotation_evidence | Quote yêu cầu, quote quyết định và source_refs |

Nhãn nội dung: accepted, partially_accepted, not_accepted. Xác định từ quyết định tương ứng. Bị đơn phản đối, VKS đề nghị hoặc nhận định rời rạc không thay thế được căn cứ ghép nhãn.

Rút yêu cầu, đình chỉ hoặc không xem xét lưu disposition riêng; không tự chuyển thành not_accepted. Không ghép được thì để nhãn null và nêu lý do. Thiếu thông tin để dự đoán là trạng thái của model, không phải nhãn phán quyết thật.

Tách claim_samples_draft.jsonl khỏi labels_draft.jsonl và ghép bằng sample_id. File đọc cho người có thể chứa cả hai nhưng phải ghi rõ có đáp án. Payload model chỉ lấy trường được phép từ input.

## 9. Quy tắc nguồn và thông tin thiếu

- Giữ nguyên source_segments. Text diễn giải và quote nguyên văn là hai loại khác nhau.
- Quote phải khớp nguồn. Diễn giải phải giữ người nói, phủ định, số liệu và điều kiện.
- Không tự sửa bất nhất trong bản án; ghi cờ để đối chiếu PDF khi cần.
- Không có nội dung phù hợp thì dùng []; thuộc tính chưa xác định dùng null/unknown theo schema.
- Phân biệt “đã đọc nhưng không có” với “chưa xử lý xong” bằng review note.
- Không tự bổ sung kiến thức luật, suy luận về chứng cứ hoặc kết quả vào input.
- Metadata như có mặt/vắng mặt lưu riêng. Chỉ đưa thông tin tố tụng vào input nếu nhóm định nghĩa rõ nó thuộc phạm vi nhiệm vụ; không tự dùng làm căn cứ thắng/thua.

## 10. Ví dụ thực tế: bản án hụi 74/2017/DS-ST

Chỉ dùng làm minh họa, ngoài pilot đất đai chính.

| Trường | Nội dung cần giữ |
|---|---|
| plaintiff_statements | Bà M trình bày việc tham gia hai phần hụi, nhận tiền, ngừng đóng, đóng thay 28 triệu và yêu cầu thêm 4 triệu |
| defendant_statements | Bà A thừa nhận từng chơi hụi nhưng phủ nhận dây ngày 15/7/2015, cho rằng giới thiệu chị H |
| other_statements | [] vì phần nguồn đầu vào không mô tả cụ thể lời từng nhân chứng |
| evidence | Sổ hụi và nhân chứng do bà M viện dẫn; mentioned_only |
| agreed_facts | [] theo quy tắc thận trọng; không tự ghi hai bên thống nhất về dây hụi tranh chấp |
| request | Bà M yêu cầu bà A trả tổng 32 triệu đồng |
| target — riêng | not_accepted, căn cứ câu quyết định không chấp nhận yêu cầu trả 32 triệu |

Không đưa đề nghị bác yêu cầu của VKS hoặc nhận định “không đủ chứng cứ” vào input. Không tự sửa thứ tự kỳ hụi có dấu hiệu bất nhất. Không tách mặc định 28 triệu và 4 triệu thành hai mẫu.

## 11. Cách cả nhóm áp dụng trên pilot

1. Dùng chung nguồn và danh sách pilot; không tự thay bản khó bằng bản dễ.
2. Trước tiên hai người chia độc lập cùng 3 bản, chưa xem bản trích của nhau.
3. So sánh chủ thể, nguồn, yêu cầu, điều kiện, thông tin bỏ sót và ghép nhãn. Lưu cả kết quả trước thảo luận.
4. Thống nhất những điểm mơ hồ và sửa hướng dẫn có phiên bản. Người thứ ba phân xử khi cần, ghi đúng chuyên môn thực tế.
5. Áp dụng bản hướng dẫn đã thống nhất cho các bản còn lại; có người chuẩn bị và người kiểm tra.
6. Nếu đổi quy tắc ảnh hưởng bản đã làm, quay lại rà soát các bản đó và ghi lịch sử thay đổi.

Đầu ra agent mặc định review_status = draft và training_ready = false. Không tự gọi gold/human_verified. Người đã kiểm tra phải có dấu vết xác nhận thực tế; nhóm đồng ý không thay thế việc kiểm tra nguồn.

Bản tham chiếu được agent hỗ trợ chuẩn bị không tự được tính thành kết quả thực nghiệm E1/E2. Trong E2, LLM được tự đặt nhóm trường; dùng tiêu chí đúng nghĩa/đúng nguồn để so sánh, không bắt nó khớp tên trường E1.

## 12. Checklist cho từng mẫu

- [ ] Xác định đúng tài liệu, cấp xét xử và phạm vi đất đai.
- [ ] Có nguồn nguyên văn và mã đoạn ổn định.
- [ ] Không lẫn VKS, nhận định, quyết định hoặc kết quả kể lại trong input.
- [ ] Lời các bên giữ đúng người nói và phạm vi thừa nhận/phủ nhận.
- [ ] Không tự tạo lời khai từ danh sách nhân chứng.
- [ ] Evidence phân biệt nhắc đến với mô tả nội dung, không tự đánh giá sức chứng minh.
- [ ] Agreed_facts có căn cứ rõ; không chắc thì không điền.
- [ ] Request đúng chủ thể, đối tượng, điều kiện và thời điểm.
- [ ] Không trùng yêu cầu hoặc tách máy móc từng câu/khoản tiền.
- [ ] Nhãn và trích quyết định được giữ riêng, khớp đúng yêu cầu.
- [ ] Quote/source_refs kiểm tra được; chưa rõ vị trí thì không tạo giả.
- [ ] Thiếu thông tin, bất nhất và việc chưa xử lý đã có ghi chú.
- [ ] Trạng thái rà soát phản ánh đúng việc thực tế đã làm.

## 13. Sản phẩm bàn giao

| Sản phẩm | Nội dung |
|---|---|
| documents_segmented.jsonl | Nguồn, phân đoạn và vai trò |
| claim_samples_draft.jsonl | Mẫu sáu trường input; không chứa đáp án |
| labels_draft.jsonl | Nhãn, disposition và nguồn quyết định |
| review_checklist.csv | Người kiểm tra, vấn đề và trạng thái |
| reading/<document_id>.md | Bản đọc dễ hiểu, ghi rõ có đáp án |
| pilot_report.md | Số bản/vụ/yêu cầu, lỗi, bất đồng và điều chỉnh đề xuất |

Không ghi đè nguồn hoặc bản đã rà soát. JSONL dùng UTF-8; CSV dùng UTF-8 có BOM. Mỗi lượt xuất lưu manifest nguồn và phiên bản hướng dẫn.

**Trách nhiệm:** người chuẩn bị trích đúng nguồn; người kiểm tra đối chiếu nội dung; người phân xử ghi rõ cách xử lý bất đồng. Codex hỗ trợ soạn và kiểm tra kỹ thuật, không tự xác nhận thay người.
