# Đối chiếu sau rà soát A–E · 14/12/2026

[Review gốc](review-tong-the.md) đánh giá phiên bản `84c1cea` và nêu **17 mục**. Bảng thứ hai ghi **8 phát hiện bổ sung** khi đối chiếu mô hình với báo cáo, ERD và prototype. Các thay đổi trong kho gồm nguồn chỉnh sửa, hình xuất, slide HTML và bằng chứng kiểm thử. Nhóm đã đồng bộ báo cáo Google Docs và slide Canva với phiên bản `a9ca2ea`.

Nhiều tệp thay đổi cùng lúc vì một phần tử có thể xuất hiện ở nhiều view. Ví dụ, dịch vụ công bố xuất hiện ở cả C-02 và C-03. Mỗi thay đổi phải khớp giữa JSON theo pha, [JSON tổng](archimate/variant-c.json), XML trao đổi, tệp Archi lẻ, [tệp Archi tổng](archimate/variant-c-updated.archimate) và ảnh xuất.

## 17 mục của review gốc

| Mã | Vị trí | Kết quả trong kho |
|---|---|---|
| R-01 | A-01 | Thêm Retail Organization, thống nhất Processor Organization với B-01. Hình mở rộng phạm vi bốn bên của §2.1 để thể hiện trách nhiệm công bố. |
| R-02 | C-02, C-03, D-02 | Retail Receiver dùng Authorize Action, Verify Integrity và Publish Public Trace. Kênh đối tác ghi PublicTraceProfile. QR chỉ đọc bản đã công bố. |
| R-03 | [B-03](bpmn/B03.png) | Hai nhánh ghi AuditRecord rồi trả kết quả qua API Gateway. Processor B nhận 403 kèm mã lý do hoặc kết quả của hành động hợp lệ. UPDATE_HARVEST với GR-001 luôn bị từ chối. |
| R-04 | A-01, E-01 | Bổ sung FR-07 cho audit và FR-11 cho toàn vẹn trên hình. FR-09 và NFR-04 có trong mô hình tổng. Bảng 11 của báo cáo đã có truy vết rộng hơn hình cũ. |
| R-05 | C-02, C-03 | Hash-chain & Verify cung cấp cả Append Hash Chain và Verify Integrity. C-03 dùng dịch vụ xác minh khi công bố. |
| R-06 | C-02…C-04 | Dịch vụ Append Event giữ nguyên tên. Manage Event Timeline gồm hai hàm Validate Event Request và Append Trace Event. |
| R-07 | D-01 | Bảng triển khai bên dưới nối từng nhóm thành phần với gói triển khai và node. |
| R-08 | [B-02](bpmn/B02.png) | Retail E gửi yêu cầu bổ sung cho Processor B, chờ phản hồi rồi kiểm tra lại. Hồ sơ đủ dữ liệu vẫn phải qua kiểm quyền công bố. |
| R-09 | D-01, D-02 | Phân biệt phần mềm reverse proxy trên hạ tầng với thành phần điều phối yêu cầu của ứng dụng. |
| R-10 | B-01 | Platform Administrator phụ trách Administer Accounts & Platform. Mô tả từng vai trò nêu nhiệm vụ và giới hạn quyền. |
| R-11 | B-01, C-03 | Xuất lại từ Archi ở kích thước gấp đôi, kiểm tra tiêu đề và nhãn. |
| R-12 | C-02, C-03 | [Hướng dẫn đọc hình](chen-hinh-phase-CD.md) nêu sáu thành phần C-02 và bốn vai trò C-03. IoT và Certificate có trong mô hình triển khai. Vai trò quản trị nằm ở B-01. |
| R-13 | C-01 | Bổ sung bội số và phân biệt chủ lô với tổ chức tham gia qua SupplyChainParticipation trong [ERD](erd/C-01-ERD.md). |
| R-14 | E-01 | Mỗi Gap liên kết với hai Plateau liền kề trong mô hình. Hình rút gọn giữ liên kết với gói công việc và thống nhất dấu phân cách. |
| R-15 | B-01…B-03, C-02, D-02 | Chỉnh đường nối, vị trí nhãn và khoảng cách giữa các bước. Kiểm tra lại hai ảnh BPMN sau khi xuất cục bộ. |
| R-16 | E-01 | Đổi tên [ảnh lộ trình](archimate/E-01%20Implementation%20%26%20Migration.png) và cập nhật liên kết trình chiếu. |
| R-17 | A-01, C-02 | Bổ sung mô tả động lực. Liên kết các ràng buộc với FR-09, FR-11 và WP-04 trong mô hình. Giao tương tác liên tổ chức cho Controlled Sharing. |

## 8 phát hiện bổ sung

| Mã | Vấn đề | Cách xử lý và bằng chứng |
|---|---|---|
| R-18 | Mục tiêu và khoảng trống cùng dùng G-* | Giữ G-01…G-04 cho mục tiêu. Dùng GAP-01…GAP-07 cho khoảng trống. WP-02 thuộc P1, WP-06 thuộc P4. |
| R-19 | Thứ tự ghi audit chưa thống nhất | B-03, C-04, D-02 và prototype ghi quyết định trước hành động. Nhật ký kết quả dùng chung `correlation_id`. T-03 so khớp hai bản ghi. T-14 kiểm tra mục đích và hạn đọc audit toàn hệ thống. |
| R-20 | GR-004 hết hạn nhưng Retail E vẫn công bố | Tách quyền công bố theo lô. T-06, T-09 và T-15 kiểm tra đọc nguồn, công bố, thu hồi và cấp lại. |
| R-21 | Từ chối sửa thu hoạch theo vai trò cố định | T-04 kiểm tra hành động ngoài phạm vi GR-001. T-08 bỏ qua tổ chức tự khai. T-08b thử grant có quyền sửa và vẫn từ chối ghi đè bản đã xác nhận. |
| R-22 | Đính chính chưa nối rõ với chuỗi băm | Mỗi CorrectionEvent tham chiếu bản gốc và một TraceEvent mới trong cùng chuỗi. T-12 giữ nguyên bản gốc. T-10 phát hiện sửa dữ liệu. Prototype chặn công bố khi chuỗi hỏng. |
| R-23 | Chưa chỉ rõ nguồn của `tenant_id` | ERD lấy tổ chức từ Membership còn hiệu lực của phiên. T-08 mô phỏng bằng vai trò đã chọn. |
| R-24 | 15 quan hệ lặp trong 177 quan hệ ban đầu | Dùng chung ID giữa các view. Kiểm thử đối chiếu các pha với mô hình tổng và phát hiện quan hệ trùng nội dung. |
| R-25 | IoTReading thiếu khóa nhận diện bản tin | ERD thêm `message_id`. T-13 kiểm tra gửi lặp cùng cặp `(device_id, message_id)` chỉ sinh một bản đo. |

## Đối chiếu C-02, D-02 với D-01

| Thành phần và trách nhiệm | Phần mềm hoặc gói triển khai | Nơi chạy |
|---|---|---|
| API Gateway điều phối xác thực và chuyển tiếp | API Gateway / Reverse Proxy cung cấp API Routing Service | Edge / API Gateway Node |
| Organization & Identity, Sharing Registry, Authorization & Policy | `traceability-services image` trên Container Runtime | Application Runtime Node |
| Batch & Traceability, Integrity / Ledger, IoT Ingestion, Certificate | Cùng gói dịch vụ trên | Application Runtime Node |
| Audit & Monitoring, QR / Public Portal | Cùng gói dịch vụ trên | Application Runtime Node |
| Membership, grant, lô, hồ sơ công bố, bảng sự kiện và chuỗi băm | Lược đồ quan hệ và bảng chỉ ghi thêm trên PostgreSQL | Database Node |
| Nhật ký và bảng theo dõi | `audit store + dashboard` | Audit & Monitoring Node |
| Bộ phát dữ liệu IoT mô phỏng | `mock-sensor-producer script` | IoT Simulator / Gateway |

D-01 mô tả phương án triển khai đích. Các vùng D-02 thể hiện ranh giới logic. Prototype chạy ngoại tuyến trong bộ nhớ trình duyệt, mô phỏng phiên, Membership, hiệu lực grant và phê duyệt. Việc tính SHA-256 dùng Web Crypto. Chưa có máy chủ xác thực hoặc điểm neo độc lập cho chuỗi băm.

## Nội dung đã đồng bộ trong báo cáo và slide

- **§2.1 và §3, Hình 1–4** — A-01 có năm bên liên quan và sáu yêu cầu trên hình. B-02 có vòng bổ sung hồ sơ. B-03 minh họa cả hai kết quả sau khi ghi audit.
- **§4–6 và Phụ lục C, Hình 5–10** — Dùng [hướng dẫn C/D](chen-hinh-phase-CD.md), [ERD](erd/C-01-ERD.md) và bảng triển khai trên. Phân biệt `POST /v1/batches/{batchId}/public-profile` với `GET /v1/public/qr/{token}`.
- **Giả định thiết kế ở §6.2** — Báo cáo yêu cầu quyền công bố độc lập. Trong kịch bản này, Farm A cấp `GR-PUB-001` cho Retail E trên LOT-2026-001, phạm vi `PUBLIC_PROFILE`, hành động `PUBLISH_PROFILE`, mục đích `PUBLISH_TRACE`. Mã grant và cách cấp này là lựa chọn của bản mô phỏng. GR-004 vẫn hết hạn.
- **§8, Hình 11 và Bảng 10–11** — Phân biệt mã mục tiêu với mã khoảng trống. Giữ sáu gói công việc trong bảng chi tiết. Hình rút gọn nêu WP-02 và WP-06 ngay ở P1 và P4.
- **§9.3 và Phụ lục D, Bảng 18** — Ngày 14/12/2026, 13/13 ca T-01…T-13 đạt trên Chromium ở mức mô phỏng. T-14 và T-15 là kiểm thử bổ sung. Dùng [Hình 12](archimate/P-01.png), [Hình 13](archimate/P-02.png) và [nhật ký](../prototype/results.txt) của lượt chạy mới.
- **Trình chiếu** — [Slide Canva](https://www.canva.com/design/DAHdn2EU_Ak/view) và [slide HTML](../docs/slides.html) dùng các sơ đồ B-02, B-03, C-04, D-02 và E-01 đã cập nhật. Trên Canva, trang 3 nêu quyền công bố `GR-PUB-001`, trang 5 dùng mã đính chính `CORR-001`. Trang 10 ghi 13/13 ca đạt trên trình duyệt và nêu giới hạn mô phỏng. Nhóm đã cập nhật ghi chú thuyết trình ở trang 3–11. Xem thêm [kịch bản bảo vệ](../docs/trinh-bay.md).
