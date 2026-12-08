# Báo cáo pilot 50 bản án đất đai sơ thẩm

Run: `20261208T073508_970331Z`. Trạng thái: **complete**. Mọi bản ghi giữ `review_status=draft`, `training_ready=false`.

## Số lượng

- Tài liệu đã đọc và chia nháp: 50/50 (thay thế 3 bản không phù hợp, xem pilot_manifest.csv).
- Nhóm tranh chấp (case_id): chưa xác nhận; mỗi tài liệu được coi là một đơn vị tài liệu, không khẳng định là vụ độc lập.
- Yêu cầu/mẫu nháp: 107 (trung bình 2.14 mẫu/bản; nhiều nhất 5).
- Nhãn đề xuất: {"accepted": 40, "null": 50, "not_accepted": 15, "partially_accepted": 2}.
- Nhãn null có disposition riêng: 50 mẫu (rút/đình chỉ, phạm vi chưa khớp, kiến nghị hành chính, thỏa thuận...).
- Mục cần rà soát trong unresolved_cases.csv: 245.

## Cách chọn

Từ phần Viet chia trường: bốn tầng độ dài 13/13/12/12; lấy cách đều theo thứ tự mã nguồn trong từng tầng, trước khi xem nhãn. Kiểm tra nội dung và thay bản ngoài phạm vi.

## Kiểm tra
 
- Lượt hai là agent tự đối chiếu với nguồn, không phải hai người gán nhãn độc lập, không phải kiểm tra của người.
- Kiểm tra kỹ thuật: JSON/JSONL, ID, ghép sample-label theo sample_id, source_refs, quote và offset khớp nguồn, vai trò đoạn của input chỉ là lời trình bày. Quét từ khóa không chứng minh hết lộ đáp án; vẫn cần người đọc.
- Đã sửa khoảng trắng bị mất trong chuỗi diễn giải của agent (request.text, mapping, notes): log trong `agent_text_spacing_repair_log*.csv`, `agent_edits_log.csv`; bản trước khi sửa trong `annotations_before_*`. Một số chuỗi mapping/notes còn dính chữ; không ảnh hưởng quote nguồn.
- Đã bỏ ứng viên R02 của 474640 (chỉ ủng hộ cùng yêu cầu), bỏ cụm tổng 5,60m² khỏi request.text của 1660704 vì chỉ có ở nhận định, và thêm source_refs cho 7 yêu cầu.

## Giới hạn

- Đây là dữ liệu phát triển phương pháp, không dùng làm test cuối; không phải kết quả E1/E2 mù đáp án.
- Nhiều nhãn null là có chủ ý khi quyết định không ghép được yêu cầu tại prediction_cutoff.
- Chưa có người xác nhận nguồn, vai, yêu cầu hay nhãn.

Xem reading/ để đối chiếu từng bản (có đáp án, không dùng làm input) và unresolved_cases.csv để xem vấn đề.
