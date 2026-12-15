# Nghiên cứu LLM trên bản án sơ thẩm tranh chấp đất đai Việt Nam

> **Trạng thái ngày 15/12/2026:** bộ tài liệu khởi động nghiên cứu và **3.000 văn bản ứng viên gốc**. Chưa có bộ nhãn chuẩn, chưa hoàn tất lọc sơ thẩm/đất cốt lõi, chưa chạy các mô hình được đề xuất ở đây. Không dùng số ứng viên như số mẫu huấn luyện.

## Mục tiêu

Xây dựng và đánh giá quy trình đọc bản án sơ thẩm đất đai: xác định **yêu cầu cuối cùng của từng bên**, ghép từng yêu cầu với **quyết định sơ thẩm giải quyết chính yêu cầu đó**, sau đó nghiên cứu dự đoán kết quả từ thông tin **trước phán quyết**. Đơn vị nguồn là bản án; đơn vị đánh giá kết quả là **yêu cầu**, vì một bản án có thể chứa nhiều yêu cầu.

Phạm vi chính gồm tranh chấp quyền sử dụng đất, ranh giới/lấn chiếm, đòi lại đất, lối đi và quyền liên quan bất động sản liền kề. Vụ hợp đồng chuyển nhượng/tặng cho, thừa kế hoặc chia tài sản có đất là nhánh rà soát; không tự động nhập vào tập chính. Phúc thẩm, quyết định đình chỉ và tranh chấp tín dụng/vay tiền chỉ nhắc đến đất được tách khỏi tập chính. Tạm gác án lệ; văn bản luật chỉ được thử ở nhánh truy hồi sau này.

## Tài liệu và dữ liệu

| Đường dẫn | Nội dung | Tình trạng |
|---|---|---|
| [`Literature Review.md`](Literature%20Review.md) | Tổng hợp 10 bài đã nghiên cứu, động lực của bốn RQ và giới hạn so sánh | Tổng quan, chưa phải kết quả của nhóm |
| [`dataset/README.md`](dataset/README.md) | Nguồn, thống kê kiểm kê, điều kiện chọn, quy tắc không sửa nguồn | Ứng viên, chưa phải gold |
| [`dataset/schema.md`](dataset/schema.md) | Cấu trúc tối thiểu, quan hệ yêu cầu–quyết định và chống rò rỉ | Schema đề xuất |
| [`dataset/raw/candidates_raw.jsonl`](dataset/raw/candidates_raw.jsonl) | 3.000 bản ghi với toàn văn tại `source_record.markdown` | Dữ liệu gốc, bất biến |
| [`dataset/raw/collection_config.json`](dataset/raw/collection_config.json) | Revision và điều kiện lọc ban đầu | Cấu hình nguồn |
| `dataset/markdowns/*.md` | 3.000 bản Markdown xuất từ cùng JSONL để đọc | Không phải nguồn xác minh OCR độc lập |
| [`docs/pilot_20.md`](docs/pilot_20.md) | Giao thức pilot, mô hình tải miễn phí, hai judge và cách chấm | Kế hoạch, chưa chạy |
| [`dataset/pilot/annotation_template.csv`](dataset/pilot/annotation_template.csv) | Mẫu điền nhãn theo yêu cầu, để trống | Không phải nhãn có sẵn |

## Bốn câu hỏi nghiên cứu

1. **RQ1 — Trích xuất và liên kết:** Mô hình nhận diện đúng yêu cầu cuối cùng, chủ thể và đoạn quyết định tương ứng đến đâu?
2. **RQ2 — Kiểm chứng nguồn:** Bắt buộc câu trích nguyên văn, vị trí và vai người nói có giảm lỗi so với trích JSON trực tiếp trên cùng mô hình và cùng văn bản không?
3. **RQ3 — Chất lượng văn bản:** Lỗi OCR/font và sự sai lệch ranh giới nội dung ảnh hưởng bao nhiêu đến trích xuất và dự đoán?
4. **RQ4 — Luật truy hồi:** Trên cùng ca và cùng mô hình, thêm luật liên quan, có hiệu lực phù hợp thời điểm có cải thiện kết quả không, và khi nào truy hồi sai gây hại?

Các câu hỏi dựa trên giới hạn của những nghiên cứu đã đọc; **không tuyên bố đây là các bài toán chưa từng được nghiên cứu trên thế giới**. Xem chứng cứ và nguồn [1]–[10] trong tổng quan.

## Quy trình dự kiến

1. **Kiểm kê 3.000 ứng viên** bằng mã, phân luồng `eligible_core`, `adjacent_review`, `exclude`, `uncertain`; kiểm tra văn bản, metadata, bản án sơ thẩm, OCR và trùng vụ. Mọi sửa chữ cần log; giữ nguyên raw.
2. **Pilot 20 bản có chọn chủ đích**: nhóm thống nhất schema và xác nhận các trường có thể đọc rõ từ bản án; ghi bất đồng và ca chưa rõ. Pilot để sửa quy tắc, **không dùng làm điểm số cuối cùng**.
3. **Năm mô hình mở chia trường** và **hai mô hình mở làm judge** theo [`docs/pilot_20.md`](docs/pilot_20.md). Judge chỉ gợi ý lỗi kèm bằng chứng; kiểm tra bằng code và người rà soát chốt nhãn tham chiếu.
4. **Khóa prompt/rubric**, đánh giá trên các vụ mới; RQ2 phải chạy so sánh *trực tiếp* và *có ràng buộc nguồn* **trên cùng một mô hình**, không suy kết luận từ so sánh hai mô hình khác nhau.
5. Sau khi có đủ dữ liệu xác nhận, chia train/validation/test theo `case_group_id` và kiểm tra trùng gần giữa tập. Không làm cân bằng test bằng cách lược bỏ ca khó. Mới sau đó thử dự đoán không luật/có luật và cân nhắc fine-tuning.

## Ranh giới dữ liệu bắt buộc

Để tạo mẫu dự đoán, `model_input` chỉ chứa tình tiết, lời các bên, chứng cứ và yêu cầu trước phán quyết theo mốc đã định. `reference_only` chứa nhận định, quyết định của tòa và nội dung dùng xác nhận nhãn. Ý kiến Viện kiểm sát, lời đề nghị giải quyết hoặc bản án cũ được giữ riêng và kiểm tra rò rỉ. **Judge chia trường được đọc toàn văn để kiểm chứng; mô hình dự đoán kết quả không được đọc `reference_only`.**

Nhóm chưa có luật sư: có thể xác nhận các **câu nguyên văn, vai phát biểu và quyết định ghi rõ**; ca cần suy luận pháp lý vượt quá nguồn phải để `unresolved` và ghi lý do. Hai judge cùng đồng ý không tự biến một nhãn thành gold.

## Đánh giá và báo cáo

- Trích xuất: precision/recall/F1 theo loại span và yêu cầu; kiểm tra exact quote, offset, độ phủ và lỗi bỏ sót.
- Liên kết: precision/recall/F1 yêu cầu–quyết định, tỷ lệ mọi liên kết trong cùng bản án đều đúng; tỷ lệ `unresolved`.
- Dự đoán sau này: macro-F1 và precision/recall từng lớp; báo riêng `accepted`, `partially_accepted`, `not_accepted` và trạng thái `withdrawn`/`discontinued`/`not_considered`.
- Tài nguyên: thời gian, cấu hình GPU, bộ nhớ, token, số ca không chạy được và phút rà soát của người. Báo số **văn bản**, **vụ** và **yêu cầu** riêng.

**Giới hạn:** bản án công bố không tương đương toàn bộ hồ sơ vụ án. Kết quả dự đoán từ văn bản công bố không phải tư vấn pháp lý hay khả năng dự báo chắc chắn cho vụ đang xử lý.
