# Tổng quan nghiên cứu: LLM, dữ liệu pháp lý và bản án sơ thẩm

> **Phạm vi:** mười bài nhóm đã đọc và đối chiếu trong báo cáo trước, không phải tổng quan có tính hệ thống toàn thế giới. Các mô tả dưới đây nói đúng nhiệm vụ của từng bài; các đề xuất sau đó là giả thuyết **của nhóm**. Chưa thực hiện thí nghiệm mới trong bộ tài liệu này.

## 1. Bối cảnh và cách nhóm đọc tài liệu

Các công trình pháp lý tiếng Việt thường đánh giá hỏi đáp, suy luận trên cặp văn bản, chọn phương án, hoặc tìm điều luật; bản án công bố lại có nhiều vai người nói, nhiều yêu cầu trong cùng vụ, phần Viện kiểm sát, nhận định và quyết định của tòa. Muốn đánh giá dự đoán *từng yêu cầu*, phải chứng minh (i) tìm đúng yêu cầu cuối cùng, (ii) tìm đúng quyết định giải quyết nó, (iii) không đưa đáp án vào đầu vào dự đoán, và (iv) phân biệt dữ liệu gốc với nhãn đã được xác nhận. Hai bài Nhật [9], [10] cho thấy tầm quan trọng của dữ liệu chia trường và độ khó của trích xuất từ toàn văn, nhưng không cho phép tự động chuyển nhãn hoặc khái niệm pháp lý sang Việt Nam.

**Quy ước:** “giới hạn tác giả nêu” khác với “khoảng trống nhóm nhận thấy khi đối chiếu nhiều bài”. Một kết quả trên trắc nghiệm không phải baseline so được trực tiếp với F1 yêu cầu–quyết định. Quartile tạp chí không chuyển thành quartile cho bài hội nghị; không phỏng đoán hạng Scopus.

## 2. Các công trình đã đọc

| Số | Bài báo, nơi công bố | Nhiệm vụ và dữ liệu tác giả dùng | Bài học đúng phạm vi cho nhóm |
|---|---|---|---|
| **[1]** | [*Agentic RAG-Based Legal Advisory Chatbot: A Knowledge-Driven Approach for Vietnamese Legal System*](https://doi.org/10.5220/0013735400004000), IC3K 2025 | Hệ tư vấn/hỏi đáp luật Việt Nam bằng agent, router và truy hồi | Có thể học cách ghi nguồn và chi phí điều phối, **không** lấy điểm QA làm điểm dự đoán bản án. |
| **[2]** | [*MinLegal at VLSP2025-LegalSLM*](https://aclanthology.org/2025.vlsp-1.24/), VLSP 2025 | Fine-tuning mô hình nhỏ cho MCQ, NLI, tam đoạn luận | Dữ liệu tổng hợp hữu ích cho huấn luyện tác vụ của họ; không mặc nhiên là nhãn yêu cầu sơ thẩm. |
| **[3]** | [*Can Small Language Models Handle Vietnamese Legal Reasoning?*](https://aclanthology.org/2025.vlsp-1.23/), VLSP 2025 | Thử thích nghi mô hình nhỏ trên nhiều nhiệm vụ pháp lý, có corpus luật | Corpus có thể là nguồn truy hồi; kết quả câu hỏi luật không chứng minh khả năng ghép yêu cầu với quyết định. |
| **[4]** | [*ViLegalNLI: Natural Language Inference for Vietnamese Legal Texts*](https://arxiv.org/abs/2605.00116), bản đọc preprint 2026 | Tạo và kiểm tra dữ liệu suy luận premise–hypothesis pháp lý | Học cách rà soát bất đồng và tài liệu hóa chất lượng nhãn; cặp NLI khác bản án nhiều yêu cầu. |
| **[5]** | [*ViLegalLM: Language Models for Vietnamese Legal Text*](https://aclanthology.org/2026.findings-acl.1801/), Findings ACL 2026 | Mô hình thích nghi luật Việt và dữ liệu TF/MCQ/NLI | Checkpoint chuyên miền là đối chứng tiềm năng cho thí nghiệm **phù hợp kiến trúc**; checkpoint base không mặc nhiên biết nhận prompt JSON dài. |
| **[6]** | [*Data Augmentation and Hierarchical Chunking for Deep Retrieval in the Expansive Legal Landscape*](https://aclanthology.org/2025.vlsp-1.18/), VLSP 2025 | Metadata/bổ sung dữ liệu và chia đoạn phân cấp cho truy hồi văn bản luật | Bảo toàn cấu trúc điều–khoản khi xây kho luật; kiểm chứng metadata do mô hình tạo. |
| **[7]** | [*Integrating Knowledge Graph with Retrieval-Augmented Generation for Vietnamese Legal Question Answering*](https://doi.org/10.59232/DST-V5I1P101), 2026 | Graph và RAG cho hỏi đáp pháp luật | Nếu đưa graph vào, phải có phép so sánh với RAG thường cùng nguồn và model; không cần trong pilot chia trường. |
| **[8]** | [*Benchmarking Vietnamese Legal Knowledge of Large Language Models*](https://arxiv.org/abs/2512.14554), bản đọc 2026 | Benchmark đa nhiệm pháp lý Việt Nam, có tác vụ chọn quyết định theo phương án | Đã có nghiên cứu kết quả liên quan bản án; **MCQ chọn quyết định** không đồng nhất với trích và dự đoán cho từng yêu cầu từ toàn văn. |
| **[9]** | [Yamada và cộng sự, *Japanese tort-case dataset for rationale-supported legal judgment prediction*](https://doi.org/10.1007/s10506-024-09402-0), *Artificial Intelligence and Law* 33 (2025) | 3.477 bản án Nhật, nhiều tort instances/claims; Tort Prediction và Rationale Extraction | Cách phân biệt lời các bên, facts, lập luận và quyết định; **claim acceptance của Nhật không đồng nghĩa nhãn chấp nhận yêu cầu tố tụng Việt Nam**. |
| **[10]** | [Kadowaki & Kano, *Japanese Legal Judgment Prediction Using ModernBERT and Generative AI-based Information Extraction*](https://doi.org/10.1007/s12626-026-00201-4), *The Review of Socionetwork Strategies* 20 (2026) | TP/RE trên dữ liệu đã chia trường của [9]; nhánh IE dùng LLM trích spans từ toàn văn | Trích văn bản, xác nhận vị trí và **liên kết** tới đúng quyết định là các bài toán khác nhau; không gọi điểm trên input gold là điểm end-to-end. |

### Điểm cần đọc kỹ từ [9] và [10]

[9] xây dữ liệu chi tiết với 3.477 văn bản, 7.978 tort instances, 59.697 claims. **Claim** ở đó là lập luận/mệnh đề của các bên. Nhãn dự đoán tort và chấp nhận lập luận không phải nhãn “tòa chấp nhận yêu cầu trả đất” của nhóm. Bài kiểm tra độ nhất quán trên **25 văn bản gán độc lập**, sau đó tổ chức gán phần còn lại với lực lượng lớn hơn; không hiểu nhầm là chỉ 25 văn bản được gán. Nội dung được trích từ phần quyết định dùng làm nguồn đích, không phải đầu vào dự đoán. [9, mục 3–6]

[10] dùng gpt-oss-120b thử trích xuất không fine-tune từ toàn văn, so zero-shot với one-shot. Một phần đáng kể đầu ra không khớp nguyên văn và cần hậu xử lý; tác giả báo độ đo overlap và thêm tiêu chí overlap chặt hơn. **Bước tự động liên kết facts/claims tới quyết định và thử trọn pipeline từ IE đến dự đoán chưa được chứng minh hoàn tất**. Vì vậy “dùng LLM để chia trường” không thể coi là ý tưởng mới; giá trị của nhóm nằm ở kiểm chứng có nguồn, ghép đúng từng yêu cầu trong bối cảnh Việt Nam và đo tác động lỗi của tầng trước. [10, mục 4–6]

### Những bài có vẻ gần nhưng không dùng làm nhãn trực tiếp

[4] giải NLI, [5] gồm mô hình base và các tác vụ thích nghi, [8] là benchmark đa nhiệm có trắc nghiệm quyết định. Mỗi bài đóng góp cho **phương pháp hoặc baseline phù hợp**, nhưng không cung cấp sẵn bộ nhãn “yêu cầu cuối cùng ↔ quyết định sơ thẩm” cho bản án đất đai gốc của nhóm. [3] và [6] liên quan kho luật; [1] và [7] liên quan hệ truy hồi/hỏi đáp. Việc một nguồn không cung cấp nhãn đúng nhiệm vụ **không phải đánh giá thấp chất lượng nghiên cứu đó**.

## 3. Khoảng trống được diễn đạt ở mức có thể kiểm chứng

| RQ của nhóm | Căn cứ từ các bài đã đọc | Phép thử dự kiến |
|---|---|---|
| **RQ1 — Yêu cầu và quyết định** | [9] làm nổi bật nhiều đơn vị nội dung trong một vụ; [10] thử IE nhưng liên kết tự động còn là bước riêng; [8] có quyết định MCQ chứ không cùng đầu vào/đơn vị nhãn. | F1 theo yêu cầu cuối cùng, chủ thể và link yêu cầu–quyết định trên bản án Việt đã rà soát. |
| **RQ2 — Vai trò và bằng chứng nguồn** | [10] nêu sai lệch exact match và rủi ro độ đo overlap dễ; [9] phân tách nguồn trước/ở phần tòa. | **Trên cùng mô hình**, so JSON trực tiếp với ràng buộc trích nguyên câu, offset, vai đương sự/VKS/tòa và validator. |
| **RQ3 — OCR và nhiễu cấu trúc** | [9] nêu giới hạn hồ sơ công bố; [10] chứng tỏ sai số khi trích từ toàn văn. Kiểm kê của nhóm phát hiện metadata và font cần xem lại. | Cặp cùng bản án raw ↔ bản sửa có log/xác minh, đo lỗi trích và thay đổi kết quả sau đó. |
| **RQ4 — Truy hồi luật** | [3], [6], [7] nghiên cứu nguồn luật/truy hồi; [8] cho thấy RAG không phải lúc nào cũng cải thiện điểm chọn quyết định trong cấu hình của họ. | Trên cùng vụ/model, so không luật ↔ luật truy hồi được kiểm tra nội dung và thời điểm hiệu lực. |

Đây là khoảng trống **trong phạm vi các tài liệu đã đọc và giao thức nhóm định xây**, không phải tuyên bố “đầu tiên” hay một cuộc rà soát đầy đủ mọi nghiên cứu liên quan. RQ3/RQ4 chỉ đáng công bố nếu có đủ bản được kiểm chứng và phép thử kiểm soát yếu tố nhiễu.

## 4. Liên hệ với LLM-as-a-judge

Trong pilot, hai judge chạy mô hình tải miễn phí (Gemma và GLM) để **tìm lỗi chia trường**, không tự làm chuẩn. Công trình [Zheng và cộng sự, NeurIPS 2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/91f18a1287b398d378ef22505bf41832-Abstract-Datasets_and_Benchmarks.html) cho thấy judge có thể lệch vì thứ tự và độ dài câu trả lời; [Calderon và cộng sự, ACL 2025](https://aclanthology.org/2025.acl-long.782/) đặt ra việc kiểm định LLM thay người gán nhãn trên một mẫu có nhãn người. Hai bài này là **nguồn phương pháp đánh giá bổ sung**, không phải dữ liệu bản án hoặc bằng chứng rằng hai judge đã chọn phù hợp tiếng Việt.

Người rà soát kiểm tra cả ca hai judge bất đồng **và** mẫu ca cùng đồng ý. Chỉ gọi nhãn `gold` khi có quy tắc nhất quán, trích dẫn từ quyết định và xác nhận của người. Trường hợp cần kiến thức pháp lý bên ngoài hoặc OCR làm mất căn cứ thì để `unresolved`. Nếu sau pilot hai judge thường chấm sai, không dùng điểm judge làm kết quả chính thức.

## 5. Hệ quả cho thiết kế thí nghiệm

Không biến cuộc so **5 tên mô hình** thành câu trả lời cho **RQ2**. RQ2 đòi hỏi ablation trong cùng mô hình (đầu ra tự do ↔ đầu ra có dẫn chứng và kiểm tra). Với RQ1, báo tách độ chính xác *trích*, *liên kết*, *nhãn*, và tỷ lệ không thể kết luận. Với dự đoán, tách đầu vào chuẩn người xác nhận (oracle), đầu vào AI trích tự động và văn bản trước phán quyết. Tất cả mẫu trong cùng vụ/phiên bản đưa về một split; giữ khóa test trước khi chỉnh prompt.

**Tài liệu đọc chi tiết:** bản tổng hợp 10 bài đã biên soạn trước chứa nhiệm vụ, dataset, baseline, số liệu và ảnh trích từ PDF. File này cô đọng lập luận để nhóm viết *Introduction/Literature Review*; khi trích dẫn số cụ thể vào bài báo, cần kiểm lại bảng/mục/trang trong PDF từng công trình.
