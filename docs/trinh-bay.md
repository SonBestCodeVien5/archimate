# Nhóm 08 · Kịch bản bảo vệ IT4350

Mở [bản HTML mới nhất](slides.html) để trình chiếu trong **10 phút**, sau đó dành **5 phút hỏi đáp**. Không cần nộp bản slide. Dùng một lô xuyên suốt buổi trình bày để người nghe theo dõi quyền của từng bên.

## Trước giờ trình chiếu

- [ ] Kiểm tra cổng HDMI và VGA trên máy tính và máy chiếu. Mang cáp và đầu chuyển phù hợp, thử kết nối tại phòng trước giờ trình bày.
- [ ] Bật chế độ nhân đôi màn hình, chọn đúng nguồn vào của máy chiếu. Kiểm tra từ cuối phòng xem có đọc được nhãn ALLOW, DENY và mã lô hay chưa.
- [ ] Mở sẵn slide và [prototype](../prototype/index.html) trên máy. Giữ nguyên cấu trúc thư mục khi tải về. Trong bản HTML, dùng phím mũi tên để chuyển trang, F để trình chiếu và Z để phóng hình. Tắt thông báo, đặt lại dữ liệu mẫu và thử chuyển từ slide sang trình duyệt rồi quay về.
- [ ] Tập đủ một lượt có bấm giờ, kể cả thời gian đổi người. Mỗi thành viên tự giải thích phần mình phụ trách, đối chiếu với nguồn và kiểm tra lại nội dung có AI hỗ trợ.

## Kịch bản 10 phút

| Thời gian | Người trình bày | Hình chiếu và lời dẫn |
|---|---|---|
| 00:00–00:35 | Trần Phương Nam | **1 · Bài toán.** Processor B cần biết nguồn gốc lô LOT-2026-001 để chế biến. Nếu phát hiện số liệu thu hoạch sai, Processor B có được sửa trực tiếp bản ghi của Farm A không? |
| 00:35–01:10 | Nam | **2 · B-01.** Giới thiệu năm cặp tác nhân và vai trò. Farm A quyết định chia sẻ, Processor B ghi sự kiện chế biến, Retail E duyệt hồ sơ bàn giao và công bố QR. Đơn vị vận hành quản trị nền tảng. Người tiêu dùng chỉ tra cứu hồ sơ đã công bố. |
| 01:10–02:05 | Nam | **3 · B-02.** Lần theo bốn pool trên BPMN. Farm A gửi yêu cầu. Platform kiểm tra thẩm quyền và phạm vi, sau đó kích hoạt quyền nếu hợp lệ. Processor B đọc dữ liệu, ghi sự kiện rồi bàn giao lô. Nếu hồ sơ thiếu, Retail E yêu cầu Processor B bổ sung. Hệ thống kiểm tra PUBLISH_PROFILE trên lô trước khi cho công bố. |
| 02:05–03:00 | Nam | **4 · B-03.** Quyền đọc nguồn gốc và ghi chế biến không bao gồm sửa thu hoạch. Hệ thống trả 403 và lưu lý do. Chuyển sang Quốc Anh để chỉ ra dữ liệu nào được giữ lại. |
| 03:00–04:00 | Nguyễn Quốc Anh | **5 · C-01.** Chỉ từ Batch sang SharingGrant và TraceEvent. Khi cần sửa sai, chủ thể có thẩm quyền thêm CorrectionEvent tham chiếu sự kiện gốc. |
| 04:00–05:00 | Quốc Anh | **6 · C-04.** Lần theo quyết định từ kiểm tra quyền đến ghi sự kiện. Ghi AuditRecord trước khi chuyển tiếp. Chỉ ALLOW đi tiếp đến Append Trace Event. Dùng correlation_id để đối chiếu quyết định với kết quả ghi. |
| 05:00–06:00 | Quốc Anh | **7 · D-02.** Chỉ đường đi qua Gateway, dịch vụ kiểm tra quyền và dịch vụ truy xuất. Đối chiếu với đường QR chỉ đọc PublicTraceProfile. Dùng D-01 khi cần giải thích phương án triển khai đích. |
| 06:00–07:00 | Nguyễn Khánh Sơn | **8 · E-01.** Từ quản lý rời rạc đến định danh và quản lý lô, chia sẻ có kiểm soát, kiểm chứng lịch sử rồi công bố QR. Đối chiếu WP-02 và WP-06 với Bảng 10. |
| 07:00–09:15 | Khánh Sơn | **9 · Demo.** Chạy hai tình huống dưới đây. Dự phòng bằng Hình 12 và 13 nếu trình duyệt gặp lỗi. |
| 09:15–10:00 | Khánh Sơn | **10 · Kết luận.** T-04 từ chối Processor B sửa thu hoạch và giữ nguyên bản gốc. T-09c từ chối quản trị viên công bố QR, T-09d cho phép Retail E công bố. Cả 13 ca trong Phụ lục D đều đạt ở mức mô phỏng, gồm kiểm tra phiên, chuỗi băm và xử lý dữ liệu trùng. |

## Demo trong 2 phút 15 giây

1. **75 giây cho luồng hợp lệ.** Chỉ ra GR-001 của Processor B trên lô LOT-2026-001. Đọc nguồn gốc, ghi sự kiện chế biến và chỉ ra bản ghi mới trong lịch sử. Chọn bước 3 để Retail E duyệt, sau đó mở hồ sơ QR đã công bố và đối chiếu với dữ liệu nội bộ.
2. **60 giây cho ngoại lệ.** Chọn lại Farm A và ghi nhớ số sự kiện. Dùng Processor B yêu cầu UPDATE_HARVEST trên HARVEST-EVENT-001. Đối chiếu DENY với nhật ký, chuyển về Farm A để chỉ ra sự kiện thu hoạch còn nguyên và số sự kiện nghiệp vụ không tăng.

## Trang 11 · Hỏi đáp trong 5 phút

Mỗi người trả lời phần mình phụ trách bằng quyết định thiết kế, lý do và bằng chứng trên hình hoặc prototype. Nếu chưa kiểm chứng, nêu rõ giả định và cách kiểm tra.

- **Nam — Retail E có phải đơn vị vận hành nền tảng không?** Đây là hai tổ chức độc lập. Trong B-01, Retail Organization đảm nhiệm vai trò Retail Receiver, còn Platform Operator đảm nhiệm vai trò Platform Administrator. Trong B-02, pool Platform mô tả hệ thống kiểm tra yêu cầu chia sẻ. Retail E là nhà bán lẻ duyệt hồ sơ bàn giao và công bố QR.
- **Nam — Vì sao số bên ở mỗi hình và bảng khác nhau?** Bảng 1 nêu nhu cầu của bảy nhóm. B-01 chọn năm cặp tác nhân và vai trò. B-02 dùng bốn pool để mô tả luồng từ yêu cầu chia sẻ đến công bố QR. Cả hai hình đều lược bớt logistics và kiểm định. Ma trận RACI ở Phụ lục C.1 vẫn phân công cho cả sáu tổ chức, gồm hai bên này. Người tiêu dùng chỉ tra cứu sau khi có QR nên không có cột trong RACI hay pool riêng ở B-02.
- **Quốc Anh — Retail E duyệt QR được thì có đọc được hồ sơ nguồn không?** [C-03](../models/archimate/C-03%20Application%20Usage.png) giao Retail Receiver duyệt hồ sơ bàn giao. GR-PUB-001 cho phép PUBLISH_PROFILE theo lô. Thử thu hồi quyền này ở T-15. Quyền đọc nguồn gốc phụ thuộc grant riêng. GR-004 hết hạn nên T-06 trả DENY ngay cả khi Retail E có quyền công bố. Đối chiếu [nhật ký T-06, T-09c và T-09d](../prototype/results.txt).
- **Khánh Sơn — Làm sao biết thu hồi có hiệu lực?** Theo T-02 và T-07, thử cùng một yêu cầu đọc trước và sau khi thu hồi GR-001, đối chiếu hai quyết định trong nhật ký.
- **Cả nhóm — AI hỗ trợ phần nào?** Mỗi người nêu đúng công cụ đã dùng, sản phẩm được hỗ trợ và cách tự kiểm tra. Chuẩn bị giải thích ít nhất một lựa chọn thiết kế của mình mà không cần đọc slide.

Nguồn để dựng slide gồm [các hình ArchiMate](../models/archimate/), [hai sơ đồ BPMN](../models/bpmn/) và [hướng dẫn đọc C/D](../models/chen-hinh-phase-CD.md).
