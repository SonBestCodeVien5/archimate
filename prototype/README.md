# Traceability Hub · Nhóm 08

Tải gói ZIP, giải nén rồi mở `index.html` trong trình duyệt. Có thể chạy ngoại tuyến. Mỗi lần tải lại hoặc chọn **Đặt lại demo** sẽ khôi phục dữ liệu ban đầu.

## Luồng trình chiếu

1. Chọn **Quyền chia sẻ** để xem GR-001 của Processor B trên lô LOT-2026-001 và GR-PUB-001 riêng của Retail E. Farm A cấp READ_ORIGIN và CREATE_PROCESSING_EVENT cho Processor B. Grant công bố của Retail E giới hạn ở PUBLIC_PROFILE / PUBLISH_PROFILE, mục đích PUBLISH_TRACE; có thể thu hồi độc lập.
2. Mở **Tổng quan**, lần lượt chọn các bước 1 đến 4. Trở về Tổng quan sau mỗi bước. Mỗi nút chuyển sang đúng vai trò. Retail E được duyệt hồ sơ bàn giao sau chế biến bằng GR-PUB-001. GR-004 hết hạn nên Retail E vẫn bị từ chối khi đọc hồ sơ nguồn.
3. Để bổ sung các công đoạn ở Hình 12, sau bước 2 chọn Logistics C rồi Inspector D. Với mỗi bên, mở **Sự kiện** và chọn **Thêm sự kiện**. `idempotency_key` tùy chọn giúp bỏ qua lần retry; IoT loại trùng theo cặp `device_id` / `message_id`. Quay lại bước 3 để công bố.
4. Sau khi xem QR, chọn Farm A trong danh sách tổ chức rồi chọn **B-03 · Thử sửa thu hoạch**. Đối chiếu quyết định DENY với **Audit log** của Processor B. Chuyển về Farm A để kiểm tra bản ghi thu hoạch vẫn nguyên vẹn. Mở Audit log với Platform Admin để xem cách phê duyệt mục đích và thời hạn; mặc định bị từ chối.
5. Chọn **Đặt lại demo**. Farm A thu hồi GR-001 trong **Quyền chia sẻ**. Thử lại bước 1. Để thử đính chính, chọn Farm A, mở **Sự kiện** và ghi 95 kg thay cho 100 kg. Bản gốc vẫn còn.

Đây là mô phỏng một lô trong bộ nhớ trình duyệt. Bộ chọn vai trò phục vụ trình diễn. Phiên, Membership và trạng thái hiệu lực được giả lập; `org` tự khai trong payload không đổi tổ chức của phiên. QR chỉ trả PublicTraceProfile đã duyệt và việc mở trang Consumer được ghi audit. Mọi TraceEvent trong lô dùng một chuỗi SHA-256 theo thứ tự, gồm cả lý do và trường đính chính; chuỗi chỉ được tính trong trình duyệt, không được neo bởi backend. Bản ghi `confirmed` không thể bị ghi đè. Việc chuyển vai trò và ẩn giao diện không bảo vệ dữ liệu trên máy người xem.

## Kiểm tra lại

Chỉ cần Node.js và Playwright khi chạy kiểm thử tự động. Chạy từ thư mục chứa index.html với playwright-core và Chromium của Playwright đã cài.

```sh
node test.cjs
```

Trong bản checkout đầy đủ, `node test.cjs --figures` chụp lại các bảng từ giao diện và cập nhật SVG, PNG của P-01 và P-02 trong models/archimate. Thời gian trên ảnh thay đổi theo lượt chạy.

[Nhật ký ngày 13 và 14/12/2026](results.txt) giữ cả kết quả cũ và lượt chạy mới. T-01 đến T-13 tương ứng với Phụ lục D. Quyết định kiểm quyền được ghi trước khi thực thi. Kết quả ghi dùng chung `correlation_id`.

- **T-08 và T-10** kiểm tra tổ chức tự khai trong yêu cầu và phát hiện thay đổi nội dung đính chính. Bộ kiểm thử còn thử công bố khi lịch sử bị sửa.
- **T-11** gửi lại cùng `idempotency_key`. Nếu cấp quyền chế biến với mục đích riêng như `PROCESS_BATCH`, nhập đúng giá trị ở **Kiểm tra quyền** trước khi chuyển sang **Sự kiện**.
- **T-13** dùng Farm A, mở **Sự kiện** và chọn **Nhận phép đo** hai lần với cùng mã thiết bị và bản tin.
- **T-14** thử đọc nhật ký toàn hệ thống trước khi duyệt, khi đúng hoặc sai mục đích và sau khi hết hạn. Nút phê duyệt mô phỏng quyết định của người phụ trách kiểm toán.
- **T-15** thu hồi GR-PUB-001 rồi thử công bố lại. Trong **Quyền chia sẻ**, Farm A có thể cấp lại cho Retail E bằng `PUBLIC_PROFILE`, `PUBLISH_PROFILE` và `PUBLISH_TRACE`. Processor B không được nhận quyền này. Việc cấp lại không mở quyền đọc nguồn gốc cho Retail E.
