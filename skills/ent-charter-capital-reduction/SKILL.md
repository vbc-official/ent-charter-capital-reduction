---
name: ent-charter-capital-reduction
description: >-
  Kích hoạt khi: Doanh nghiệp hoạt động kinh doanh liên tục từ 02 năm trở lên kể từ ngày đăng ký thành lập và muốn hoàn trả một phần vốn góp cho thành viên/cổ đông. Hướng dẫn quy trình giảm vốn điều lệ đúng điều kiện luật định (hoạt động liên tục trên 2 năm, do không góp đủ vốn trong 90 ngày hoặc mua lại phần vốn góp/cổ phần), kèm hồ sơ bảo đảm thanh toán nợ. Đầu ra: Nghị quyết/Quyết định và Biên bản họp về việc giảm vốn điều lệ.
---

# Thủ tục giảm vốn điều lệ hợp pháp và thông báo chủ nợ

> **Nhóm chuyên môn:** Pháp lý Doanh nghiệp & Đăng ký Kinh doanh | **Repository:** `vbc-official/ent-charter-capital-reduction`

## 1. Khi nào kích hoạt
- Doanh nghiệp hoạt động kinh doanh liên tục từ 02 năm trở lên kể từ ngày đăng ký thành lập và muốn hoàn trả một phần vốn góp cho thành viên/cổ đông.
- Thành viên hoặc cổ đông không góp đủ vốn trong thời hạn 90 ngày và công ty buộc phải đăng ký giảm vốn điều lệ theo số vốn thực góp.
- Công ty phải mua lại phần vốn góp của thành viên hoặc mua lại cổ phần theo yêu cầu của cổ đông.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Luật Doanh nghiệp số 59/2020/QH14 (Điều 68 cho TNHH 2TV, Điều 87 cho TNHH 1TV, Điều 112 và Điều 132-134 cho Công ty Cổ phần).
- Nghị định hướng dẫn về đăng ký doanh nghiệp hiện hành.
- Các quy định về báo cáo tài chính, kiểm toán và bảo đảm nghĩa vụ thanh toán nợ khi giảm vốn.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Lý do giảm vốn** | Giảm do hoàn trả vốn sau 2 năm hoạt động, do không góp đủ trong 90 ngày, hay do mua lại phần vốn góp/cổ phần. |
| **Báo cáo tài chính gần nhất** | Bảng cân đối kế toán và danh sách các khoản nợ, nghĩa vụ tài sản hiện có của công ty. |
| **Mức vốn trước và sau khi giảm** | Vốn điều lệ hiện tại, số vốn dự kiến giảm, mức vốn còn lại và tỷ lệ sở hữu sau khi giảm. |
| **Thông tin chủ nợ và cam kết** | Danh sách chủ nợ (nếu có) và phương án thanh toán đủ các khoản nợ và nghĩa vụ tài sản. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Kiểm tra điều kiện pháp lý để được giảm vốn điều lệ
  - Nếu hoàn trả vốn cho thành viên/cổ đông: xác minh công ty đã hoạt động liên tục từ 02 năm trở lên kể từ ngày đăng ký thành lập.
  - Kiểm tra báo cáo tài chính gần nhất để chứng minh bảo đảm thanh toán đủ các khoản nợ và nghĩa vụ tài sản khác sau khi đã hoàn trả.

### Bước 2: Thông qua Quyết định giảm vốn và rà soát nghĩa vụ nợ
  - Tổ chức họp HĐTV/ĐHĐCĐ hoặc Chủ sở hữu ban hành Quyết định giảm vốn điều lệ.
  - Lập văn bản cam kết bảo đảm thanh toán đủ các khoản nợ và nghĩa vụ tài sản khác sau khi giảm vốn.

### Bước 3: Thực hiện chi trả hoàn vốn hoặc điều chỉnh sổ sách
  - Thực hiện chuyển khoản hoàn trả phần vốn góp tương ứng theo tỷ lệ sở hữu (nếu hoàn trả vốn).
  - Nếu giảm vốn do chưa góp đủ trong 90 ngày: đối chiếu số vốn thực góp trên sổ sách kế toán và sao kê ngân hàng.

### Bước 4: Nộp hồ sơ đăng ký giảm vốn điều lệ
  - Chuẩn bị Thông báo thay đổi nội dung đăng ký doanh nghiệp, Quyết định, Biên bản họp, Báo cáo tài chính gần nhất (đối với trường hợp hoàn trả vốn).
  - Nộp hồ sơ trực tuyến qua Cổng thông tin quốc gia và nhận Giấy chứng nhận ĐKDN mới.

### Bước 5: Cập nhật nội bộ và thông báo cho các bên liên quan
  - Cập nhật Sổ đăng ký thành viên/cổ đông và thu hồi/cấp đổi Giấy chứng nhận phần vốn góp.
  - Thông báo cho ngân hàng, đối tác lớn hoặc cơ quan cấp phép chuyên ngành nếu mức vốn mới ảnh hưởng đến điều kiện ngành nghề.

## 5. Công thức & Quy tắc kiểm soát
- Điều kiện 2 năm: Đối với trường hợp hoàn trả một phần vốn góp, công ty phải hoạt động kinh doanh liên tục từ 02 năm trở lên (tính từ ngày đăng ký thành lập, trừ thời gian tạm ngừng) và phải bảo đảm thanh toán đủ nợ sau khi hoàn trả.
- Thời hạn xử lý khi không góp đủ vốn: Phải đăng ký thay đổi vốn điều lệ trong 30 ngày kể từ ngày cuối cùng phải góp đủ vốn (tức ngày thứ 90).
- Kiểm soát vốn pháp định: Vốn điều lệ sau khi giảm tuyệt đối không được thấp hơn mức vốn pháp định nếu công ty đang kinh doanh ngành nghề yêu cầu vốn pháp định.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Xin giảm vốn theo hình thức hoàn trả khi công ty chưa đủ 02 năm hoạt động liên tục.
- [!] Thiếu Báo cáo tài chính tại kỳ gần nhất với thời điểm quyết định giảm vốn hoặc trên BCTC thể hiện công ty mất khả năng thanh toán nợ ngắn hạn.
- [!] Giảm vốn điều lệ xuống thấp hơn mức vốn pháp định của ngành nghề đang đăng ký (như bất động sản, bảo vệ, lữ hành).

### Checklist đầu ra bắt buộc
- [ ] Nghị quyết/Quyết định và Biên bản họp về việc giảm vốn điều lệ.
- [ ] Báo cáo tài chính gần nhất kèm bản cam kết bảo đảm thanh toán đủ nợ.
- [ ] Thông báo thay đổi nội dung đăng ký doanh nghiệp và danh sách thành viên mới.
- [ ] Checklist kiểm tra điều kiện 2 năm và đối chiếu vốn pháp định ngành nghề.
