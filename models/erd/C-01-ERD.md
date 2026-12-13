# C-01 ERD bổ trợ: mô hình dữ liệu logic

Bổ trợ cho view C-01 trong [phase-c.json](../archimate/phase-c.json). Nguồn: Tab 1 §4.3, §4.7, §4.8 và tab “bản chính thức” Phụ lục C.2. View ArchiMate C-01 chỉ giữ Data Object và cardinality logic. Khóa, thuộc tính và bảng liên kết nằm ở đây.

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
        string event_hash
        string status
        string idempotency_key UK
    }
    CorrectionEvent {
        string correction_id PK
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

## Ràng buộc chính

- Organization N–N Batch đi qua bảng liên kết SupplyChainParticipation (Tab 1 §4.8), không lưu trực tiếp.
- SharingGrant cấp theo lô với `resource_type` và `resource_id`, không cấp cho toàn tenant. Thu hồi bằng `status = REVOKED`, không xóa.
- TraceEvent ở trạng thái Confirmed là append-only. Mọi đính chính tạo CorrectionEvent tham chiếu `reference_event_id` (FR-08).
- `idempotency_key` của TraceEvent là duy nhất để retry không tạo sự kiện trùng (Tab 1 §4.9).
- QR Portal chỉ đọc PublicTraceProfile (FR-10).
- AuditRecord ghi cả ALLOW và DENY, và hạn chế sửa hoặc xóa.

## Giả định cần xác nhận

- `[CẦN XÁC NHẬN]` Kiểu dữ liệu ở trên là gợi ý logic, chưa gắn với DBMS cụ thể.
- `[CẦN XÁC NHẬN]` Ký hiệu FK của `owner_org_id`, `grantor_org_id`, `grantee_org_id`, `created_by_org_id`, `issuer_org_id` và `AuditRecord.organization_id` được suy ra từ §4.6. Từ điển dữ liệu §4.7 chưa đánh dấu FK cho các trường này.
- `[CẦN XÁC NHẬN]` Unique `(batch_id, version)` cho PublicTraceProfile khi lưu nhiều phiên bản công bố.
