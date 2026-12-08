# LLM cho bản án tranh chấp đất đai Việt Nam

**Phiên bản tài liệu:** 3.0 — 08/12/2026.  
**Trạng thái:** chuẩn bị pilot; các thực nghiệm bên dưới là kế hoạch, chưa phải kết quả đã thực hiện.

## Bắt đầu từ đâu?

1. Đọc README này để hiểu mục tiêu, câu hỏi và thiết kế nghiên cứu.
2. Đọc [rule.md](rule.md) để áp dụng quy tắc chia trường và ghép nhãn.
3. Codex/agent đọc thêm [AGENTS.md](AGENTS.md) trước khi sửa code hoặc dữ liệu.
4. Chọn 3 bản án đất đai sơ thẩm từ phần phát triển để hai người xử lý độc lập, so sánh và thống nhất hướng dẫn; sau đó mở rộng pilot 20–30 bản.
5. Giữ kết quả pilot ở trạng thái nháp cho đến khi được rà soát thực tế. Các bản dùng chỉnh hướng dẫn/prompt không thuộc test cuối.

### Trạng thái dữ liệu và cấu trúc hiện tại

Theo thông tin nhóm cung cấp, workspace hiện có **1.000 bản ghi ứng viên** trong `dataset/dataset.jsonl` và **1.000 file Markdown** trong `dataset/markdown/`. Các con số này chưa được kiểm kê lại khi biên soạn tài liệu. Chưa xác nhận số vụ độc lập, số bản đúng phạm vi hoặc số yêu cầu có nhãn được kiểm tra.

```text
NCKH/
  README.md
  AGENTS.md
  rule.md
  assets/
    01_khung_nghien_cuu.png
    02_dieu_kien_thuc_nghiem.png
    03_anh_huong_loi_dau_vao.png
  dataset/
    dataset.jsonl
    markdown/
  notebook/
    01_download_dataset.ipynb
```

Cây trên mô tả cấu trúc được cung cấp; không khẳng định đã kiểm tra nội dung từng file. Nếu có `examples.md`, dùng làm ví dụ phụ trợ và kiểm tra sự phù hợp với phiên bản `rule.md` hiện hành.

`dataset/dataset.jsonl` và Markdown hiện có là **nguồn được giữ nguyên**, chứa cả phần nhận định và quyết định. Không gửi toàn văn các file này vào model trong thực nghiệm dự đoán chính. Các đầu ra mới phải được lưu riêng, không ghi đè nguồn.

### Notebook tải dữ liệu

Mở `notebook/01_download_dataset.ipynb` trong VS Code, kiểm tra đường dẫn và ô cấu hình trước khi chạy. Theo cấu hình được mô tả, notebook tải mới vào `dataset/raw/tmquan/`, dùng `dataset/cache/` và xuất bản đọc vào `dataset/reading/`. Kiểm tra code thực tế trước khi dựa vào các đường dẫn này.

Cấu hình thu thập lịch sử `TARGET=3000`, `MAX_SCAN=1500000` là giới hạn tìm ứng viên, không phải số văn bản đã xác nhận. Không cần tải lại dữ liệu để bắt đầu pilot từ tập hiện có.

---

## Tổ chức thông tin, dự đoán từng yêu cầu và kiểm chứng ảnh hưởng của lỗi đầu vào

**Trạng thái:** đề xuất nghiên cứu; chưa báo cáo kết quả thực nghiệm trong thiết lập này.  
**Phiên bản:** 3.0 — 08/12/2026.  
**Đối tượng đọc:** thành viên nhóm, giảng viên hướng dẫn và người muốn tái lập nghiên cứu.

> Nghiên cứu khảo sát LLM tổ chức thông tin từ bản án như thế nào, cách biểu diễn đầu vào ảnh hưởng ra sao đến dự đoán kết quả từng yêu cầu, và việc sửa lỗi trích xuất có cải thiện dự đoán cùng phần giải thích hay không.

Ba sơ đồ trong `assets/` mô tả kế hoạch nghiên cứu. Chúng không đại diện cho kết quả thực nghiệm; khi sửa thiết kế cần cập nhật cả sơ đồ tương ứng.

## 1. Mục tiêu và phạm vi

Nhóm dự kiến xây dựng dữ liệu và thiết kế thực nghiệm cho **dự đoán kết quả sơ thẩm đối với từng yêu cầu trong tranh chấp đất đai Việt Nam**. Một vụ có thể có nhiều yêu cầu của nguyên đơn, phản tố hoặc yêu cầu độc lập; mỗi yêu cầu cần được đối chiếu riêng với kết quả tương ứng.

Dữ liệu đầu vào được tái dựng từ bản án đã công bố, sau khi che nội dung tiết lộ kết quả. Đây là cách mô phỏng dự đoán từ thông tin vụ án; **không xem tương đương với hồ sơ thực tế được thu thập trước xét xử**. Cách tòa lựa chọn và diễn đạt sự kiện sau xét xử vẫn có thể ảnh hưởng đến đầu vào [3], [4].

Nghiên cứu đo mức phù hợp với kết quả đã công bố và chất lượng căn cứ giải thích. Kết quả benchmark không xác nhận tính đúng đắn tuyệt đối của phán quyết và không chứng minh hệ thống có thể thay thế người làm pháp luật.

## 2. Vì sao nghiên cứu này cần thiết?

Một hệ thống có thể đoán sai vì thiếu khả năng suy luận, nhưng cũng có thể vì dữ kiện quan trọng bị bỏ sót, nguồn lời khai bị nhầm hoặc model đang trả lời sai yêu cầu. Chỉ nhìn nhãn cuối không phân biệt được các nguyên nhân này.

| Vấn đề | Ví dụ giả định | Điều cần kiểm tra |
|---|---|---|
| Nhầm trạng thái dữ kiện | Nguồn ghi “nguyên đơn trình bày đã trả đủ tiền”, bản trích viết “các bên thừa nhận đã trả đủ tiền” | Ai khẳng định? Có thừa nhận hoặc chứng cứ nào được mô tả không? |
| Nhầm phạm vi yêu cầu | Model đánh giá giao dịch có hiệu lực trong khi câu hỏi yêu cầu dự đoán hoàn trả tiền có điều kiện | Kết luận có trả lời đúng yêu cầu và điều kiện không? |
| Bỏ sót thông tin | Bản trích giữ lời nguyên đơn nhưng bỏ phản đối và tài liệu của bị đơn | Có mất thông tin có thể ảnh hưởng đến dự đoán không? |
| Lộ đáp án | Phần dữ kiện còn chứa câu “tòa không chấp nhận yêu cầu” | Nội dung đó có được phép xuất hiện trong đầu vào không? |
| Đúng nhãn, sai giải thích | Nhãn trùng kết quả, nhưng lời giải thích dựa trên tình tiết không có trong nguồn | Dữ kiện và lập luận có thực sự hỗ trợ kết luận không? |

Các ví dụ trên chỉ minh họa loại lỗi, không phải kết quả thực nghiệm hoặc kết luận pháp lý.

## 3. Cơ sở tài liệu và research gap

Chỉ sử dụng tám bài cốt lõi và một tài liệu mô tả shared task đã thống nhất. Số tham khảo [1]–[9] khớp bản Introduction–Literature Review–Research Gap mới.

| Nguồn | Điều đã được nghiên cứu | Bài học cho nhóm |
|---|---|---|
| LegalBench [1] | Đánh giá nhiều dạng suy luận pháp lý của LLM | Đánh giá nhiều năng lực, không chỉ nhãn cuối |
| PLJP [2] | Kết hợp LLM, mô hình chuyên biệt và vụ án tham khảo | Dự đoán có vụ án tham chiếu đã có; không coi truy hồi tự thân là tính mới |
| Legal Fact Prediction [3] | Dự đoán tình tiết pháp lý từ chứng cứ | Phân biệt chứng cứ, lời trình bày và tình tiết đã được xác lập |
| Trích xuất bản án UKET [4] | GPT-4 trích xuất, chuyên gia kiểm tra tính đúng và tính phù hợp cho dự đoán | Trích xuất đúng chưa chắc tạo mẫu đủ thông tin |
| JTD của Yamada [5] | Phân biệt nguồn lập luận và dự đoán trách nhiệm ngoài hợp đồng | Học cách liên kết thông tin; không đồng nhất “claim” của JTD với yêu cầu tố tụng |
| ModernBERT và trích xuất [6] | Dự đoán trên dữ liệu có cấu trúc và trích xuất toàn văn | Đánh giá riêng trích xuất, liên kết nguồn và dự đoán; kiểm soát chia tập |
| VietLegal [7] | Benchmark tiếng Việt, dự đoán quyết định, IRAC và thực nghiệm Agentic RAG | Việt Nam đã có benchmark pháp lý; cần xác định khác biệt ở nhiệm vụ và phép đo |
| ViLegalNLI [8] | LLM hỗ trợ tạo dữ liệu suy diễn và kiểm chứng chất lượng | Tham khảo kiểm chứng; không xem dữ liệu sinh tự động là gold mặc định |
| ALQAC 2026 [9] | Dự đoán kết quả kết hợp truy hồi nội dung và luật | Là nguồn mô tả cuộc thi, không phải bài báo thực nghiệm độc lập |

### Khoảng trống được đề xuất

> Trong phạm vi tài liệu khảo sát, cần kiểm chứng có kiểm soát cách biểu diễn đầu vào và các lỗi liên kết dữ kiện với yêu cầu ảnh hưởng thế nào đến dự đoán cùng chất lượng giải thích. Nhóm đề xuất khảo sát trên tranh chấp đất đai Việt Nam bằng cách đối chiếu dữ liệu tự động, dữ liệu đã rà soát và các phiên bản sửa từng loại lỗi.

Đây là định hướng cần kiểm chứng, không phải khẳng định chưa có nghiên cứu tương tự trên thế giới. Đóng góp không nằm riêng ở JSON, chia trường, RAG hoặc IRAC. Các thành phần đó đã có trong nghiên cứu trước.

## 4. Ba câu hỏi nghiên cứu

| Câu hỏi | Nội dung | Bằng chứng cần thu thập |
|---|---|---|
| **RQ1 — Tổ chức thông tin** | Cách biểu diễn ảnh hưởng thế nào đến độ đầy đủ, trung thành và khả năng truy nguồn? | Đơn vị thông tin đúng/thiếu/thêm sai; nguồn phát biểu; yêu cầu; số liệu và điều kiện |
| **RQ2 — Dự đoán và giải thích** | Với cùng thông tin và yêu cầu, cách biểu diễn ảnh hưởng thế nào đến nhãn và giải thích? | Điểm dự đoán; đúng phạm vi; căn cứ hỗ trợ; nhất quán nhãn–giải thích |
| **RQ3 — Ảnh hưởng của lỗi** | Sửa từng loại lỗi chuẩn bị đầu vào làm dự đoán và giải thích thay đổi thế nào? | Kết quả trước/sau sửa trên cùng mẫu; loại lỗi; thời gian người sửa |

![Sơ đồ nghiên cứu](assets/01_khung_nghien_cuu.png)

## 5. Đơn vị dữ liệu và cách giữ đáp án riêng

**Một mẫu = một yêu cầu cụ thể cần dự đoán.** Đơn vị yêu cầu được xác định theo chủ thể, đối tượng và nội dung cần giải quyết; không tách máy móc mỗi câu có từ “yêu cầu” thành một mẫu. Phản tố, yêu cầu độc lập, yêu cầu có điều kiện và thay đổi/rút yêu cầu phải được ghi nhận theo hướng dẫn.

Hai lớp dữ liệu được giữ riêng: tài liệu nguồn có phân đoạn, và mẫu dự đoán theo từng yêu cầu. Quy tắc chi tiết nằm trong [rule.md](rule.md).

| Nhóm | Trường | Vai trò |
|---|---|---|
| Định danh | `document_id`, `case_id`, `sample_id` | Tài liệu nguồn, nhóm tranh chấp, yêu cầu; không dùng thay dữ kiện pháp lý |
| Lời nguyên đơn | `input.plaintiff_statements` | Lời trình bày, lập luận, lịch sử yêu cầu; giữ đúng người nói |
| Lời bị đơn | `input.defendant_statements` | Lời thừa nhận, phủ nhận và lập luận; giữ giới hạn thừa nhận |
| Lời người khác | `input.other_statements` | Phát biểu thực sự được mô tả của người liên quan, nhân chứng, cơ quan |
| Tài liệu/chứng cứ | `input.evidence` | Nội dung được viện dẫn hoặc mô tả; ghi `reported_by` và `availability` |
| Dữ kiện thống nhất | `input.agreed_facts` | Chỉ những sự kiện các bên liên quan cùng thừa nhận rõ ràng |
| Yêu cầu cụ thể | `input.request` | `claimant`, `respondents`, `claim_type`, `text`, `condition`, `status`, `source_refs` |
| Phần lưu riêng | `prosecutor_opinion`, `court_reasoning`, `court_decision` | Giữ nguyên nguồn để kiểm tra, không gửi vào input dự đoán chính |
| Đáp án riêng | `target.label`, `target.disposition`, `annotation_evidence` | Kết quả đúng yêu cầu, trích yêu cầu và quyết định; ghép bằng `sample_id` |
| Kiểm chứng | `review` | Người kiểm tra, bất đồng, phân xử, ghi chú và phiên bản |

`document_id` xác định một tài liệu; `case_id` xác định nhóm tranh chấp đã kiểm tra, có thể gồm nhiều tài liệu. Nếu chưa xác định được nhóm vụ, phải ghi trạng thái chưa xác nhận, không coi mỗi tài liệu chắc chắn là một vụ độc lập.

Mỗi mục nội dung giữ `source_refs` trỏ đến đoạn nguồn ổn định. Năm trường đầu trong input là danh sách; `request` là một object. Không bắt buộc chia riêng từng diện tích, ngày hoặc khoản tiền thành thuộc tính nếu chưa có nhu cầu nghiên cứu rõ.

Với `evidence`, `mentioned_only` nghĩa là phần nguồn đầu vào chỉ nhắc tài liệu; `content_described` nghĩa là có mô tả nội dung; `unknown` là chưa xác định. Các trạng thái này không đánh giá tài liệu có hợp pháp hay đủ sức chứng minh. Danh sách tên nhân chứng không phải lời khai xác nhận.

`agreed_facts` có thể là `[]`. Không suy ra sự thống nhất từ im lặng, việc không ghi phản đối hoặc nhận định của tòa.

**Phạm vi đầu vào chính:** thông tin và yêu cầu có trước phát biểu VKS, trước nghị án sơ thẩm, được tái dựng từ bản án công bố. Loại ý kiến VKS, nhận định, quyết định và kết quả được kể lại ở bất kỳ vị trí nào. Với tài liệu không có phần VKS, kiểm tra ranh giới nội dung trước nghị án; không mặc định cắt theo một tiêu đề là đủ. Nếu thay đổi yêu cầu sau cutoff, phải rà soát sự tương ứng với đáp án.

Sáu trường là quy ước bộ tham chiếu và điều kiện E1. E2 vẫn được tự tổ chức trường và được đánh giá theo nội dung, nguồn, phạm vi yêu cầu; không bị tính sai chỉ vì khác tên trường. Trong P0/P1/P2, giữ cùng yêu cầu tham chiếu để so sánh cách biểu diễn.

`claim_samples_draft.jsonl` chỉ giữ input và thông tin quản lý; `labels_draft.jsonl` giữ đáp án riêng. Payload dự đoán được tạo bằng danh sách trường cho phép, không gửi toàn bộ record rồi yêu cầu model bỏ qua đáp án.

### Nhãn và từ chối dự đoán

Đối với các yêu cầu được giải quyết về nội dung, dự kiến dùng:

- `accepted`: chấp nhận toàn bộ đúng yêu cầu được hỏi.
- `partially_accepted`: chấp nhận một phần đúng yêu cầu được hỏi.
- `not_accepted`: không chấp nhận đúng yêu cầu được hỏi.

Rút yêu cầu, đình chỉ, không xem xét hoặc kết quả không xác định được phải được lưu riêng; không tự quy thành `not_accepted`. Việc đưa chúng vào benchmark chính hay tập phân tích riêng sẽ được chốt bằng hướng dẫn trước khi đánh giá test.

`insufficient_information` là trạng thái **model không đưa ra dự đoán**, không phải nhãn kết quả thật của tòa. Thiếu quyết định trong đầu vào là chủ đích của bài toán, không tự động là lý do từ chối.

### Ví dụ giả định ở cấp yêu cầu

| Cùng một vụ án | Nội dung được hỏi | Kết quả giả định để minh họa |
|---|---|---|
| Yêu cầu 1 | Buộc trả lại phần đất A | `accepted` |
| Yêu cầu 2 | Bồi thường toàn bộ khoản thiệt hại B | `partially_accepted` |

Không thay hai kết quả này bằng một nhãn chung “nguyên đơn thắng”. Ví dụ không phải bản án thật hay kết quả benchmark.

## 6. Chuẩn bị bộ tham chiếu

**Quy trình chuẩn bị:** kiểm tra nguồn và trùng vụ → tách nội dung đầu vào với phần kết quả → rà soát độc lập → ghép đúng yêu cầu và đáp án → cố định phiên bản và chia tập theo vụ.

Nguyên tắc làm việc:

1. Giữ bản gốc và mã nguồn; lưu mọi sửa đổi OCR, nội dung và vị trí đối chiếu. Không đoán tên, số tiền, diện tích hoặc ngày tháng.
2. Giai đoạn đầu ưu tiên bản án sơ thẩm có quyết định về nội dung. Tài liệu phúc thẩm và quyết định thủ tục được phân tuyến riêng.
3. Đầu vào chỉ chứa thông tin thuộc phạm vi dự đoán đã định nghĩa. Nếu dùng yêu cầu cuối cùng trước nghị án, mô tả rõ thời điểm này; không gọi là dự đoán ngay lúc nộp đơn.
4. Người gán nhãn được xem quyết định để ghép đáp án. Nhánh trích xuất đầu vào tự động trong thực nghiệm chỉ được xem nội dung đã cho phép, tránh bị kết quả dẫn dắt.
5. Hai người kiểm tra độc lập một tập chung; người thứ ba hỗ trợ phân xử. Ghi đúng chuyên môn thực tế, không gọi người rà soát là chuyên gia pháp lý nếu không có căn cứ.
6. Đo mức nhất trí **trước thảo luận**. Nếu nguồn không đủ xác định nhãn, giữ trạng thái chưa xác nhận và lý do, không ép đồng thuận.

Thử nhỏ dự kiến 20–30 bản để phát triển hướng dẫn và ước lượng công sức. Các bản đã dùng sửa prompt/hướng dẫn thuộc phần phát triển, không đồng thời làm test cuối. Quy mô chính thức sẽ được chốt sau khi kiểm tra độ đa dạng, phân bố nhãn và nguồn lực.

![Các điều kiện thực nghiệm 1 và 2](assets/02_dieu_kien_thuc_nghiem.png)

## 7. Thực nghiệm 1 — LLM trích xuất và tổ chức thông tin

**Phục vụ RQ1.** Tất cả điều kiện nhận cùng phần nội dung được phép sử dụng, không nhận quyết định và nhãn.

| Mã | Điều kiện | Đầu ra cần đánh giá |
|---|---|---|
| **E0** | Quy tắc tìm đoạn có dấu hiệu yêu cầu | Đoạn ứng viên; ghi rõ những thành phần quy tắc không xử lý |
| **E1** | LLM trích xuất theo cấu trúc tối thiểu cố định | Dữ kiện, nguồn phát biểu, yêu cầu và dẫn về đoạn nguồn |
| **E2** | LLM tự tổ chức trường | Cấu trúc do model đề xuất, kèm nội dung và dẫn về nguồn |

Mỗi đoạn nguồn được gắn mã để đối chiếu. Có thể yêu cầu LLM trả mã đoạn và nội dung trích thay vì tự đếm offset ký tự. Đây là lựa chọn kỹ thuật cần thử, chưa mặc định tốt hơn phương pháp khác.

E1/E2 được ánh xạ sang các đơn vị thông tin tham chiếu theo hướng dẫn đã chốt. Các cách diễn đạt tương đương không bị tính sai chỉ vì khác tên trường. Cần chấm riêng bỏ sót, thêm sai, nhầm chủ thể, sai trạng thái dữ kiện, sai số liệu và mất điều kiện yêu cầu.

## 8. Thực nghiệm 2 — Dự đoán với cùng thông tin đã rà soát

**Phục vụ RQ2.** Giữ nguyên yêu cầu, thông tin có nghĩa, model và cấu hình; thay cách biểu diễn.

| Mã | Biểu diễn đầu vào | Mục đích |
|---|---|---|
| **P0** | Nội dung liên tục + yêu cầu cụ thể | Đường cơ sở dự đoán trực tiếp |
| **P1** | Thông tin tương đương trong cấu trúc cố định | Đo ảnh hưởng của biểu diễn theo trường |
| **P2** | Thông tin tương đương trong cấu trúc LLM đề xuất | Đối chiếu tổ chức mở với tổ chức cố định |

Các mã P0/P1/P2 trong README này được định nghĩa theo bảng trên, không kế thừa ngầm các tên pipeline ở thử nghiệm cũ.

**Kiểm soát quan trọng:** trước khi chạy, người rà soát kiểm tra các phiên bản có cùng thông tin thiết yếu. Nếu P1 chứa thêm chứng cứ còn P0 thiếu, không thể quy khác biệt kết quả riêng cho định dạng. Nếu không làm được tương đương hoàn toàn, phải báo cáo đây là so sánh cả biểu diễn lẫn lựa chọn thông tin.

Đầu ra chung gồm nhãn, giải thích ngắn và mã đoạn hỗ trợ. Chưa bổ sung luật, án lệ hay thay cấu trúc lập luận trong thực nghiệm chính để tránh đổi nhiều yếu tố cùng lúc.

## 9. Thực nghiệm 3 — Đối chiếu và sửa lỗi đầu vào

**Phục vụ RQ3.** Giữ nguyên model dự đoán, prompt, yêu cầu tham chiếu và định dạng đầu vào; thay nội dung trích xuất.

| Mã | Phiên bản đầu vào | Điều cần đo |
|---|---|---|
| **A0** | Bản LLM trích tự động | Hiệu quả trước rà soát |
| **A1** | A0 chỉ sửa lỗi nguồn phát biểu/trạng thái dữ kiện | Thay đổi khi sửa đúng loại lỗi này |
| **A2** | A0 chỉ sửa thông tin quan trọng bị thiếu | Thay đổi khi bổ sung phần bị bỏ sót |
| **A3** | A0 chỉ sửa số liệu, phủ định hoặc điều kiện | Thay đổi khi khắc phục sai lệch nội dung |
| **A4** | Bản đã rà soát đầy đủ | Mốc đối chiếu sau sửa dữ liệu |

A1/A2/A3 là các nhánh sửa độc lập từ A0, không mặc định là chuỗi sửa tích lũy. Chỉ thực hiện nhánh khi loại lỗi đó có mặt và có thể sửa riêng. Báo cáo số mẫu đủ điều kiện của từng nhánh; không so trực tiếp các mức cải thiện trên các tập con khác nhau mà bỏ qua khác biệt mẫu.

![Ảnh hưởng của lỗi đầu vào](assets/03_anh_huong_loi_dau_vao.png)

Đây là đối chiếu có kiểm soát để khảo sát tác động của sửa dữ liệu, không mặc định chứng minh nguyên nhân duy nhất của mọi lỗi dự đoán.

### Nhánh mở rộng: hệ thống tự phát hiện yêu cầu

Thực nghiệm chính giữ yêu cầu tham chiếu để đối chiếu cùng bài toán. Nếu cho LLM tự phát hiện cả yêu cầu, cần chấm thêm yêu cầu bỏ sót, thêm sai và ghép sai; không chỉ tính những yêu cầu phát hiện thành công. Nhánh này được báo cáo riêng với thực nghiệm chính.

## 10. Đánh giá

| Thành phần | Chỉ số/tiêu chí | Quy tắc báo cáo |
|---|---|---|
| Tổ chức thông tin | Precision/Recall/F1 của yêu cầu và đơn vị thông tin; tỷ lệ nguồn đúng; lỗi thiếu/thêm/sai | Khớp nguyên văn hoặc JSON hợp lệ chưa chứng minh đúng vai trò |
| Gán nhãn tham chiếu | Ghép đúng yêu cầu–quyết định; tỷ lệ nhất trí; Cohen’s kappa cho hai người trên nhãn cố định | Báo cáo trước phân xử; không dùng kappa nhãn để đại diện chất lượng ranh giới đoạn |
| Dự đoán | Macro-F1 chính; Accuracy, F1 từng lớp và ma trận nhầm lẫn bổ trợ | Báo cáo phân bố lớp và đường cơ sở lớp phổ biến |
| Từ chối/trục trặc | Tỷ lệ trả lời, từ chối, lỗi API/JSON và thiếu đầu ra | Điểm trên tập được trả lời đi cùng độ bao phủ; báo cáo tỷ lệ đúng trên toàn bộ tập dự kiến |
| Giải thích | Đúng yêu cầu; dữ kiện có nguồn hỗ trợ; không bịa; quy tắc phù hợp; nhãn–giải thích nhất quán | Chấm theo rubric có ví dụ, tách từng tiêu chí; che tên model khi khả thi |
| Độ ổn định | Chênh lệch theo model, nhóm vụ và lần chạy | Ghi cấu hình, phiên bản và số lần chạy |
| Chi phí | Token, thời gian model, thời gian người kiểm tra/sửa | Phân biệt phần cứng local với dịch vụ API |

Các tiêu chí giải thích dự kiến chấm `đạt / không đạt / không đủ căn cứ đánh giá`; chốt ví dụ trước test. Khớp với lý do của tòa không đồng nghĩa là cách giải thích hợp lý duy nhất. Khi đánh giá quy tắc pháp lý, người chấm cần kiểm tra căn cứ phù hợp thay vì chỉ xem model có nêu số điều luật.

So sánh theo cặp trên cùng mẫu. Khoảng tin cậy của chênh lệch dự kiến ước lượng bằng bootstrap theo **nhóm vụ**, vì các yêu cầu cùng vụ không độc lập. Không bỏ mẫu khó hoặc lỗi kỹ thuật khỏi báo cáo mà không ghi nhận.

## 11. Chia tập và chống rò rỉ

- Loại trùng và nhóm các văn bản cùng tranh chấp trước khi chia tập. Các yêu cầu cùng vụ phải ở cùng tập.
- Train phục vụ học trọng số nếu có fine-tuning, hoặc làm kho ví dụ khi chạy few-shot. Dùng train không đồng nghĩa model đã được huấn luyện lại.
- Validation phục vụ chọn prompt, schema, mô hình và cấu hình. Test được giữ riêng đến khi chốt phương pháp.
- Chưa cố định tỷ lệ chia tập trước khi biết số vụ và phân bố nhãn đã xác nhận. Nếu dùng nhiều fold, thực hiện trên phần phát triển; giữ test ngoài riêng.
- Không cho model dự đoán tiếp cận target, trích dẫn quyết định hoặc file đọc có đáp án. Nhánh trích xuất tự động đầu vào cũng không được thấy đáp án.
- Nếu có kho truy hồi vụ án, loại văn bản của chính vụ test và các văn bản cùng tranh chấp. Kiểm tra trùng và gần trùng trong kho ví dụ.
- Không chỉ tìm từ khóa “chấp nhận/không chấp nhận”; cần kiểm tra kết luận về sự kiện hoặc kết quả được kể lại trong phần nội dung.

## 12. Mô hình và công cụ dự kiến

Chưa chốt model thắng hoặc kết luận model nào phù hợp nhất. Dùng những model nhóm có thể chạy và tái lập, trước mắt có thể thử Qwen2.5:3b và Qwen3:4b qua Ollama. Một model lớn qua API có thể làm đối chiếu nếu đủ quyền truy cập và ngân sách.

| Thành phần | Nội dung cần lưu |
|---|---|
| Model trích xuất | Checkpoint/tag chính xác, lượng tử hóa, runtime, prompt, giới hạn ngữ cảnh |
| Model dự đoán | Cùng các thông tin trên; ghi rõ có trùng model trích xuất hay không |
| Cấu hình sinh | Temperature, seed nếu hỗ trợ, giới hạn đầu ra, chế độ reasoning và xử lý cắt ngữ cảnh |
| Dữ liệu | Phiên bản nguồn, mã nhóm vụ, mã mẫu, lịch sử sửa và danh sách chia tập |
| Kết quả | Đầu ra nguyên gốc, đầu ra đã parse, trạng thái lỗi, token và thời gian |
| Môi trường | Python, thư viện, máy local hoặc nhà cung cấp API |

Không cần chạy toàn bộ tích Descartes của mọi model và điều kiện ngay từ đầu. Pilot chọn cấu hình khả thi trên phần phát triển; sau đó cố định cấu hình để chạy bộ đối chiếu chính. Không kết luận năng lực từ chênh lệch tốc độ giữa API và laptop.

## 13. Luật, án lệ, IRAC và fine-tuning nằm ở đâu?

Đây là **nhánh mở rộng**, không phải điều kiện bắt buộc của ba thực nghiệm chính.

| Nhánh | Phép đối chiếu cần giữ rõ |
|---|---|
| Thêm luật | Cùng đầu vào, không nguồn bổ sung so với có nguồn; kiểm tra phiên bản luật phù hợp thời điểm vụ việc |
| Thêm án lệ/vụ án tham khảo | Phân biệt án lệ chính thức với bản án thông thường; không ép mọi vụ phải có án lệ |
| Truy hồi tự động | Phân biệt nguồn do người chọn với nguồn do retriever tìm; đo cả truy hồi đúng và sử dụng đúng |
| IRAC | Giữ nguyên dữ kiện và nguồn, chỉ đổi cách tổ chức giải thích; IRAC không chứng minh suy luận đúng |
| Fine-tuning | Chỉ dùng train; chọn checkpoint trên validation; đánh giá trên test giữ nguyên |

Nếu triển khai, thêm nhánh theo câu hỏi cụ thể và ngân sách. Không coi việc thêm Hybrid RAG, rewriting, IRAC hoặc fine-tuning tự thân là đóng góp mới [2], [7], [9].

## 14. Đóng góp dự kiến và điều kiện để kết luận

| Đóng góp | Sản phẩm | Điều kiện xác nhận |
|---|---|---|
| Dữ liệu ở cấp yêu cầu | Mẫu có nguồn, nhãn, hướng dẫn và log rà soát | Có kiểm chứng; ghi rõ giới hạn và phạm vi phát hành |
| Đối chiếu biểu diễn | Kết quả E0/E1/E2 và P0/P1/P2 | Kiểm soát thông tin, prompt và tập đánh giá |
| Phân tích lỗi đầu vào | Kết quả A0–A4 và ví dụ trước/sau sửa | Sửa riêng yếu tố khi khả thi; đối chiếu cùng mẫu; báo cáo độ bất định |

Kết quả không cải thiện vẫn có thể có giá trị nếu thiết kế hợp lệ và chỉ ra điều kiện cụ thể. Không đặt trước kết luận chia trường, model lớn hoặc truy hồi chắc chắn tốt hơn.

## 15. Lộ trình và sản phẩm cần hoàn thành

| Bước | Công việc | Sản phẩm trước khi chuyển bước |
|---|---|---|
| 1 | Rà soát pilot 20–30 bản đa dạng | Quy tắc phạm vi, yêu cầu, nhãn và ví dụ khó |
| 2 | Thử gán nhãn độc lập và phân xử | Hướng dẫn v1; mức nhất trí; thời gian xử lý |
| 3 | Mở rộng dữ liệu và kiểm tra chất lượng | Bộ tham chiếu có nguồn; thống kê nhãn, thiếu thông tin và trùng vụ |
| 4 | Chia tập và chốt cấu hình | Danh sách nhóm vụ; phiên bản dataset/prompt; tiêu chí chấm |
| 5 | Chạy thực nghiệm 1 và 2 | Kết quả tổ chức thông tin và dự đoán có kiểm soát |
| 6 | Chạy thực nghiệm 3 | Chênh lệch trước/sau sửa, loại lỗi và công sức |
| 7 | Tổng hợp và quyết định mở rộng | Bằng chứng trả lời RQ1–RQ3; hạn chế; nhánh bổ sung nếu cần |

### Trạng thái dữ liệu hiện tại

Theo trạng thái hiện tại nhóm cung cấp, có **1.000 bản ghi ứng viên và 1.000 Markdown**. Số 1.153 thuộc đợt sàng lọc trước, không dùng làm số lượng hiện tại. Chưa kiểm kê lại nguồn hoặc xác nhận tất cả đều đúng phạm vi, là vụ độc lập, đủ thông tin và có nhãn chuẩn.

Không gọi số ứng viên là số mẫu sạch. Cần cập nhật riêng: số văn bản hợp lệ, số vụ độc lập, số yêu cầu được xác nhận, phân bố nhãn và số trường hợp chưa xử lý.

### Tổ chức đầu ra dự kiến

| Vị trí | Mục đích |
|---|---|
| `dataset/dataset.jsonl`, `dataset/markdown/` | Nguồn hiện có; giữ nguyên |
| `dataset/raw/` | Đợt thu thập mới và thông tin nguồn, nếu triển khai |
| `dataset/interim/` | Phân đoạn, sửa OCR có log và đầu ra trích xuất chưa xác nhận |
| `dataset/annotations/` | Bản rà soát độc lập, phân xử và rubric |
| `dataset/pilot/<run_id>/` | Nguồn đã phân đoạn, mẫu nháp, đáp án riêng, bảng rà soát và báo cáo pilot |
| `dataset/processed/` | Dữ liệu được xác nhận, đầu vào dự đoán và target lưu tách |
| `dataset/splits/` | Danh sách nhóm vụ train/validation/test |
| `notebook/` | Kiểm kê, chuẩn bị và kiểm tra kết quả |
| `prompts/` | Prompt có phiên bản cho từng tác vụ |
| `runs/` | Cấu hình và đầu ra từng lượt chạy |
| `reports/` | Bảng kết quả, ví dụ lỗi và phân tích |

Chỉ tạo các thư mục đầu ra khi thực hiện tác vụ tương ứng; không cần tạo cả cấu trúc ngay. Không di chuyển nguồn hiện có để khớp bảng. Hướng dẫn cho agent nằm trong `AGENTS.md`, quy tắc nội dung trong `rule.md`; khi sửa phải kiểm tra ba tài liệu nhất quán.

## 16. Giới hạn và nguyên tắc công bố

- Bản án công bố có thể không chứa đầy đủ hồ sơ hoặc chứng cứ; không điền thêm tình tiết bằng suy đoán.
- Nhiều LLM đồng ý không bảo đảm nhãn đúng; vẫn cần đối chiếu nguồn và kiểm tra độc lập.
- Dữ liệu tái dựng có thể mang thiên lệch do cách tòa viết sau xét xử; nêu giới hạn khi báo cáo.
- Kết quả trên tranh chấp đất đai không tự khái quát sang mọi vụ án dân sự hoặc hệ thống pháp luật khác.
- Kiểm tra quyền phân phối và thông tin cá nhân trước khi phát hành; ghi rõ nguồn dữ liệu.
- Phân biệt điều đã triển khai, kết quả pilot và kế hoạch chưa thực hiện. Không dùng số liệu thử nghiệm cũ như kết quả của thiết lập mới.

## 17. Cách trình bày ngắn với giảng viên

> Nhóm dự kiến nghiên cứu quy trình LLM tổ chức dữ kiện và dự đoán kết quả từng yêu cầu trong tranh chấp đất đai Việt Nam. Các nghiên cứu trước đã có trích xuất, dự đoán và truy hồi căn cứ; nhóm tập trung vào việc so sánh cách biểu diễn đầu vào và đo ảnh hưởng của các lỗi như nhầm nguồn lời khai, bỏ sót thông tin hoặc mất điều kiện yêu cầu. Nhóm sẽ xây bộ tham chiếu có đối chiếu nguồn, giữ riêng dữ liệu kiểm thử và đánh giá cả nhãn lẫn căn cứ giải thích. Đóng góp dự kiến là dữ liệu có thể kiểm chứng và bằng chứng về phần nào của quá trình chuẩn bị đầu vào cần được cải thiện.

## References

Danh mục kế thừa từ bản thảo đã thống nhất; lượt cập nhật README này không bổ sung nguồn hoặc kiểm chứng lại thông tin thư mục. Trước khi nộp bài, nhóm cần đối chiếu từng nguồn với bản gốc.

[1] N. Guha et al., “LegalBench: A Collaboratively Built Benchmark for Measuring Legal Reasoning in Large Language Models,” arXiv:2308.11462, 2023. <https://arxiv.org/abs/2308.11462>

[2] Y. Wu et al., “Precedent-Enhanced Legal Judgment Prediction with LLM and Domain-Model Collaboration,” in *Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing*, 2023. <https://aclanthology.org/2023.emnlp-main.740/>

[3] J. Liu et al., “Legal Fact Prediction: The Missing Piece in Legal Judgment Prediction,” in *Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing*, pp. 6334–6349, 2025. <https://aclanthology.org/2025.emnlp-main.322/>

[4] J. Ribeiro de Faria, H. Xie, and F. Steffek, “Information extraction from employment tribunal judgments using a large language model,” *Artificial Intelligence and Law*, published online Mar. 13, 2025, doi: 10.1007/s10506-025-09443-z. <https://doi.org/10.1007/s10506-025-09443-z>

[5] H. Yamada, T. Tokunaga, R. Ohara, A. Tokutsu, K. Takeshita, and M. Sumida, “Japanese tort-case dataset for rationale-supported legal judgment prediction,” *Artificial Intelligence and Law*, vol. 33, pp. 783–807, 2025, doi: 10.1007/s10506-024-09402-0. <https://doi.org/10.1007/s10506-024-09402-0>

[6] K. Kadowaki and Y. Kano, “Japanese Legal Judgment Prediction Using ModernBERT and Generative AI-based Information Extraction,” *The Review of Socionetwork Strategies*, vol. 20, pp. 313–339, 2026, doi: 10.1007/s12626-026-00201-4. <https://doi.org/10.1007/s12626-026-00201-4>

[7] N. T. Dong et al., “Benchmarking Vietnamese Legal Knowledge of Large Language Models,” arXiv:2512.14554, ver. 7, Oct. 2026. <https://arxiv.org/abs/2512.14554v7>

[8] N. T.-H. Duong, M. N. Ho, T. V. Huynh, and K. V. Nguyen, “ViLegalNLI: Natural Language Inference for Vietnamese Legal Texts,” arXiv:2605.00116, 2026. <https://arxiv.org/abs/2605.00116>

[9] ALQAC 2026, “Legal Case Outcome Prediction with Evidence Retrieval,” official shared-task description, 2026. <https://sites.google.com/view/alqac2026/home>. Accessed: Dec. 1, 2026.

**Nguồn dữ liệu dự kiến — không phải bài báo bổ sung:** tmquan, `cbba-toaan-gov-vn`, Hugging Face: <https://huggingface.co/datasets/tmquan/cbba-toaan-gov-vn>. Khi thu thập cần lưu revision và ngày tải thực tế trong manifest.
