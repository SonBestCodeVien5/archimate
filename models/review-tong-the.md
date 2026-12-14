# Review tổng thể sơ đồ A-01 → E-01

> Đây là nhận xét tại commit `84c1cea`. Xem [kết quả xử lý R-01 đến R-25](doi-chieu-review.md) để biết nội dung hiện hành.

- **Ngày review:** 14/12/2026
- **Phiên bản được review:** nhánh `main`, commit `84c1cea`
- **Phạm vi:**
  - 9 view ArchiMate: A-01, B-01, C-01…C-04, D-01, D-02, E-01
  - 2 sơ đồ BPMN: B-02, B-03
  - tệp gộp `models/archimate/variant-c-updated.archimate`
- **Nguồn đối chiếu:** mô tả (documentation) của từng phần tử trong mô hình, [ERD bổ trợ C-01](erd/C-01-ERD.md), [hướng dẫn chèn hình C/D](chen-hinh-phase-CD.md), [kịch bản bảo vệ](../docs/trinh-bay.md) và [nhật ký kiểm thử prototype](../prototype/results.txt).
- **Chưa đối chiếu:** báo cáo và cẩm nang trên Google Docs, vì không có quyền đọc trong lần review này. Các số mục (§, Bảng, Hình) ghi dưới đây lấy từ mô tả trong mô hình.

**Mục đích:** dùng khi viết và rà báo cáo. Mỗi sơ đồ gồm:

- mục đích;
- thành phần;
- cách đọc;
- điểm mạnh để đưa vào báo cáo;
- vấn đề cần sửa;
- gợi ý viết.

Mục 4 tổng hợp các vấn đề theo mức độ.

---

## 0. Tóm tắt

**Phần đạt:**

- Bộ sơ đồ đúng ký pháp. Không có quan hệ nào sai luật ArchiMate.
- Tên phần tử dùng chung nhất quán giữa các view, và tệp gộp khớp tệp lẻ.
- Mạch nội dung chính xuyên suốt từ A đến E:
  - chia sẻ có kiểm soát theo lô (SharingGrant);
  - kiểm quyền mặc định từ chối;
  - lịch sử chỉ ghi thêm, sửa sai bằng CorrectionEvent;
  - audit cả ALLOW lẫn DENY;
  - QR chỉ đọc PublicTraceProfile.

**Năm vấn đề nội dung nên sửa trước khi nộp** (người chấm dễ hỏi nhất):

1. **A-01 chưa có Retail**, trong khi B-01, B-02 và C-03 đã giao Retail quyền công bố QR (R-01).
2. **Bước "Verify & Publish Public Trace" ở C-03 chưa có dịch vụ ứng dụng nào hỗ trợ việc công bố.** Hình chỉ có dịch vụ kiểm chứng; không có dịch vụ ghi PublicTraceProfile, cũng không có bước kiểm quyền công bố mà kiểm thử T-09c/T-09d đang chứng minh (R-02).
3. **B-03 có hai lỗi** (R-03):
   - task "Return 403 Denied" nằm trong lane Audit, đúng ra phải ở lane API Gateway;
   - ở nhánh ALLOW, Processor B không nhận được phản hồi nào.
4. **Truy vết yêu cầu bị đứt** (R-04):
   - A-01 chỉ có FR-04, FR-06, FR-08, FR-10;
   - E-01 nhắc tới FR-07, FR-09, FR-11 và NFR-04, nhưng các yêu cầu này không có trong mô hình;
   - Audit & Monitoring Service và Integrity / Ledger Service không có động lực hay yêu cầu nào dẫn tới.
5. **Integrity / Ledger Service mỗi view hiện một dịch vụ khác nhau** (R-05).

---

## 1. Cách kiểm tra

| # | Kiểm tra | Cách làm | Kết quả |
|---|---|---|---|
| 1 | Quan hệ đúng luật ArchiMate | Đối chiếu từng quan hệ (loại nguồn, loại đích, loại quan hệ) với `relationships.xml` của Archi 5.12.1 | Đạt. Không có quan hệ sai trong 11 tệp `.archimate` |
| 2 | Cấu trúc tệp | Kết nối trên view trỏ tới quan hệ có thật, đầu nối có trên view, không trùng ID | Đạt 11/11 |
| 3 | Tệp gộp khớp tệp lẻ | So tập phần tử từng view trong `variant-c-updated.archimate` với tệp lẻ | Khớp 9/9 |
| 4 | BPMN | Liệt kê message flow, lane, send task; đối chiếu tên với ảnh | Ảnh khớp nguồn. Có lỗi ngữ nghĩa, xem R-03, R-08 |
| 5 | Nội dung | Đọc documentation từng phần tử, đối chiếu chéo giữa các view, ERD, kịch bản và kiểm thử | Xem mục 3, 4 |
| 6 | Xem ảnh | Mở từng PNG, soi đè chữ, đè dây, nhãn cắt, độ phân giải | Xem R-11, R-15 |
| 7 | Kiểm thử MCP | `python3 -B -m unittest discover -s tools` | Đạt 4/4 |

Hôm nay chưa chạy lại bước mở từng tệp bằng Archi CLI. Lần chạy gần nhất (13/12) mở và lưu được cả 9 tệp lẻ, không lỗi.

### Số liệu từng tệp

| Tệp | Phần tử | Quan hệ | Dây trên view | Ghi chú |
|---|---:|---:|---:|---|
| A01.archimate | 25 | 19 | 19 | |
| B01.archimate | 20 | 19 | 19 | |
| C01.archimate | 11 | 11 | 11 | |
| C02.archimate | 26 | 35 | 16 | 19 quan hệ thể hiện bằng lồng phần tử |
| C03.archimate | 24 | 33 | 17 | như trên |
| C04.archimate | 16 | 23 | 13 | như trên |
| D01.archimate | 21 | 20 | 11 | như trên |
| D02.archimate | 15 | 20 | 9 | như trên |
| E01.archimate | 18 | 17 | 17 | |
| variant-c-updated.archimate | 124 | 177 | 132 | 9 view |

Ở các view C và D, số quan hệ lớn hơn số dây vì composition và assignment được thể hiện bằng cách lồng phần tử vào nhau (component chứa function, node chứa system software). Đây là cách vẽ đúng, nên nói rõ trong báo cáo nếu người đọc thắc mắc.

---

## 2. Ma trận truy vết xuyên suốt

Bảng dưới lần theo 4 yêu cầu chức năng có trong A-01 qua các sơ đồ. Có thể đưa nguyên bảng vào báo cáo (phần truy vết hoặc phụ lục) để chứng minh tính nhất quán.

| | FR-04 Sharing | FR-06 Authorization | FR-08 Correction | FR-10 QR Privacy |
|---|---|---|---|---|
| **A-01** Stakeholder | Farm Organization, Processor | Farm Organization, Processor | Platform Operator | Consumer |
| **A-01** Driver → Goal | Controlled Data Exchange → Controlled Data Sharing | Controlled Data Exchange → Controlled Data Sharing | Data Accountability → Traceable Event History | Trusted Traceability → Privacy-preserving Public Trace |
| **A-01** Principle | Data Ownership | Least Privilege | Append-only History | Privacy by Design |
| **A-01** Component | Sharing Registry | Authorization & Policy Service | Batch & Traceability Service | QR / Public Portal |
| **B-01** Role | Farm Data Owner | Processor Operator | Processor Operator | Retail Receiver, Public Traceability User |
| **B-02 / B-03** | B-02: Farm A gửi yêu cầu, Platform kích hoạt grant | B-03: kiểm token, kiểm policy theo SharingGrant | B-03: UPDATE_HARVEST bị DENY, bản gốc giữ nguyên | B-02: Retail E công bố QR |
| **C-01** Data | SharingGrant → Data Sharing Agreement | SharingGrant, Membership (ERD) | TraceEvent → Supply Chain Event; CorrectionEvent | PublicTraceProfile → Public Traceability Record |
| **C-02** API → Service | Sharing API → Grant Sharing | Authorize Action (nội bộ) | Batch/Event API → Append Event; Append Hash Chain | Public Trace API → Public Trace |
| **C-03** Process | Grant / Revoke Data Sharing | Read Shared Data & Record Stage Event | Read Shared Data & Record Stage Event | Verify & Publish; Scan QR & View |
| **C-04** | SharingGrant được đọc khi kiểm quyền | Evaluate Access Policy → ALLOW / DENY + reason_code | Validate → (ALLOW) → Append Event → TraceEvent | — |
| **D-01** | relational schema (grant) | Edge: Token Check | append-only event table + hash chain | Consumer Smartphone → Internet |
| **D-02** | "tra cứu grant" | bước 2–3: token + org context, ALLOW / DENY | "append-only" | "chỉ trường D3 đã duyệt" |
| **E-01** Gap → WP → Plateau | G-02 → WP-03 → P2 | G-01 → WP-01 → P1; WP-03 → P2 | G-03 → WP-04 → P3 | G-05 → WP-05 → P4 |

Hai mạch chưa khép kín (xem R-04):

- **Audit:** Audit & Monitoring Service và AuditRecord có ở C-01, C-02, C-04, D-01, D-02, B-03, nhưng ở A-01 không có component, yêu cầu hay nguyên tắc nào dẫn tới.
- **Integrity:** Integrity / Ledger Service có ở C-02, C-03, C-04 nhưng không có ở A-01. E-01 nhắc FR-07, FR-09, FR-11 (có thể là toàn vẹn, IoT, audit) nhưng các yêu cầu này không phải phần tử trong mô hình.

---

## 3. Chi tiết từng sơ đồ

### A-01 — Động lực và ý tưởng giải pháp (Hình 1)

**Mục đích.** Cho thấy vì sao cần nền tảng: ai quan tâm, động lực gì, mục tiêu nào, nguyên tắc thiết kế nào, dẫn tới yêu cầu nào và thành phần ứng dụng nào hiện thực hóa yêu cầu đó.

**Thành phần**

| Loại | Phần tử |
|---|---|
| Stakeholder (4) | Farm Organization, Processor, Platform Operator, Consumer |
| Driver (3) | Controlled Data Exchange, Data Accountability, Trusted Traceability |
| Goal (3) | Controlled Data Sharing, Traceable Event History, Privacy-preserving Public Trace |
| Principle (4) | Data Ownership, Least Privilege, Append-only History, Privacy by Design |
| Requirement (4) | FR-04 Sharing, FR-06 Authorization, FR-08 Correction, FR-10 QR Privacy |
| Application Component (4) | Sharing Registry, Authorization & Policy Service, Batch & Traceability Service, QR / Public Portal |
| Constraint (3) | Mock IoT, No Public Blockchain, Limited Project Scope and Team Size |

**Cách đọc:**

- Mỗi cột đọc từ trên xuống:
  - Stakeholder —(association)— Driver;
  - Driver —(influence)→ Goal;
  - Principle —(realization)→ Goal;
  - Principle —(influence)→ Requirement;
  - Component —(realization)→ Requirement.
- Hai nguyên tắc Data Ownership và Least Privilege cùng hiện thực hóa mục tiêu Controlled Data Sharing.

**Điểm mạnh để viết:**

- Mỗi cột là một mạch lập luận trọn vẹn, ví dụ:
  - "Least Privilege → FR-06 → Authorization & Policy Service";
  - "Append-only History → FR-08 → Batch & Traceability Service".
- Tên component trùng C-02, nên người đọc lần tiếp sang tầng ứng dụng được ngay.

**Vấn đề:**

- **R-01:** thiếu Retail; tên "Processor" chưa khớp B-01.
- **R-04:** chỉ có 4 FR. Audit và Integrity không có mạch động lực.
- **R-17:**
  - 3 Constraint không nối với phần tử nào;
  - Stakeholder, Driver, Goal, Principle, Requirement đều chưa có documentation (chỉ component có).

**Gợi ý viết:** "A-01 trình bày bốn mạch động lực. Mỗi mạch đi từ một bên liên quan qua động lực, mục tiêu và nguyên tắc thiết kế tới một yêu cầu chức năng và component hiện thực hóa yêu cầu đó. Ba ràng buộc của dự án (IoT mô phỏng, không dùng blockchain công khai, giới hạn phạm vi và nhân lực) giới hạn phương án công nghệ ở D-01 và lộ trình ở E-01."

---

### B-01 — Tác nhân, vai trò và cộng tác nghiệp vụ (Hình 2)

**Mục đích.** Xác định ai tham gia, đảm nhiệm vai trò gì, cộng tác ra sao và dùng dịch vụ nghiệp vụ nào.

**Thành phần**

| Loại | Phần tử |
|---|---|
| Business Actor (5) | Consumer, Farm Organization, Processor Organization, Retail Organization, Platform Operator |
| Business Role (5) | Public Traceability User, Farm Data Owner, Processor Operator, Retail Receiver, Platform Administrator |
| Business Collaboration | Cross-Organization Traceability Collaboration, gom Farm Data Owner, Processor Operator và Retail Receiver |
| Business Process | Cross-Organization Traceability Management |
| Business Service (2) | Controlled Traceability Information Service, Public Traceability Information Service |
| Business Interface (2) | Traceability Access Portal, Public QR Access Interface |
| Business Object (4) | Data Sharing Agreement, Batch Record, Supply Chain Event, Public Traceability Record |

**Cách đọc:**

- Actor —(assignment)→ Role.
- Collaboration —(aggregation)→ 3 role.
- Collaboration —(assignment)→ Process.
- Process —(realization)→ 2 service.
- Process —(access)→ 4 Business Object.
- Controlled service —(serving)→ Collaboration.
- Public service —(serving)→ Public Traceability User.
- Mỗi interface —(assignment)→ một service.

**Điểm mạnh để viết:**

- Tách bạch Retail Organization (nhà bán lẻ, công bố QR) với Platform Operator (vận hành nền tảng). Kịch bản hỏi đáp dùng đúng điểm này.
- Tách dịch vụ có kiểm soát (cho các bên trong chuỗi) khỏi dịch vụ công khai (cho người tiêu dùng).
- 4 Business Object là đầu vào trực tiếp của C-01.

**Vấn đề:**

- **R-10:**
  - Platform Administrator chỉ nối với Platform Operator. Role này không tham gia process hay collaboration nào, nên trên hình không rõ quản trị viên làm gì.
  - Documentation của các role ghi "Business Role dùng lại từ B-01" ngay trong chính B-01. Đây là câu thừa do công cụ sinh ra.
- **R-11:** ảnh độ phân giải thấp, tiêu đề bị cắt.
- **R-15:** dây serving từ Controlled service vòng sang trái cắt dây realization của Public service.

**Gợi ý viết:** "Năm tổ chức đảm nhiệm năm vai trò. Ba vai trò trong chuỗi (chủ dữ liệu nông trại, đơn vị chế biến, nhà bán lẻ) cộng tác trong quy trình quản lý truy xuất liên tổ chức và dùng dịch vụ truy xuất có kiểm soát qua cổng truy cập. Người tiêu dùng chỉ dùng dịch vụ truy xuất công khai qua QR. Đơn vị vận hành quản trị nền tảng nhưng không mặc nhiên có quyền công bố. Logistics và kiểm định được phân công ở RACI (Phụ lục C.1)."

---

### B-02 — Quy trình xin và cấp quyền chia sẻ (BPMN)

**Mục đích.** Luồng nghiệp vụ từ lúc Farm A tạo lô và xin chia sẻ đến lúc Retail E công bố QR.

**Thành phần:**

- **4 pool:** Farm A, Platform, Processor B, Retail E.
- **5 message flow:**

| Từ | Đến | Nhãn |
|---|---|---|
| Submit Sharing Request (Farm A) | Sharing Request Received (Platform) | Sharing Request |
| Notify Grantor and Grantee | Grant Result Received (Farm A) | Grant activated |
| Notify Grantor and Grantee | Grant Activated (Processor B) | Grant activated |
| Reject Request | Grant Result Received (Farm A) | Rejection |
| Hand Over Batch (Processor B) | Batch Received (Retail E) | Batch handover |

- **Hai gateway:**
  - "Request valid?" ở Platform;
  - "Data sufficient?" ở Retail E.

**Điểm mạnh để viết:**

- Mỗi nhánh của gateway đều có sự kiện kết thúc riêng.
- Processor B chỉ bắt đầu khi nhận được thông báo grant đã kích hoạt, tức là không có grant thì không có bước chế biến.
- Retail E duyệt trước rồi mới công bố, khớp C-03.

**Vấn đề:**

- **R-08:** "Request Additional Data" là send task (có biểu tượng phong bì) nhưng không có message flow đi ra. Người chấm sẽ hỏi gửi cho ai. Sửa bằng một trong hai cách:
  - thêm message flow tới Processor B;
  - đổi thành task thường.
- **R-15:**
  - message flow "Rejection" cắt sequence flow giữa Activate và Notify;
  - pool Processor B và Retail E có khoảng trống lớn.

**Gợi ý viết:** "B-02 mô tả bốn bên trao đổi qua năm thông điệp. Platform chỉ kích hoạt SharingGrant khi bên cấp có thẩm quyền với lô và phạm vi hợp lệ. Thông báo kích hoạt là điều kiện bắt đầu của Processor B. Retail E chỉ công bố QR khi hồ sơ bàn giao đủ, ngược lại thì yêu cầu bổ sung."

---

### B-03 — Kiểm soát truy cập và audit (BPMN)

**Mục đích.** Cho thấy một thao tác vượt quyền bị chặn và vẫn được ghi vết: Processor B yêu cầu UPDATE_HARVEST trên sự kiện thu hoạch của Farm A.

**Thành phần:**

- Pool Processor B và pool Platform. Platform có 3 lane:

| Lane | Phần tử |
|---|---|
| API Gateway | Request Received, Validate Token and Org Context, Forward to Traceability Service, Request forwarded |
| Authorization Service | Evaluate Policy against SharingGrant, gateway "Action in grant?" |
| Audit & Monitoring Service | Record ALLOW AuditRecord, Record DENY AuditRecord, **Return 403 Denied**, **Request denied** |

- 2 message flow:
  - "UPDATE_HARVEST request" từ Processor B sang Platform;
  - "403 + reason_code" từ Platform về Processor B.
- Annotation giải thích grant của Processor B chỉ có READ_ORIGIN và CREATE_PROCESSING_EVENT.

**Điểm mạnh để viết:**

- Cả hai nhánh đều ghi AuditRecord trước khi đi tiếp, khớp C-04 và D-02.
- Kịch bản cụ thể và khớp kiểm thử T-04 của prototype.

**Vấn đề (R-03):**

- **"Return 403 Denied" và "Request denied" nằm trong lane Audit & Monitoring.**
  - Theo D-02, API Gateway mới là bên trả lời client; Audit chỉ ghi nhận.
  - Ngay trong B-03, nhánh ALLOW cũng do Gateway chuyển tiếp ("Forward to Traceability Service").
  - Nên chuyển hai phần tử này sang lane API Gateway.
- **Nhánh ALLOW không có phản hồi cho Processor B.** Processor B chờ ở "Access Decision Received", nhưng message duy nhất tới đó là 403. Có hai cách sửa:
  - thêm message "200 / kết quả" từ "Forward to Traceability Service" hoặc một task phản hồi;
  - đổi tên sự kiện chờ và ghi chú rằng hình chỉ minh họa nhánh DENY.
- **"Validate Token and Org Context" không có nhánh token sai (401).** Chấp nhận được vì đây là bản rút gọn. Nên ghi một câu trong báo cáo, vì D-01 có nêu "trả 401 khi token không hợp lệ".
- **R-15:** nhãn "UPDATE_HARVEST request" bị ngắt giữa chữ thành "UPDATE_HARV / EST".

**Gợi ý viết:** "Grant GR-001 của Processor B chỉ gồm READ_ORIGIN và CREATE_PROCESSING_EVENT. Khi Processor B yêu cầu UPDATE_HARVEST, Authorization Service đối chiếu hành động với grant và trả DENY. Audit ghi AuditRecord kèm reason_code, Gateway trả 403. Sự kiện thu hoạch gốc giữ nguyên; muốn sửa sai thì chủ dữ liệu phải tạo CorrectionEvent (C-01)."

---

### C-01 — Mô hình dữ liệu logic (Hình 5)

**Mục đích.** Các thực thể dữ liệu cốt lõi và cách chúng hiện thực hóa Business Object của B-01.

**Thành phần:**

- **4 Business Object**, mỗi cái được một Data Object hiện thực hóa:
  - Data Sharing Agreement ← SharingGrant
  - Batch Record ← Batch
  - Supply Chain Event ← TraceEvent
  - Public Traceability Record ← PublicTraceProfile
- **3 Data Object bổ sung:** Organization, AuditRecord, CorrectionEvent.
- **7 association có nhãn:**
  - Organization —"grantor / grantee"— SharingGrant
  - SharingGrant —"resource scope"— Batch
  - Organization —"owner / tham gia (Participation)"— Batch
  - Batch —"1 : N"— TraceEvent
  - TraceEvent —"1 : 0..N"— CorrectionEvent
  - Batch —"1 : N (phiên bản)"— PublicTraceProfile
  - Organization —"1 : N"— AuditRecord

**Điểm mạnh để viết:**

- Documentation của từng Data Object ghi đủ khóa và thuộc tính, khớp ERD.
- Ba quyết định thiết kế hiện rõ trên hình:
  - grant cấp theo lô (resource scope), không cấp cho cả tenant;
  - sửa sai bằng CorrectionEvent tham chiếu sự kiện gốc;
  - PublicTraceProfile có nhiều phiên bản và là nguồn duy nhất của QR.

**Vấn đề:**

- **R-13:**
  - Hai association "grantor / grantee" và "resource scope" không ghi bội số, trong khi ERD có (Organization 1 : N SharingGrant ở mỗi vai, Batch 1 : N SharingGrant).
  - Nhãn "owner / tham gia (Participation)" gộp hai quan hệ khác nhau: sở hữu 1 : N và tham gia N : N qua SupplyChainParticipation. Nên tách thành 2 dây, hoặc giải thích trong báo cáo.
- **ERD đang có 3 giả định [CẦN XÁC NHẬN]:** kiểu dữ liệu, ký hiệu FK, unique (batch_id, version). Nên chốt trước khi nộp.

**Gợi ý viết:** "C-01 giữ bảy Data Object cốt lõi. SharingGrant gắn với một lô cụ thể và lưu người cấp, người nhận, hành động được phép và thời hạn. Thu hồi bằng trạng thái REVOKED, không xóa. TraceEvent chỉ ghi thêm sau khi xác nhận; sai sót được xử lý bằng CorrectionEvent tham chiếu sự kiện gốc. Khóa và bội số chi tiết ở ERD bổ trợ."

---

### C-02 — Hợp tác giữa các thành phần ứng dụng (Hình 6)

**Mục đích.** Các component ứng dụng, dịch vụ chúng cung cấp, API đối ngoại và cách chúng phối hợp xử lý một yêu cầu liên tổ chức.

**Thành phần:**

- **Application Collaboration:** "Controlled Sharing Collaboration", gồm Sharing Registry, Audit & Monitoring, Authorization & Policy và Batch & Traceability, cùng interaction "Authorize & Record Cross-Org Event".
- **Hai component hỗ trợ:** Integrity / Ledger Service, QR / Public Portal.
- **Mỗi component có một function:**

| Component | Function |
|---|---|
| Sharing Registry | Manage Sharing Grants |
| Audit & Monitoring Service | Record Audit & Alerts |
| Authorization & Policy Service | Evaluate Access Policy |
| Batch & Traceability Service | Manage Event Timeline |
| Integrity / Ledger Service | Hash-chain & Verify |
| QR / Public Portal | Serve Public Trace |

- **5 service:** Grant Sharing, Authorize Action, Append Event, Append Hash Chain, Public Trace.
- **3 API:** Sharing API, Batch/Event API, Public Trace API.
- **4 Data Object:** SharingGrant, AuditRecord, TraceEvent, PublicTraceProfile.

**Cách đọc:**

- API —(assignment)→ service ←(realization)— function trong component —(access)→ data.
- Authorize Action và Append Hash Chain —(serving)→ Batch & Traceability Service.
- Evaluate Access Policy —(flow "ALLOW / DENY")→ Record Audit & Alerts.

**Điểm mạnh để viết:**

- Đủ bốn lớp interface → service → component/function → data.
- Collaboration thể hiện đúng ý "một yêu cầu liên tổ chức cần bốn component cùng xử lý".
- Có flow ALLOW / DENY sang Audit.

**Vấn đề:**

- **R-05:** Integrity chỉ hiện "Append Hash Chain"; thiếu "Verify Integrity" (dịch vụ C-03 dùng).
- **R-06:** "Append Event" ở đây là Application Service, nhưng ở C-04 lại là Application Function trùng tên.
- **R-12:**
  - Documentation của view nói Organization & Identity, Certificate, IoT Ingestion và API Gateway "được giữ trong mô hình, xem D-02/C-04". Thực tế Certificate và IoT Ingestion không có trong view nào; chỉ được nhắc trong documentation artifact ở D-01. C-04 cũng không có các phần tử này.
  - Nên sửa câu thành: "Identity và API Gateway ở D-02; Certificate và IoT Ingestion mô tả ở Phụ lục C.2."
- **Audit & Monitoring Service không cung cấp dịch vụ nào trên hình**, chỉ nhận flow. Chấp nhận được, nhưng nếu bị hỏi "Audit phục vụ ai" thì trên hình không có câu trả lời.
- **R-17:** interaction "Authorize & Record Cross-Org Event" không có dây; nó chỉ được hiểu qua việc nằm trong Collaboration.
- **R-15:** dây realization xuyên qua tên component.

**Gợi ý viết:** "Bốn component trong Controlled Sharing Collaboration cùng xử lý một yêu cầu liên tổ chức. Sharing Registry quản lý grant, Authorization & Policy đánh giá quyền, Batch & Traceability ghi sự kiện, còn Audit & Monitoring ghi kết quả cả khi cho phép lẫn khi từ chối. Integrity / Ledger nối chuỗi băm cho từng sự kiện. QR / Public Portal chỉ đọc PublicTraceProfile. Bên ngoài truy cập qua ba API: chia sẻ, lô/sự kiện và tra cứu công khai."

---

### C-03 — Ứng dụng hỗ trợ quy trình nghiệp vụ (Hình 7)

**Mục đích.** Mỗi bước nghiệp vụ được dịch vụ ứng dụng nào hỗ trợ.

**Thành phần:**

- **4 role:** Farm Data Owner, Processor Operator, Retail Receiver, Public Traceability User.
- **Process "Cross-Organization Traceability Management"** gồm 4 bước, nối bằng triggering:
  1. Grant / Revoke Data Sharing
  2. Read Shared Data & Record Stage Event
  3. Verify & Publish Public Trace
  4. Scan QR & View Public Trace
- **5 Application Service** serving các bước:

| Bước | Service hỗ trợ |
|---|---|
| Grant / Revoke Data Sharing | Grant Sharing |
| Read Shared Data & Record Stage Event | Authorize Action, Append Event |
| Verify & Publish Public Trace | Verify Integrity |
| Scan QR & View Public Trace | Public Trace |

- **5 component kèm function** hiện thực hóa các service.

**Điểm mạnh để viết:**

- Hình dễ đọc nhất bộ: đọc từ trên xuống là thấy vai trò → bước nghiệp vụ → dịch vụ → component.
- Giao bước công bố cho Retail Receiver, khớp B-01, B-02 và kiểm thử T-09c/T-09d.

**Vấn đề:**

- **R-02:**
  - Bước "Verify & Publish Public Trace" chỉ được hỗ trợ bởi Verify Integrity (kiểm chứng). Không có dịch vụ nào cho việc công bố, tức là ghi hoặc duyệt PublicTraceProfile.
  - Bước này cũng không có Authorize Action, trong khi kiểm thử T-09c (quản trị viên bị từ chối công bố) chứng minh việc công bố có kiểm quyền.
  - Đề xuất:
    - thêm serving "Authorize Action → Verify & Publish Public Trace";
    - thêm một dịch vụ công bố, ví dụ "Publish Trace Profile". Dịch vụ này do QR / Public Portal hoặc Batch & Traceability hiện thực hóa, và có access ghi vào PublicTraceProfile.
- **R-05:** Integrity cung cấp "Verify Integrity" ở đây nhưng "Append Hash Chain" ở C-02 và C-04.
- **R-12:** [hướng dẫn chèn hình](chen-hinh-phase-CD.md) mô tả Hình 7 có nhắc "Platform Administrator… không mặc nhiên có quyền công bố", nhưng hình không vẽ Platform Administrator. Câu này nên chuyển sang phần giải thích B-01, hoặc ghi rõ "không có trên hình".
- **R-11:** ảnh độ phân giải thấp, tiêu đề bị cắt.

**Gợi ý viết:** "Bốn vai trò thực hiện lần lượt bốn bước. Farm Data Owner cấp hoặc thu hồi quyền qua Grant Sharing. Processor Operator đọc dữ liệu được chia sẻ và ghi sự kiện công đoạn; mỗi thao tác đều qua Authorize Action. Retail Receiver kiểm chứng lịch sử lô bằng Verify Integrity rồi công bố hồ sơ. Người tiêu dùng quét QR và chỉ nhận các trường đã duyệt."

---

### C-04 — Đánh giá quyền, ghi sự kiện và kiểm toán (Hình 8)

**Mục đích.** Phóng to một chức năng hẹp (theo cẩm nang K8): một yêu cầu ghi sự kiện được kiểm quyền, ghi và kiểm toán như thế nào.

**Thành phần:**

- **3 component ở hàng trên:**

| Component | Function | Service | Data |
|---|---|---|---|
| Authorization & Policy | Evaluate Access Policy | Authorize Action | đọc SharingGrant và Membership |
| Audit & Monitoring | Record Audit & Alerts | — | ghi AuditRecord |
| Integrity / Ledger | Hash-chain & Verify | Append Hash Chain | — |

- **Batch & Traceability Service ở hàng dưới:**
  - function Validate Event Request đọc Batch, SharingGrant, TraceEvent;
  - Validate Event Request —(triggering "ALLOW")→ function Append Event;
  - Append Event ghi TraceEvent.
- **Các quan hệ nối hai hàng:**
  - Authorize Action —(serving)→ Validate Event Request;
  - Append Hash Chain —(serving)→ Append Event;
  - Evaluate Access Policy —(flow "ALLOW / DENY + reason_code")→ Record Audit & Alerts.

**Điểm mạnh để viết:**

- Thể hiện đúng ba nguyên tắc:
  - kiểm quyền trước khi ghi;
  - chỉ ALLOW mới ghi;
  - audit cả hai kết quả.
- Nhãn reason_code khớp B-03 ("403 + reason_code").
- Membership xuất hiện đúng chỗ: kiểm quyền cần biết người dùng thuộc tổ chức nào.

**Vấn đề:**

- **R-06:**
  - "Append Event" ở đây là Application Function, còn ở C-02 và C-03 là Application Service cùng tên.
  - Ở C-02 và C-03, Batch & Traceability có function "Manage Event Timeline". Ở C-04, nó lại có hai function Validate Event Request và Append Event, nhưng mô hình không có quan hệ composition nào nối hai function này với Manage Event Timeline.
  - Đề xuất:
    - đổi tên function ở C-04 thành "Append Trace Event";
    - thêm composition "Manage Event Timeline → Validate Event Request / Append Trace Event" trong mô hình, hoặc ghi một câu giải thích trong báo cáo.

**Gợi ý viết:** "Validate Event Request đọc lô, grant và lịch sử sự kiện, rồi gọi Authorize Action. Evaluate Access Policy đối chiếu Membership và SharingGrant, trả ALLOW hoặc DENY kèm reason_code và luôn chuyển kết quả sang Audit. Chỉ khi ALLOW, Append Event mới ghi TraceEvent; Integrity / Ledger nối event_hash với previous_hash để phát hiện sửa đổi."

---

### D-01 — Hạ tầng và triển khai logic (Hình 9)

**Mục đích.** Các node, phần mềm hệ thống, mạng và artifact của phương án triển khai đích.

**Thành phần:**

- **Thiết bị và nguồn dữ liệu:** Device Partner Browser và Consumer Smartphone; Node IoT Simulator / Gateway (artifact mock-sensor-producer script).
- **Mạng:**
  - Internet (HTTPS / TLS);
  - Private Platform Network, realization ra Internal Service Path.
- **Edge / API Gateway Node:**
  - System Software API Gateway / Reverse Proxy;
  - Technology Function "TLS Termination, Token Check, Rate Limit & Routing", realization ra API Routing Service;
  - HTTPS :443 Endpoint gán cho API Routing Service.
- **Application Runtime Node:** Container Runtime chứa artifact traceability-services image.
- **Database Node:** PostgreSQL (RLS tùy chọn) chứa 2 artifact:
  - relational schema;
  - append-only event table + hash chain.
- **Audit & Monitoring Node:** artifact audit store + dashboard.

**Điểm mạnh để viết:**

- Phân tầng rõ: bên ngoài → Internet → Edge → mạng nội bộ → các node.
- Artifact cụ thể (image, schema, bảng append-only) cho thấy quyết định "lịch sử chỉ ghi thêm" được hiện thực ở tầng lưu trữ.
- PostgreSQL mô hình đúng là System Software, không phải Node.
- IoT mô phỏng khớp Constraint "Mock IoT" ở A-01.

**Vấn đề:**

- **R-07:** không có quan hệ nào nối tầng công nghệ với tầng ứng dụng.
  - Artifact traceability-services image chỉ ghi trong documentation rằng nó "gói các component C-02", không có quan hệ realization tới component.
  - Theo TOGAF Phase D, người chấm thường hỏi "component nào chạy ở đâu".
  - Đề xuất: thêm realization từ artifact tới các Application Component trong mô hình. Nếu không muốn vẽ thêm lên view, ít nhất nêu trong báo cáo kèm một bảng ánh xạ component → node.
- **R-09:** API Gateway là System Software ở D-01 nhưng là Application Component ở D-02. Cả hai đều hợp lệ nếu hiểu là hai góc nhìn, nhưng phải giải thích trong báo cáo, nếu không sẽ bị coi là thiếu nhất quán.
- **[CẦN XÁC NHẬN] trong documentation:**
  - Container Runtime: công nghệ runtime thực tế;
  - bảng sự kiện: đặt cùng DBMS hay tách kho riêng.
- **Prototype chạy trong trình duyệt**, không theo D-01. [Hướng dẫn chèn hình](chen-hinh-phase-CD.md) đã ghi điều này; báo cáo nên giữ câu đó.

**Gợi ý viết:** "Thiết bị của đối tác, người tiêu dùng và bộ mô phỏng IoT kết nối qua Internet bằng HTTPS tới Edge Node. Tại đây, API Gateway kết thúc TLS, kiểm token, giới hạn tần suất và định tuyến. Các node nội bộ trao đổi qua Internal Service Path trên mạng riêng. Bảng sự kiện append-only có chuỗi băm là artifact của PostgreSQL; audit được lưu ở node riêng để tách quyền ghi."

---

### D-02 — Phân vùng bảo mật và kiểm soát ủy quyền (Hình 10)

**Mục đích.** Các vùng bảo mật logic và đường đi có đánh số của một yêu cầu.

**Thành phần:**

- **4 Grouping:**

| Vùng | Phần tử |
|---|---|
| Public Zone | Partner Web UI, QR / Public Portal |
| Edge Zone | API Gateway |
| Application Zone | Authorization & Policy, Audit & Monitoring, Batch & Traceability, Organization & Identity |
| Data Zone | AuditRecord, SharingGrant, TraceEvent, PublicTraceProfile |

- **Luồng đánh số:**
  1. Partner Web UI → API Gateway: "HTTPS + token"
  2. Organization & Identity → API Gateway: "token + org context"
  3. Authorization & Policy → API Gateway: "ALLOW / DENY"
  4. API Gateway → Batch & Traceability: "chỉ khi ALLOW"
- **Luồng bổ sung:**
  - Authorization → Audit: "ALLOW + DENY";
  - Authorization —"tra cứu grant"→ SharingGrant;
  - Batch & Traceability —"append-only"→ TraceEvent;
  - QR —"chỉ trường D3 đã duyệt"→ PublicTraceProfile.

**Điểm mạnh để viết:**

- Đánh số giúp người đọc lần đúng thứ tự xử lý.
- Thể hiện "mặc định từ chối": chỉ ALLOW mới tới service nghiệp vụ.
- Tách hẳn đường QR khỏi đường nội bộ.
- Documentation ghi rõ Grouping chỉ là vùng logic, không tự tạo firewall. Đây là ý hay để viết, chứng tỏ nhóm hiểu giới hạn của ký pháp.

**Vấn đề:**

- **R-09:** API Gateway ở đây là Application Component, còn ở D-01 là System Software.
- **Documentation của Application Zone liệt kê cả Sharing và Integrity**, nhưng hình không vẽ hai component này. Chấp nhận được với bản rút gọn; nên có một câu trong báo cáo.
- **R-15:** nhãn luồng 1 và 2 đè viền vùng Edge.

**Gợi ý viết:** "Một yêu cầu từ Web UI đi qua bốn bước. Gateway nhận token (1), lấy ngữ cảnh tổ chức từ Identity (2), hỏi Authorization (3), và chỉ chuyển tiếp tới Batch & Traceability khi được ALLOW (4). Authorization tra SharingGrant và gửi mọi quyết định sang Audit. QR Portal ở vùng công khai chỉ đọc PublicTraceProfile. Bốn vùng là phân vùng logic; kiểm soát thực tế nằm ở API, service và cơ sở dữ liệu."

---

### E-01 — Lộ trình chuyển đổi Baseline → Target (Hình 11)

**Mục đích.** Các giai đoạn chuyển đổi, khoảng trống cần đóng ở mỗi giai đoạn và gói công việc tương ứng.

**Thành phần:**

- **5 Plateau** nối bằng triggering: P0 Baseline (giả định) → P1 Nền tảng định danh và lô → P2 Chia sẻ có kiểm soát → P3 Truy xuất có kiểm chứng → P4 Target QR và vận hành.
- **4 cột P1–P4**, mỗi cột: Gap —(association)— Work Package —(realization)→ Deliverable —(realization)→ Plateau.

| Plateau | Gap | Work Package | Deliverable |
|---|---|---|---|
| P1 | G-01 Định danh phân tán | WP-01 Nền tảng định danh | Định danh, Membership và ngữ cảnh tenant |
| P2 | G-02 Chia sẻ thủ công, khó thu hồi | WP-03 Cấp quyền và kiểm tra policy | Sharing Registry và policy |
| P3 | G-03 Lịch sử sửa đè | WP-04 Kiểm chứng và ghi vết | Kho toàn vẹn, audit và IoT mock |
| P4 | G-05 QR chưa tách dữ liệu riêng | WP-05 Công bố truy xuất | PublicTraceProfile và QR |

- **Implementation Event** "Đối chiếu QR, diễn tập và demo" —(triggering)→ P4.

**Điểm mạnh để viết:**

- Mỗi giai đoạn đóng đúng một khoảng trống và khớp một mạch ở A-01:
  - G-02 ↔ FR-04 và FR-06;
  - G-03 ↔ FR-08;
  - G-05 ↔ FR-10.
- Documentation của Work Package ghi phụ thuộc (WP-03 phụ thuộc WP-01 và WP-02) và điều kiện hoàn thành.

**Vấn đề:**

- **WP-02 và WP-06, cùng G-04, G-06, G-07, không có trên hình.** Documentation của view có nói "gộp vào cột tương ứng, chi tiết ở Bảng 10". Tuy vậy:
  - P1 ghi "Hoàn tất WP-01 và WP-02";
  - WP-03 và WP-04 ghi phụ thuộc WP-02.
  
  Người đọc sẽ tìm WP-02 trên hình. Kịch bản trình bày cũng có câu "Đối chiếu WP-02 và WP-06 với Bảng 10", nên báo cáo phải có Bảng 10 ngay cạnh hình.
- **R-04:** documentation của P3 và Deliverable nhắc FR-07, FR-09, FR-11; Deliverable P4 nhắc NFR-04. Các yêu cầu này không có ở A-01.
- **R-14:**
  - Gap đang nối với Work Package. Cách mô hình phổ biến hơn là nối Gap với hai Plateau mà nó nằm giữa. Cách hiện tại vẫn hợp lệ.
  - Tên "G-03 Lịch sử sửa đè" thiếu dấu "·" so với các gap khác.
- **R-16:** tên tệp ảnh `E-01.png` khác quy ước.

**Gợi ý viết:** "Từ hiện trạng giả định (trao đổi file, phân quyền thủ công), nền tảng đi qua bốn giai đoạn: thống nhất định danh và lô, chia sẻ có kiểm soát, truy xuất có kiểm chứng, và công bố QR. Mỗi giai đoạn đóng một khoảng trống bằng một gói công việc có sản phẩm bàn giao cụ thể. Trạng thái đích P4 đạt được khi đối chiếu xong các trường QR, rà soát grant, diễn tập sao lưu và chạy demo. Phụ thuộc giữa các gói và WP-02, WP-06 trình bày ở Bảng 10."

---

## 4. Danh sách vấn đề tổng hợp

Mức độ:

- **Cao:** sai hoặc thiếu nội dung, người chấm dễ hỏi.
- **Trung bình:** thiếu nhất quán, cần giải thích hoặc sửa nhỏ.
- **Thấp:** hình thức.

| Mã | Mức | Sơ đồ | Vấn đề | Sửa |
|---|---|---|---|---|
| R-01 | Cao | A-01 | Thiếu Stakeholder Retail; "Processor" khác "Processor Organization" ở B-01 | Thêm "Retail Organization", nối association tới Trusted Traceability (và Controlled Data Exchange); đổi tên Processor |
| R-02 | Cao | C-03 | Bước "Verify & Publish" không có dịch vụ công bố, không có Authorize Action | Thêm serving Authorize Action → bước này; thêm service "Publish Trace Profile" có access ghi PublicTraceProfile |
| R-03 | Cao | B-03 | "Return 403 Denied" và "Request denied" nằm lane Audit; nhánh ALLOW không phản hồi Processor B | Chuyển hai phần tử sang lane API Gateway; thêm message phản hồi ở nhánh ALLOW hoặc ghi chú hình chỉ xét DENY |
| R-04 | Cao | A-01, E-01 | Truy vết đứt: Audit và Integrity không có mạch động lực; FR-07, FR-09, FR-11, NFR-04 không có trong mô hình | Thêm FR cho audit và toàn vẹn vào A-01 (nối Data Accountability / Append-only History → FR → Audit, Integrity); hoặc bỏ các mã FR này khỏi E-01 và giải thích trong báo cáo |
| R-05 | Cao | C-02 | Integrity chỉ hiện "Append Hash Chain", thiếu "Verify Integrity" mà C-03 dùng | Thêm "Verify Integrity" vào C-02 |
| R-06 | Trung bình | C-02, C-03, C-04 | "Append Event" vừa là service vừa là function; Manage Event Timeline không nối với Validate và Append | Đổi tên function thành "Append Trace Event"; thêm composition hoặc giải thích |
| R-07 | Trung bình | D-01 | Không có quan hệ artifact → application component | Thêm realization trong mô hình hoặc bảng ánh xạ trong báo cáo |
| R-08 | Trung bình | B-02 | Send task "Request Additional Data" không có message flow | Thêm message flow tới Processor B hoặc đổi thành task thường |
| R-09 | Trung bình | D-01, D-02 | API Gateway là System Software ở D-01, Application Component ở D-02 | Giải thích hai góc nhìn trong báo cáo |
| R-10 | Trung bình | B-01 | Platform Administrator không tham gia gì; documentation role ghi "dùng lại từ B-01" | Nối role với một process quản trị (hoặc ghi rõ phạm vi); sửa documentation |
| R-11 | Trung bình | B-01, C-03 | Ảnh 1090×750 và 1060×595, khác font, tiêu đề bị cắt | Xuất lại bằng Archi (scale 200%) |
| R-12 | Trung bình | C-02, hướng dẫn chèn hình | Câu mô tả trỏ tới phần tử không có trên hình (Certificate, IoT Ingestion; Platform Administrator ở Hình 7) | Sửa câu mô tả |
| R-13 | Thấp | C-01 | Thiếu bội số trên 2 association; nhãn "owner / tham gia" gộp 2 quan hệ | Thêm "1 : N"; tách dây hoặc giải thích |
| R-14 | Thấp | E-01 | Gap nối Work Package thay vì Plateau; "G-03" thiếu dấu "·" | Tùy chọn |
| R-15 | Thấp | B-01, B-02, B-03, C-02, D-02 | Dây cắt nhau, nhãn bị ngắt hoặc đè viền | Chỉnh bố cục |
| R-16 | Thấp | E-01 | Tên tệp `E-01.png` khác quy ước | Đổi thành "E-01 Implementation & Migration.png", sửa các liên kết |
| R-17 | Thấp | A-01, C-02 | Constraint và interaction không có dây; phần tử Motivation thiếu documentation | Tùy chọn |

## 5. Thứ tự đề xuất sửa

1. **Mô hình ArchiMate:**
   - R-01, R-04 (A-01);
   - R-02 (C-03);
   - R-05, R-06 (C-02, C-04);
   - sau đó cập nhật tệp lẻ, tệp gộp và `phase-*.json` / `*.exchange.xml`.
2. **BPMN:** R-03 (B-03) và R-08 (B-02) trên bpmn.io, rồi xuất lại PNG.
3. **Xuất lại ảnh:** R-11, cùng mọi view đã sửa ở bước 1, bằng Archi để đồng bộ độ phân giải.
4. **Văn bản:** R-07, R-09, R-12 (giải thích trong báo cáo và sửa documentation).
5. **Nếu còn thời gian:** R-10, R-13 → R-17.

Sau mỗi lần sửa, chạy lại:

- kiểm tra quan hệ và cấu trúc;
- so khớp tệp gộp với tệp lẻ;
- `python3 -B -m unittest discover -s tools`.

## 6. Câu hỏi người chấm có thể đặt và căn cứ trả lời

| Câu hỏi | Căn cứ |
|---|---|
| Vì sao Principle "realize" Goal? | ArchiMate 3.1 cho phép Principle realization Goal: nguyên tắc là cách đạt mục tiêu. Quan hệ đã qua kiểm tra luật của Archi |
| Grouping ở D-02 có phải firewall không? | Không. Documentation của từng zone ghi rõ đây là phân vùng logic; kiểm soát thực tế ở API, service và cơ sở dữ liệu (Tab 1 §6.6) |
| Sao cả ALLOW cũng phải audit? | Để truy được ai đã đọc hoặc ghi dữ liệu của ai (Data Accountability). Thể hiện ở C-04, D-02, B-03 |
| Sửa sai số liệu thu hoạch thế nào khi lịch sử append-only? | Chủ dữ liệu tạo CorrectionEvent tham chiếu sự kiện gốc (C-01, FR-08); bản gốc giữ nguyên (B-03, T-04) |
| Sao không dùng blockchain? | Constraint "No Public Blockchain" ở A-01; chuỗi băm theo lô ở Integrity / Ledger và bảng append-only (D-01) đủ phát hiện sửa đổi |
| Retail E công bố QR thì có đọc được hồ sơ nguồn không? | Quyền công bố độc lập với READ_ORIGIN (documentation Retail Receiver); T-06 trả DENY khi grant hết hạn |
| Component chạy ở node nào? | Hiện chỉ có trong documentation artifact traceability-services image (D-01). Cần bảng ánh xạ, xem R-07 |
| Vì sao API Gateway có hai loại phần tử? | D-01 nhìn từ hạ tầng (phần mềm reverse proxy), D-02 nhìn từ ứng dụng (thành phần định tuyến và xác thực). Xem R-09 |
