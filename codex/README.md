# Dựng mô hình trong Archi

Chạy từ thư mục gốc với Python 3.11 trở lên. Tệp [docs.txt](../docs.txt) dẫn tới báo cáo và cẩm nang của đề tài XII, biến thể C.

## Bắt đầu phiên mới

MCP `archimate` và skill `$archimate-redraw` đã được đăng ký trong checkout này. Từ thư mục gốc, mở phiên Codex có MCP bằng lệnh sau.

```sh
python3 codex/setup.py --launch
```

Ví dụ yêu cầu cho phiên mới.

> $archimate-redraw Hoàn thiện view A-01 theo cẩm nang trong docs.txt. Bắt đầu từ models/archimate/variant-c.json, giữ ID hiện có và tạo bản .archimate cập nhật.

[Mẫu `variant-c.archimate`](../models/archimate/variant-c.archimate) đã được Archi 5.12 tạo và mở lại thành công. Mẫu gồm một phần của A-01 với 5 phần tử và 3 quan hệ. Dùng Phụ lục A và Tab 2 trong tài liệu nguồn để tiếp tục dựng các view.

## Khởi tạo trên checkout mới

```sh
python3 codex/setup.py
```

Lệnh đăng ký MCP `archimate` trong `.codex/config.toml` và liên kết skill `$archimate-redraw` vào `.agents/skills/`. Ở project tin cậy, Codex đọc cấu hình này khi mở phiên mới. `--launch` truyền cấu hình MCP riêng cho phiên và hoạt động cả khi lớp cấu hình project chưa được nạp. [Hướng dẫn MCP của Codex](https://learn.chatgpt.com/docs/extend/mcp?surface=cli)

Môi trường chỉ đọc hai thư mục cấu hình vẫn chạy được các lệnh Python bên dưới và đọc [skill theo đường dẫn](skills/archimate-redraw/SKILL.md).

## Tạo tệp mở được trong Archi

```sh
python3 tools/archimate_mcp.py validate_model models/archimate/variant-c.json
python3 tools/archimate_mcp.py build_exchange models/archimate/variant-c.json
```

Hai lệnh tương ứng với các tool MCP `validate_model` và `build_exchange`, cùng tham số `spec_path`. Lệnh build tái tạo `models/archimate/variant-c.exchange.xml` từ [JSON mẫu](../models/archimate/variant-c.json). Mở **File → Import → Open Exchange XML Model…** trong Archi rồi lưu mô hình thành `.archimate`. Khi cần một bản xuất trong báo cáo, mở view và xuất hình với cùng mã sơ đồ. Giữ JSON làm nguồn tái tạo XML, đồng bộ ngược các thay đổi bố cục hoặc quan hệ cần lưu để tái tạo. [Archi User Guide](https://www.archimatetool.com/downloads/archi/Archi%20User%20Guide.pdf#page=115)

Nếu dùng Archi CLI, thay `Archi` bằng đường dẫn executable nếu cần. Lệnh sau lưu bản native mới và giữ tệp mẫu để đối chiếu. [Tài liệu Archi CLI](https://github.com/archimatetool/archi/wiki/Archi-Command-Line-Interface)

```sh
Archi -application com.archimatetool.commandline.app -consoleLog -nosplash --abortOnException \
  --xmlexchange.import "$PWD/models/archimate/variant-c.exchange.xml" \
  --saveModel "$PWD/models/archimate/variant-c-updated.archimate"
```

## Mở rộng JSON

- `elements` định nghĩa ID, `type`, `name` và `documentation` tùy chọn. Dùng lại cùng ID khi phần tử xuất hiện trong nhiều view.
- `relationships` định nghĩa ID, loại, `source` và `target` theo ID phần tử. Với `Access`, có thể thêm `accessType` là `Access`, `Read`, `Write` hoặc `ReadWrite`.
- `views` định nghĩa ID, tên, `nodes` và `connections`. Mỗi node dùng `element` để tham chiếu mô hình, tọa độ `x`, `y` và kích thước `w`, `h`. Nếu dùng `parent`, khai báo node cha trước và đặt tọa độ con theo cha. Mỗi connection tham chiếu một `relationship` và hai ID node trong view. Có thể thêm `bendpoints` gồm các cặp `x`, `y`.

Giữ B-02, B-03 dưới dạng BPMN và dùng ERD bổ trợ cho C-01 khi cần. Các mã và mục hướng dẫn nằm trong Phụ lục A và Tab 2 của tài liệu nguồn.
