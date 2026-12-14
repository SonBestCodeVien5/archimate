# Đối chiếu hình Phase C và D với báo cáo

Tab “bản chính thức” đã có Hình 5–10. Khi sửa sơ đồ, thay ảnh trong ô ngay trên chú thích tương ứng và đối chiếu phần giải thích ở cùng mục.

| Hình | Mã | Ảnh trong `models/archimate/` | Chú thích | Mục |
|---|---|---|---|---|
| 5 | C-01 | `C-01 Logical Data View.png` | (C-01) | 4.1 |
| 6 | C-02 | `C-02 Application Cooperation.png` | (C-02) | 5.1 |
| 7 | C-03 | `C-03 Application Usage.png` | (C-03) | 5.2 |
| 8 | C-04 | `C-04 Authorize, Append Event & Audit.png` | (C-04) | 5.3 |
| 9 | D-01 | `D-01 Technology Infrastructure & Deployment.png` | (D-01) | 6.1 |
| 10 | D-02 | `D-02 Security & Authorization Zones.png` | (D-02) | 6.2 |

Khóa và cardinality chi tiết của C-01 nằm ở [ERD bổ trợ](erd/C-01-ERD.md). Có thể đưa ERD vào phụ lục cạnh Phụ lục C.2.

## Cách đọc từng hình

Cả sáu hình là bản rút gọn: mỗi hình chỉ giữ các phần tử mà cẩm nang mục K yêu cầu. Chi tiết còn lại nằm trong ERD bổ trợ hoặc ở hình khác.

**Hình 5 (C-01).** Hàng trên là bốn Business Object của B-01. Mỗi Data Object ngay bên dưới hiện thực hóa một Business Object. Nhãn trên đường Association ghi quan hệ logic, ví dụ Batch 1 : N TraceEvent và TraceEvent 1 : 0..N CorrectionEvent. Membership, SupplyChainParticipation, IoTReading và Certificate nằm trong ERD.

**Hình 6 (C-02).** Khung Controlled Sharing Collaboration gom bốn component cùng xử lý một yêu cầu liên tổ chức. Mỗi component có một function, function hiện thực hóa service phía trên, và API đối ngoại trỏ vào service. Authorize Action và Append Hash Chain phục vụ Batch & Traceability. Evaluate Access Policy gửi kết quả ALLOW / DENY sang Audit.

**Hình 7 (C-03).** Bốn vai trò từ B-01 thực hiện các bước từ trái sang phải. Farm Data Owner cấp quyền, Processor Operator ghi sự kiện, Retail Receiver duyệt hồ sơ bàn giao và công bố QR, Public Traceability User tra cứu. Verify Integrity hỗ trợ Retail Receiver kiểm tra lịch sử lô. Platform Administrator quản trị nền tảng và không mặc nhiên có quyền công bố.

**Hình 8 (C-04).** Validate Event Request đọc Batch, SharingGrant và TraceEvent, rồi dùng Authorize Action để lấy quyết định. Chỉ khi ALLOW mới chuyển sang Append Event. Evaluate Access Policy chuyển kết quả ALLOW / DENY kèm reason_code sang Audit để ghi AuditRecord.

**Hình 9 (D-01).** Thiết bị bên ngoài đi qua Internet (HTTPS) tới Edge / API Gateway Node. Các node bên trong nối với nhau qua Internal Service Path, và Path này do Private Platform Network hiện thực hóa. Bảng sự kiện append-only có hash chain là Artifact của PostgreSQL trên Database Node.

**Hình 10 (D-02).** Số trên đường nối là thứ tự xử lý một yêu cầu, từ bước 1 (gửi token) đến bước 4 (chỉ chuyển tiếp khi ALLOW). Authorization tra SharingGrant và gửi cả ALLOW lẫn DENY sang Audit. Bốn vùng là phân vùng logic, kiểm soát thực tế nằm ở API, service và database. QR / Public Portal chỉ đọc PublicTraceProfile.

## Phạm vi và giả định

- A-01, C-02 và D-02 dùng chung tên Authorization & Policy Service. C-02 tập trung vào sáu thành phần. D-02 bổ sung Organization & Identity Service. Dữ liệu IoT và chứng chỉ được mô tả trong Phụ lục C.2.
- D-01 minh họa phương án triển khai đích với container và bảng sự kiện chỉ ghi thêm trong PostgreSQL. Prototype tại mục 9.1 chạy mô phỏng trong trình duyệt.
- [CẦN XÁC NHẬN] Các khóa ngoại suy ra từ quan hệ nghiệp vụ, kiểu dữ liệu và ràng buộc phiên bản của PublicTraceProfile được ghi ở cuối [ERD bổ trợ](erd/C-01-ERD.md).
