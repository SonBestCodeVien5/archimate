# Đồ án Kiến trúc hệ thống thông tin IT4350

Kho GitHub dùng chung của nhóm ba thành viên thực hiện chủ đề XII, biến thể C. Nhóm lưu mô hình ArchiMate, sơ đồ xuất cho báo cáo và công cụ dựng mô hình tại đây.

## Tệp dự án

- [Prototype ngoại tuyến và hướng dẫn demo](prototype/README.md) kèm [nhật ký kiểm thử](prototype/results.txt).
- [Slide Canva](https://www.canva.com/design/DAHdn2EU_Ak/view) và [slide HTML](docs/slides.html) gồm 10 trang trình bày và 1 trang hỏi đáp. Cả hai bản đã cập nhật sơ đồ và kết quả kiểm thử. Xem [kịch bản bảo vệ](docs/trinh-bay.md) để tập trình chiếu và demo.
- [Mô hình tổng A–E](models/archimate/variant-c-updated.archimate) gồm 9 view. Các tệp nguồn theo pha là `phase-abe.json`, `phase-c.json` và `phase-d.json`.
- [B-02 và B-03](models/bpmn/) gồm nguồn BPMN và ảnh PNG. [ERD bổ trợ C-01](models/erd/C-01-ERD.md) mô tả khóa và bội số quan hệ.
- [Mô hình và sơ đồ](models/archimate/) gồm tệp `.archimate` để mở trong Archi, nguồn JSON, XML trao đổi và ảnh xuất PNG/SVG.
- [Hướng dẫn cài đặt và dựng mô hình](codex/README.md) trình bày cách thiết lập công cụ và xuất mô hình sang Archi.
- [Kết quả xử lý R-01 đến R-25 và truy vết](models/doi-chieu-review.md).

## Đối chiếu trách nhiệm công bố QR

[B-01](models/archimate/B-01%20Business%20Actor%20Role%20Collaboration.png) phân biệt nhà bán lẻ (Retail Organization) và đơn vị vận hành (Platform Operator). Trong [B-02](models/bpmn/B02.png), Platform kiểm tra yêu cầu chia sẻ, còn Retail E nhận lô từ Processor B. [C-03](models/archimate/C-03%20Application%20Usage.png) giao bước duyệt và công bố cho Retail Receiver. Nhật ký T-09c và T-09d ghi kết quả khi quản trị viên và nhà bán lẻ lần lượt thử công bố cùng một hồ sơ. Retail E dùng GR-PUB-001 theo lô, độc lập với GR-004 đã hết hạn. T-15 kiểm tra việc thu hồi riêng quyền công bố.

## Làm việc cùng nhóm

Lấy liên kết báo cáo và cẩm nang qua kênh nội bộ của nhóm rồi lưu vào `docs.txt` ở thư mục gốc. Khi sửa sơ đồ, giữ mã sơ đồ để cả nhóm tra cứu được trong báo cáo. Nếu thay đổi ảnh dùng trong báo cáo, cập nhật cả tệp nguồn chỉnh sửa được và ảnh xuất.
