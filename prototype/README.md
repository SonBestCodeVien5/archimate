# Traceability Hub · Nhóm 08

Tải gói ZIP, giải nén rồi mở `index.html` trong trình duyệt. Có thể chạy ngoại tuyến. Mỗi lần tải lại hoặc chọn **Đặt lại demo** sẽ khôi phục dữ liệu ban đầu.

## Luồng trình chiếu

1. Chọn **Quyền chia sẻ** để xem GR-001 của Processor B trên lô LOT-2026-001. Farm A đã cấp READ_ORIGIN và CREATE_PROCESSING_EVENT.
2. Mở **Tổng quan**, lần lượt chọn các bước 1 đến 4. Trở về Tổng quan sau mỗi bước. Mỗi nút chuyển sang đúng vai trò. Retail E được duyệt hồ sơ bàn giao sau chế biến. GR-004 hết hạn nên Retail E vẫn bị từ chối khi đọc hồ sơ nguồn.
3. Để bổ sung các công đoạn ở Hình 12, sau bước 2 chọn Logistics C rồi Inspector D. Với mỗi bên, mở **Sự kiện** và chọn **Thêm sự kiện**. Quay lại bước 3 để công bố.
4. Sau khi xem QR, chọn Farm A trong danh sách tổ chức rồi chọn **B-03 · Thử sửa thu hoạch**. Đối chiếu quyết định DENY với **Audit log** của Processor B. Chuyển về Farm A để kiểm tra bản ghi thu hoạch.
5. Chọn **Đặt lại demo**. Farm A thu hồi GR-001 trong **Quyền chia sẻ**. Thử lại bước 1. Để thử đính chính, chọn Farm A, mở **Sự kiện** và ghi 95 kg thay cho 100 kg. Bản gốc vẫn còn.

Đây là mô phỏng một lô trong bộ nhớ trình duyệt. Bộ chọn vai trò phục vụ trình diễn. Phiên, Membership và trạng thái hiệu lực được giả lập. QR mô phỏng phản hồi công khai. Việc chuyển vai trò và ẩn giao diện không bảo vệ dữ liệu trên máy người xem.

## Kiểm tra lại

Chỉ cần Node.js và Playwright khi chạy kiểm thử tự động. Chạy từ thư mục chứa index.html với playwright-core và Chromium của Playwright đã cài.

```sh
node test.cjs
```

Trong bản checkout đầy đủ, `node test.cjs --figures` chụp lại các bảng từ giao diện và cập nhật SVG, PNG của P-01 và P-02 trong models/archimate. Thời gian trên ảnh thay đổi theo lượt chạy.

[Nhật ký ngày 13 và 14/12/2026](results.txt) ghi các quyết định quan sát được. T-01 đến T-07, T-09 và T-12 đã được kiểm tra ở mức mô phỏng. Lượt chạy ngày 14/12 bổ sung hai bước cho T-09. Sau chế biến, Platform Administrator bị từ chối khi thử công bố hồ sơ (T-09c), còn Retail Receiver của Retail E được phép công bố (T-09d). T-06 kiểm tra riêng quyền đọc hồ sơ nguồn khi grant hết hạn. T-08, T-10, T-11 và T-13 cần kiểm tra riêng cho ngữ cảnh phiên, tính toàn vẹn và xử lý yêu cầu trùng.
