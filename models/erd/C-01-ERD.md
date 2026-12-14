# C-01 · Mô hình dữ liệu logic bổ trợ

Sơ đồ [C-01](../archimate/phase-c.json) thể hiện các đối tượng nghiệp vụ, đối tượng dữ liệu và bội số quan hệ. ERD dưới đây bổ sung khóa, thuộc tính và bảng liên kết theo Tab 1 §4.3, §4.7, §4.8 và Phụ lục C.2 của tab “bản chính thức”. Xem [đối chiếu sau rà soát](../doi-chieu-review.md) để phân biệt nội dung báo cáo với các giả định bổ sung.

```mermaid
erDiagram
    Organization ||--o{ Membership : "has"
    Organization ||--o{ Batch : "owns (owner_org_id)"
    Organization ||--o{ SupplyChainParticipation : "participates"
    Batch ||--o{ SupplyChainParticipation : "involves"
    Organization ||--o{ SharingGrant : "grantor_org_id"
    Organization ||--o{ SharingGrant : "grantee_org_id"
    Batch ||--o{ SharingGrant : "resource scope (resource_type = BATCH)"
    Batch ||--o{ TraceEvent : "has"
    TraceEvent ||--o| CorrectionEvent : "correction event (event_id)"
    TraceEvent ||--o{ CorrectionEvent : "reference_event_id"
    Batch ||--o{ IoTReading : "measured for"
    Batch ||--o{ Certificate : "certifies"
    Batch ||--o{ PublicTraceProfile : "publication versions"
    Organization ||--o{ AuditRecord : "organization_id"

    Organization {
        string organization_id PK
        string name
        string organization_type
        string status
        datetime created_at
    }
    Membership {
        string membership_id PK
        string user_id FK
        string organization_id FK
        string role_code
        string status
        datetime valid_from
        datetime valid_to
    }
    Batch {
        string batch_id PK
        string owner_org_id FK
        string product_code
        string lot_code
        string origin_location
        datetime created_at
        string current_status
    }
    SupplyChainParticipation {
        string participation_id PK
        string batch_id FK
        string organization_id FK
        string business_stage
        string participation_status
        datetime start_at
        datetime end_at
    }
    SharingGrant {
        string grant_id PK
        string grantor_org_id FK
        string grantee_org_id FK
        string resource_type
        string resource_id
        string data_scope
        string allowed_actions
        string purpose
        datetime valid_from
        datetime expires_at
        boolean allow_onward_share
        string status
        int version
    }
    TraceEvent {
        string event_id PK
        string batch_id FK
        string created_by_org_id FK
        string event_type
        datetime occurred_at
        datetime recorded_at
        json payload
        string previous_hash
        string event_hash UK
        string status
        string idempotency_key UK
    }
    CorrectionEvent {
        string correction_id PK
        string event_id FK, UK
        string reference_event_id FK
        string created_by_org_id FK
        string reason
        json corrected_fields
        datetime recorded_at
        string correction_hash
    }
    IoTReading {
        string reading_id PK
        string batch_id FK
        string device_id
        string message_id
        string metric
        decimal value
        string unit
        datetime observed_at
        datetime received_at
        string quality_status
        string source_signature
    }
    Certificate {
        string certificate_id PK
        string batch_id FK
        string issuer_org_id FK
        string certificate_type
        datetime issued_at
        datetime valid_until
        string status
        string document_reference
    }
    PublicTraceProfile {
        string profile_id PK
        string batch_id FK
        int version
        json approved_fields
        string publication_status
        datetime published_at
        string approved_by
    }
    AuditRecord {
        string audit_id PK
        string actor_id
        string organization_id FK
        string action
        string resource_type
        string resource_id
        string decision
        string reason_code
        datetime timestamp
        string correlation_id
    }
```

## Phạm vi và quyền truy cập

- Mỗi tổ chức có thể sở hữu nhiều lô. Nhiều tổ chức có thể tham gia cùng lô qua SupplyChainParticipation. Tham gia chuỗi không tự động cấp quyền truy cập.
- `tenant_id` là `organization_id` của Membership mà người dùng chọn trong phiên đã xác thực. Kiểm tra trạng thái ACTIVE và khoảng hiệu lực của Membership. Bỏ qua tổ chức tự khai trong nội dung yêu cầu.
- Batch thuộc `owner_org_id`. TraceEvent và CorrectionEvent ghi `created_by_org_id`. Certificate dùng `issuer_org_id`. SharingGrant ghi tổ chức cấp và tổ chức nhận. Truy cập liên tổ chức cần đúng vai trò và grant có hiệu lực.
- Khi `resource_type = BATCH`, `resource_id` tham chiếu `Batch.batch_id`. Mọi điều kiện về bên nhận, lô, hành động, phạm vi dữ liệu, mục đích và thời hạn phải thỏa mãn trên cùng một grant. Thu hồi bằng REVOKED, giữ lịch sử thay đổi. Chỉ được chia sẻ tiếp nếu chủ dữ liệu cho phép rõ ràng.
- Farm A cấp riêng `GR-PUB-001` cho Retail E trên `LOT-2026-001`, với phạm vi `PUBLIC_PROFILE`, hành động `PUBLISH_PROFILE` và mục đích `PUBLISH_TRACE`. Grant này có thể hết hạn hoặc bị thu hồi độc lập với `GR-004` cấp quyền đọc nguồn gốc.
- Publish Public Trace của Batch & Traceability ghi phiên bản PublicTraceProfile sau khi kiểm quyền và duyệt trường. Cặp `(batch_id, version)` là duy nhất. QR chỉ đọc bản đã công bố.

## Toàn vẹn và kiểm toán

- Mỗi TraceEvent đã xác nhận được giữ nguyên. Khóa `idempotency_key` giúp nhận biết yêu cầu ghi lặp. Sự kiện đầu có `previous_hash = GENESIS`. Các sự kiện tiếp theo dùng mã băm của sự kiện liền trước cùng lô.
- Mỗi CorrectionEvent có `event_id` duy nhất tham chiếu một TraceEvent mới loại CORRECTION_EVENT. `reference_event_id` trỏ về sự kiện gốc cùng lô. Một sự kiện gốc có thể có nhiều đính chính. Mã băm của sự kiện mới bao phủ lý do, trường sửa, tham chiếu, chủ thể và mã băm trước. `correction_hash` bằng `event_hash` của sự kiện mới.
- Với IoTReading, cặp `(device_id, message_id)` là duy nhất. Giả định thiết bị giữ nguyên mã bản tin khi gửi lại.
- AuditRecord ghi ALLOW và DENY trước khi thực thi. Kết quả ghi có cùng `correlation_id` với quyết định. Quyền đọc nhật ký toàn hệ thống cần phê duyệt theo mục đích và thời hạn.

## Giả định triển khai

Kiểu dữ liệu là gợi ý logic. `allowed_actions` biểu diễn một tập hành động. Lược đồ vật lý cần kiểm tra các khóa ngoại và ràng buộc cùng lô trong giao dịch. Những kiểm tra trên trình duyệt chỉ minh họa quy tắc nghiệp vụ.
