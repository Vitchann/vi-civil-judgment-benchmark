# Phân công 1.000 bản cho ba người

**Đây là bảng phân công, chưa phải 1.000 bản đã được chia sáu trường.**

Phân công cho Hung, An, Viet; các bản vẫn đang chờ chia nội dung.

## Khối lượng

| Người | Chia trường riêng | Kiểm tra bản người khác | Làm chung độc lập |
|---|---:|---:|---:|
| Hung | 333 | 332 | 3 |
| An | 332 | 333 | 3 |
| Viet | 332 | 332 | 3 |

Vietó 997 bản phân công riêng và 3 bản cả nhóm làm chung: tổng 1.000 tài liệu duy nhất.
Vietác cột vai trò là việc khác nhau trên cùng bản, không cộng thành số bản nguồn.

## Ba bản làm chung trước

- [29104](../../dataset/markdown/29104.md): tiêu đề L8–L11 nêu tranh chấp đòi quyền sử dụng đất và hợp đồng chuyển nhượng.
- [31680](../../dataset/markdown/31680.md): tiêu đề L8–L11 nêu tranh chấp đòi lại quyền sử dụng đất.
- [40736](../../dataset/markdown/40736.md): tiêu đề L8–L11 nêu tranh chấp hợp đồng thuê quyền sử dụng đất.

Đây là ứng viên có tiêu đề đã xem; mỗi người vẫn phải đọc và xác nhận phạm vi thực tế.
Vietả ba chia độc lập cùng nguồn trước khi xem đầu ra của nhau. Lưu bất đồng trước thảo luận, cập nhật hướng dẫn có phiên bản rồi làm phần còn lại.

## Luân phiên vai trò

- Hung chia → An kiểm tra → Viet phân xử khi cần.
- An chia → Viet kiểm tra → Hung phân xử khi cần.
- Viet chia → Hung kiểm tra → An phân xử khi cần.

Người kiểm tra phải đọc nguồn và ghi nhận xét, không chỉ kiểm tra JSON. Trường hợp không đủ căn cứ vẫn giữ nhãn null và lý do.

## Vietác file dùng hằng ngày

- [phan_cong_1000.csv](phan_cong_1000.csv): toàn bộ danh sách, nguồn và ba vai trò.
- [nguoi_Hung.csv](nguoi_Hung.csv), [nguoi_An.csv](nguoi_An.csv), [nguoi_Viet.csv](nguoi_Viet.csv): việc chia và kiểm tra của từng người.
- [ba_ban_lam_chung.csv](ba_ban_lam_chung.csv): ba bản hiệu chỉnh hướng dẫn.
- [run_manifest.json](run_manifest.json): cách chia, hash nguồn và kết quả kiểm tra.

## Quy tắc thực hiện

Mỗi bản phải xác định nguồn và phạm vi, chia sáu trường theo rule.md, nhận diện yêu cầu trong đúng cutoff; đáp án và trích quyết định lưu riêng. Ghi người làm, người kiểm tra, thời điểm và bản trước/sau sửa.
Không tạo mẫu riêng chỉ vì có thêm câu yêu cầu hoặc thêm khoản tiền. Không coi lời một bên là sự thật chung; rút/đình chỉ không đồng nghĩa bác yêu cầu.
Ngoài phạm vi hoặc không đủ nguồn: đánh dấu, giữ bản và báo lại, không tự thay bản dễ hơn. Số bản phân công không phải số bản đất đai đã xác nhận.
Vietác yêu cầu trong cùng bản được người phụ trách bản xử lý cùng nhau. Chưa kiểm tra trùng gần hoặc các văn bản khác nhau thuộc cùng vụ; khi phát hiện cần điều chỉnh phân công và lưu lý do.

## Vietách cân đối

Giữ thứ tự nguồn và mã tài liệu để đối chiếu. Phân 997 bản theo thuật toán xác định: xét văn bản dài trước, giao người có tổng ký tự thấp nhất nhưng chưa vượt chỉ tiêu 333/332/332. Độ dài chỉ là chỉ báo khối lượng, chưa đo độ khó pháp lý.
Đây là phân công lao động, không phải chia train/validation/test. Mọi đầu việc đang pending_annotation; không có nhãn kết quả hoặc xác nhận kiểm tra của người trong bảng này.
