# Chèn hình Phase C và D vào báo cáo

Áp dụng cho tab “bản chính thức”. Mỗi hình thay một ô “[Chèn hình …]”. Đoạn văn quanh các ô này đã có sẵn trong báo cáo. Câu “Cách đọc” dưới đây là phần bổ sung, đặt ngay sau chú thích hình nếu nhóm muốn.

| Hình | Mã | Ảnh trong `models/archimate/` | Ô cần thay | Mục |
|---|---|---|---|---|
| 5 | C-01 | `C-01 Logical Data View.png` | [Chèn hình C-01] | 4.1 |
| 6 | C-02 | `C-02 Application Cooperation.png` | [Chèn hình C-02] | 5.1 |
| 7 | C-03 | `C-03 Application Usage.png` | [Chèn hình C-03] | 5.2 |
| 8 | C-04 | `C-04 Authorize, Append Event & Audit.png` | [Chèn hình C-04] | 5.3 |
| 9 | D-01 | `D-01 Technology Infrastructure & Deployment.png` | [Chèn hình D-01] | 6.1 |
| 10 | D-02 | `D-02 Security & Authorization Zones.png` | [Chèn hình D-02] | 6.2 |

Khóa và cardinality chi tiết của C-01 nằm ở [ERD bổ trợ](erd/C-01-ERD.md). Có thể đưa ERD vào phụ lục cạnh Phụ lục C.2.

## Cách đọc từng hình

Cả sáu hình là bản rút gọn: mỗi hình chỉ giữ các phần tử mà cẩm nang mục K yêu cầu. Chi tiết còn lại nằm trong ERD bổ trợ hoặc ở hình khác.

**Hình 5 (C-01).** Hàng trên là bốn Business Object của B-01. Mỗi Data Object ngay bên dưới hiện thực hóa một Business Object. Nhãn trên đường Association ghi quan hệ logic, ví dụ Batch 1 : N TraceEvent và TraceEvent 1 : 0..N CorrectionEvent. Membership, SupplyChainParticipation, IoTReading và Certificate nằm trong ERD.

**Hình 6 (C-02).** Khung Controlled Sharing Collaboration gom bốn component cùng xử lý một yêu cầu liên tổ chức. Mỗi component có một function, function hiện thực hóa service phía trên, và API đối ngoại trỏ vào service. Authorize Action và Append Hash Chain phục vụ Batch & Traceability. Evaluate Access Policy gửi kết quả ALLOW / DENY sang Audit.

**Hình 7 (C-03).** Bốn bước chính của quy trình liên tổ chức chạy từ trái sang phải. Role của B-01 thực hiện từng bước. Application Service bên dưới phục vụ bước tương ứng, và function trong component hiện thực hóa service đó.

**Hình 8 (C-04).** Validate Event Request đọc Batch, SharingGrant và TraceEvent, rồi dùng Authorize Action để lấy quyết định. Chỉ khi ALLOW mới chuyển sang Append Event. Evaluate Access Policy chuyển kết quả ALLOW / DENY kèm reason_code sang Audit để ghi AuditRecord.

**Hình 9 (D-01).** Thiết bị bên ngoài đi qua Internet (HTTPS) tới Edge / API Gateway Node. Các node bên trong nối với nhau qua Internal Service Path, và Path này do Private Platform Network hiện thực hóa. Bảng sự kiện append-only có hash chain là Artifact của PostgreSQL trên Database Node.

**Hình 10 (D-02).** Số trên đường nối là thứ tự xử lý một yêu cầu, từ bước 1 (gửi token) đến bước 4 (chỉ chuyển tiếp khi ALLOW). Authorization tra SharingGrant và gửi cả ALLOW lẫn DENY sang Audit. Bốn vùng là phân vùng logic, kiểm soát thực tế nằm ở API, service và database. QR / Public Portal chỉ đọc PublicTraceProfile.

## Giả định cần nhóm xác nhận

- C-02: bản rút gọn không vẽ Organization & Identity, Certificate và IoT Ingestion (cẩm nang D6 liệt kê đủ 9 component). Identity có ở D-02.
- C-02, D-02: tên component theo Tab 1 §5.1. A-01 đang dùng tên khác, ví dụ “Authorization & Policy Decision”.
- C-01 ERD: ký hiệu FK của `owner_org_id`, `grantor_org_id`, `grantee_org_id`, `created_by_org_id`, `issuer_org_id`.
- D-01: runtime thực tế của prototype, đang ghi là Container Runtime.
- D-01: event store đặt cùng PostgreSQL hay tách kho riêng.
