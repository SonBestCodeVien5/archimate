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

C-02 rộng khoảng 2.400 px, nên đặt trang chứa Hình 6 theo chiều ngang. Khóa và cardinality chi tiết của C-01 nằm ở [ERD bổ trợ](erd/C-01-ERD.md). Có thể đưa ERD vào phụ lục cạnh Phụ lục C.2.

## Cách đọc từng hình

**Hình 5 (C-01).** Hàng trên là Business Object của B-01. Mỗi Data Object ở hàng dưới hiện thực hóa một Business Object. Nhãn trên các đường Association ghi cardinality logic, ví dụ Batch 1 : N TraceEvent và TraceEvent 1 : 0..N CorrectionEvent.

**Hình 6 (C-02).** Mỗi Interface ở hàng trên là điểm truy cập của một Application Service. Service do Function bên trong component hiện thực hóa, và Function truy cập Data Object ở hàng dưới. Khung Controlled Sharing Collaboration gom bốn component cùng xử lý một yêu cầu liên tổ chức.

**Hình 7 (C-03).** Role của B-01 được gán vào các quy trình con theo thứ tự Farm-to-Shelf. Mỗi quy trình dùng Application Service ngay bên dưới. Đính chính sự kiện là quy trình ngoại lệ nên không nằm trong chuỗi kích hoạt.

**Hình 8 (C-04).** Yêu cầu ghi sự kiện qua API Gateway tới Validate Event Request. Bước này dùng Authorize Action để lấy quyết định. Nhánh DENY kết thúc ở “Request Denied (403)” trước mọi thao tác ghi. Evaluate Access Policy chuyển quyết định ALLOW và DENY sang Audit.

**Hình 9 (D-01).** Thiết bị bên ngoài đi qua Internet (HTTPS) tới Edge / API Gateway Node. Các node bên trong nối với nhau qua Internal Service Path, và Path này do Private Platform Network hiện thực hóa. Bảng sự kiện append-only có hash chain là Artifact của PostgreSQL trên Database Node.

**Hình 10 (D-02).** Số trên đường nối là thứ tự xử lý một yêu cầu, từ bước 1 (gửi token) đến bước 4 (chỉ chuyển tiếp khi ALLOW). Bốn vùng là phân vùng logic, kiểm soát thực tế nằm ở API, service và database. QR / Public Portal chỉ đọc PublicTraceProfile.

## Giả định cần nhóm xác nhận

- C-02, C-03: dịch vụ Manage Certificate và Record Audit được bổ sung vì Tab 1 §5.2 chưa liệt kê.
- C-02, D-02: tên component theo Tab 1 §5.1. A-01 đang dùng tên khác, ví dụ “Authorization & Policy Decision”.
- C-01 ERD: ký hiệu FK của `owner_org_id`, `grantor_org_id`, `grantee_org_id`, `created_by_org_id`, `issuer_org_id`.
- D-01: runtime thực tế của prototype, đang ghi là Container Runtime.
- D-01: event store đặt cùng PostgreSQL hay tách kho riêng.
