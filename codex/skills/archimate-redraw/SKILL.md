---
name: archimate-redraw
description: Dựng lại hoặc rà soát mô hình ArchiMate, sơ đồ BPMN, ERD và các tệp kiến trúc liên quan cho đồ án IT4350 chủ đề XII, biến thể C, từ báo cáo và cẩm nang trỏ bởi docs.txt.
---

# Dựng lại sơ đồ IT4350

1. Mở Google Doc trong `docs.txt`. Đọc Phụ lục A để xác định mã, loại và mức ưu tiên của sơ đồ. Chỉ lấy mục hướng dẫn tương ứng ở Tab 2 mục D và phần nội dung liên quan ở Tab 1. Dùng PDF đề bài để kiểm tra yêu cầu giao nộp. Khi thiếu căn cứ, ghi `[CẦN XÁC NHẬN]` và giữ riêng giả định với các dữ kiện xác nhận.
2. Chốt câu hỏi kiến trúc của view rồi lập bảng phần tử, loại, quan hệ và hướng. Giữ nguyên các ID FR/NFR/ADR trong nguồn. Tái sử dụng `Organization`, `Batch`, `SharingGrant`, `TraceEvent`, `CorrectionEvent`, `IoTReading`, `Certificate`, `PublicTraceProfile` khi chúng xuất hiện ở nhiều view.
3. Với ArchiMate, dùng JSON mẫu và lệnh ở [hướng dẫn](../../README.md). Dùng `archimate.validate_model` rồi `archimate.build_exchange`. Nếu MCP chưa được nạp, chạy hai lệnh Python tương ứng. Nhập `*.exchange.xml` vào Archi, kiểm tra từng loại quan hệ và chiều, rồi lưu `.archimate`. Sắp view trong các nhóm Motivation, Business, Data, Application, Technology và Migration. Xuất SVG hoặc PNG theo mã sơ đồ và kiểm tra nhãn, đường nối và khả năng đọc ở tỷ lệ dùng trong báo cáo.
4. B-02 và B-03 dùng `.bpmn` với diagram interchange để mở lại được trong trình biên tập. Dùng sequence flow trong cùng pool và message flow giữa các pool. B-03 phải thể hiện kết quả DENY và ghi audit khi Processor B yêu cầu UPDATE_HARVEST trên Harvest Event của Farm A, trong khi grant chỉ có READ_ORIGIN và CREATE_PROCESSING_EVENT. Với C-01, giữ Data Object ở mức logic trong ArchiMate và đưa khóa, cardinality vào ERD bổ trợ nếu cần.
5. Khi dựng lại báo cáo, dùng Tab 1 cho phần nội dung, nối số hình với mã view và giữ link đến nguồn chỉnh sửa. Cập nhật ADR hoặc ma trận truy vết khi thay đổi quyết định hay phạm vi yêu cầu. Với bộ nộp đầy đủ, kiểm tra 25–35 trang nội dung chính, 10–12 slide, ít nhất hai ADR và ba yêu cầu được truy vết. Chạy một tình huống chính, một ngoại lệ trong prototype và ghi kết quả thực tế. Kiểm tra danh mục 6–8 rủi ro có đối sách.

## Kiểm tra theo biến thể C

- Thể hiện rõ dữ liệu riêng của tenant và grant liên doanh nghiệp theo lô, hành động, phạm vi và thời hạn. Gắn FR-04 với chia sẻ và FR-06 với quyết định ủy quyền.
- Thể hiện đính chính FR-08 bằng sự kiện mới tham chiếu sự kiện gốc. Kiểm tra Audit cho cả ALLOW và DENY, và dữ liệu công khai của QR theo FR-10.
- Đối chiếu ý nghĩa của các quan hệ trong Archi. Kiểm tra cấu trúc JSON và tham chiếu XML chỉ xác nhận các phần tử nối đúng đầu mối đã khai báo.
