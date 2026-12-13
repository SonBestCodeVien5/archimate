# Nhóm 08 · Kịch bản bảo vệ IT4350

Mở [bộ slide Canva HUST](https://www.canva.com/d/iLSLE5-f69LId1a) để trình chiếu trong **10 phút**, sau đó dành **5 phút hỏi đáp**. Không cần nộp bản slide. Dùng một lô xuyên suốt buổi trình bày để người nghe theo dõi quyền của từng bên.

## Trước giờ trình chiếu

- [ ] Kiểm tra cổng HDMI và VGA trên máy tính và máy chiếu. Mang cáp và đầu chuyển phù hợp, thử kết nối tại phòng trước giờ trình bày.
- [ ] Bật chế độ nhân đôi màn hình, chọn đúng nguồn vào của máy chiếu. Kiểm tra từ cuối phòng xem có đọc được nhãn ALLOW, DENY và mã lô hay chưa.
- [ ] Mở sẵn slide, bản PDF dự phòng và prototype trên máy. Tắt thông báo, đặt lại dữ liệu mẫu và thử chuyển từ slide sang trình duyệt rồi quay về.
- [ ] Tập đủ một lượt có bấm giờ, kể cả thời gian đổi người. Mỗi thành viên tự giải thích phần mình phụ trách, đối chiếu với nguồn và kiểm tra lại nội dung có AI hỗ trợ.

## Kịch bản 10 phút

| Thời gian | Người trình bày | Hình chiếu và lời dẫn |
|---|---|---|
| 00:00–00:35 | Trần Phương Nam | **1 · Bài toán.** Processor B cần biết nguồn gốc lô LOT-2026-001 để chế biến. Nếu phát hiện số liệu thu hoạch sai, Processor B có được sửa trực tiếp bản ghi của Farm A không? |
| 00:35–01:10 | Nam | **2 · Bốn bên tham gia.** Farm Data Owner quyết định chia sẻ. Processor Operator ghi nhận công đoạn của mình. Người tiêu dùng chỉ xem hồ sơ đã công bố. |
| 01:10–02:05 | Nam | **3 · B-02.** Chỉ theo bốn bên trên BPMN. Farm A gửi yêu cầu, nền tảng kiểm tra và kích hoạt quyền, Processor B ghi sự kiện rồi bàn giao. Retail E kiểm tra hồ sơ trước khi công bố QR. |
| 02:05–03:00 | Nam | **4 · B-03.** Quyền đọc nguồn gốc và ghi chế biến không bao gồm sửa thu hoạch. Hệ thống trả 403 và lưu lý do. Chuyển sang Quốc Anh để chỉ ra dữ liệu nào được giữ lại. |
| 03:00–04:00 | Nguyễn Quốc Anh | **5 · C-01.** Chỉ từ Batch sang SharingGrant và TraceEvent. Khi cần sửa sai, chủ thể có thẩm quyền thêm CorrectionEvent tham chiếu sự kiện gốc. |
| 04:00–05:00 | Quốc Anh | **6 · C-04.** Lần theo quyết định từ kiểm tra quyền đến ghi sự kiện. Cả ALLOW và DENY đều tạo AuditRecord. Chỉ ALLOW đi tiếp đến Append Event. |
| 05:00–06:00 | Quốc Anh | **7 · D-02.** Chỉ đường đi qua Gateway, dịch vụ kiểm tra quyền và dịch vụ truy xuất. Đối chiếu với đường QR chỉ đọc PublicTraceProfile. Dùng D-01 khi cần giải thích phương án triển khai đích. |
| 06:00–07:00 | Nguyễn Khánh Sơn | **8 · E-01.** Từ quản lý rời rạc đến định danh và quản lý lô, chia sẻ có kiểm soát, kiểm chứng lịch sử rồi công bố QR. Đối chiếu WP-02 và WP-06 với Bảng 10. |
| 07:00–09:15 | Khánh Sơn | **9 · Demo.** Chạy hai tình huống dưới đây. Dự phòng bằng Hình 12 và 13 nếu trình duyệt gặp lỗi. |
| 09:15–10:00 | Khánh Sơn | **10 · Kết luận.** Trả lời câu hỏi mở đầu bằng quyết định DENY và lịch sử lô. Nêu giới hạn của mô phỏng trên trình duyệt và phần phải kiểm chứng khi triển khai thật. |

## Demo trong 2 phút 15 giây

1. **75 giây cho luồng hợp lệ.** Chỉ ra GR-001 của Processor B trên lô LOT-2026-001. Đọc nguồn gốc, ghi sự kiện chế biến và chỉ ra bản ghi mới trong lịch sử. Chọn bước 3 để Retail E duyệt, sau đó mở hồ sơ QR đã công bố và đối chiếu với dữ liệu nội bộ.
2. **60 giây cho ngoại lệ.** Chọn lại Farm A và ghi nhớ số sự kiện. Dùng Processor B yêu cầu UPDATE_HARVEST trên HARVEST-EVENT-001. Đối chiếu DENY với nhật ký, chuyển về Farm A để chỉ ra sự kiện thu hoạch còn nguyên và số sự kiện nghiệp vụ không tăng.

## Trang 11 · Hỏi đáp trong 5 phút

Mỗi người trả lời phần mình phụ trách bằng quyết định thiết kế, lý do và bằng chứng trên hình hoặc prototype. Nếu chưa kiểm chứng, nêu rõ giả định và cách kiểm tra.

- **Nam — Vì sao B-02 chỉ có bốn bên?** Sơ đồ tập trung vào cấp quyền, ghi chế biến và công bố. Các trách nhiệm vận chuyển và kiểm định nằm trong ma trận RACI ở Phụ lục C.1.
- **Quốc Anh — Vì sao đã có vai trò vẫn cần grant?** Vai trò xác định loại thao tác. Grant giới hạn thao tác của đối tác theo lô, phạm vi, mục đích và thời hạn. Đối chiếu B-03 với C-04 và D-02.
- **Khánh Sơn — Làm sao biết thu hồi có hiệu lực?** Theo T-02 và T-07, thử cùng một yêu cầu đọc trước và sau khi thu hồi GR-001, đối chiếu hai quyết định trong nhật ký.
- **Cả nhóm — AI hỗ trợ phần nào?** Mỗi người nêu đúng công cụ đã dùng, sản phẩm được hỗ trợ và cách tự kiểm tra. Chuẩn bị giải thích ít nhất một lựa chọn thiết kế của mình mà không cần đọc slide.

Nguồn để dựng slide gồm [các hình ArchiMate](../models/archimate/), [hai sơ đồ BPMN](../models/bpmn/) và [hướng dẫn đọc C/D](../models/chen-hinh-phase-CD.md).
