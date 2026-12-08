# Repository Guidelines

## Nguồn và phạm vi

- [`docs.txt`](docs.txt) trỏ tới báo cáo và cẩm nang IT4350, chủ đề XII, biến thể C. Dùng Tab 1 cho kiến trúc hiện tại, Phụ lục A cho danh mục sơ đồ và Tab 2 mục C–E để dựng và kiểm tra từng sơ đồ.
- `De_BTL_Kien_truc_HTTT_2026.pdf` quy định phạm vi, sản phẩm nộp và tiêu chí chấm. `Chapter 9. Archimate Case Study.pdf` minh họa ArchiSurance. `Nhom16_final.pdf` là báo cáo tham khảo của Nhóm 16.

## Khởi tạo và dựng sơ đồ

Đọc [hướng dẫn cài đặt](codex/README.md) và chạy `python3 codex/setup.py` một lần trong checkout có quyền ghi. Khi dựng lại sơ đồ, dùng `$archimate-redraw` hoặc đọc trực tiếp [SKILL.md](codex/skills/archimate-redraw/SKILL.md).

Trước khi sửa, xác định mã sơ đồ, mục nguồn, đầu ra và phạm vi kiểm tra. Dùng chung ID yêu cầu, tên tổ chức, dịch vụ và đối tượng dữ liệu. Ghi lại giả định chưa xác nhận. Giữ nguồn chỉnh sửa được cùng bản xuất. Với BPMN, dựng B-02 và B-03 bằng công cụ BPMN.

## Điều phối subagents

- Tự xử lý việc nhỏ hoặc phụ thuộc chặt. Khi có các đầu ra độc lập, giao tối đa ba subagents trực tiếp và giữ phần tích hợp ở agent chính.
- Mỗi nhiệm vụ chỉ cần mã sơ đồ, mục nguồn cần đọc, đường dẫn được phép ghi và tiêu chí đạt. Truyền phần ngữ cảnh cần thiết và dùng chung bảng tên/ID ở chế độ chỉ đọc.
- Mỗi subagent ghi kết quả vào tệp riêng và chỉ báo đường dẫn hoặc blocker. Agent chính làm phần việc độc lập trong lúc đó, dựa vào thông báo hoàn tất tự động và đọc tệp ở bước tích hợp. Chỉ chờ khi đầu ra đó chặn tích hợp. Một người sửa mô hình tổng và chạy kiểm tra cuối.

## Kiểm tra và thay đổi

Chạy `python3 -B -m unittest discover -s tools` khi sửa MCP. Dùng các kiểm tra ký pháp và truy vết trong skill khi sửa sơ đồ. Với PDF, kiểm tra trực quan trang thay đổi và chạy `gs -q -dBATCH -dNOPAUSE -sDEVICE=nullpage ./*.pdf` khi có Ghostscript.

Checkout hiện tại thiếu lịch sử Git để xác định quy ước commit. Dùng tiêu đề ngắn nêu hành động. Trong PR, ghi mã sơ đồ hoặc trang đã sửa, cách kiểm tra, issue liên quan và ảnh nếu bố cục thay đổi.
