**Ý chính:** Mục này hướng dẫn so sánh kết quả kiểm tra hình thức (formal verification) trước và sau khi sửa code. Bạn lưu một bản chụp trước khi sửa (baseline) ra ngoài thư mục repo. Sau khi sửa, bạn so với bản chụp đó để biết lần sửa nào ảnh hưởng claim nào.

**Vì sao cần bản chụp trước khi sửa:** Nếu không có nó, bạn có thể gán nhầm thay đổi cũ cho lần sửa này.

**Áp dụng khi:** Bạn sửa trực tiếp code có ảnh hưởng đến claim hoặc input hình thức. Việc này xảy ra qua `improve-harness` hoặc khi giải một ticket.

**Các bước**

1. Trước khi sửa, từ thư mục gốc repo, chạy lệnh PowerShell sau. Lệnh ghi báo cáo JSON vào một file tạm nằm ngoài checkout:

```powershell
$checker = '.agents/skills/formal-verification/scripts/registry.py'
$before = Join-Path ([IO.Path]::GetTempPath()) ("registry-" + [guid]::NewGuid() + ".json")
python -I $checker --json | Set-Content -LiteralPath $before -Encoding utf8
```

2. Kiểm tra bản chụp trước khi sửa. Giữ nó cho đến lần so sánh cuối cùng.
3. Sửa code.
4. Chạy lệnh so sánh. Thêm `--json` nếu bạn muốn bản đồ `impact`:

```powershell
python -I $checker --baseline $before
```

**Quy tắc khi chạy**

- Dùng cùng một bộ lọc model ở cả hai lệnh.
- Với quy tắc và runner dùng chung, nên dùng toàn bộ catalog.
- Chỉ dùng báo cáo do đúng phiên bản checker này tạo ra.
- Bản chụp thiếu, hỏng hoặc khác bộ lọc sẽ cho exit 2.
- Tạo bản chụp mới cho mỗi checkout và sau mỗi lần migration.
- Bản chụp gồm cả các sửa đổi cục bộ đang có. Bản chụp chỉ từ HEAD có thể gán nhầm công việc trước đó cho lần sửa này.
- Checksum của báo cáo tạm gắn bản chụp với checkout và vị trí đó. Vì vậy bản chụp riêng không dùng được ở nơi khác.

**Nếu không so sánh được:** Xem trực tiếp các dòng kiểm tra hiện tại. Dùng diff gốc để tìm claim nào bị ảnh hưởng.

**Cách đọc kết quả**

- **Impact** liệt kê các check được thêm, bị xóa hoặc thay đổi. Nó cũng liệt kê các check phụ thuộc, theo thứ tự tiên quyết. Đối chiếu các đường dẫn đó với diff của task.
- **Freshness** và exit code chỉ mô tả lựa chọn kiểm tra hiện tại. Một check cũ không liên quan có thể làm exit 1 dù impact rỗng.
- Một check bị xóa có thể biến mất khỏi lựa chọn hiện tại. Nó vẫn cần được xem lại.
- Impact rỗng không có nghĩa là thay đổi chưa đăng ký không có tác động.

**Bước tiếp theo**

- Kiểm tra các claim bị ảnh hưởng bằng skill `formal-verification`.
- Ghi kết quả mới vào câu trả lời, bản ghi cải tiến hoặc ticket.
- Báo cáo tạm này khác với `evidence.json`. Đừng nhầm hai file.

**Đã thêm:** Không có. Tôi không thêm nội dung nào ngoài mục này.

**Đã bỏ qua, có thể ảnh hưởng quyết định:** Tôi chưa mở `tickets/README.md` (phần "formal evidence when solving"), skill `improve-harness` và `evidence.json`. Mã exit 2 và tham số `--model` lấy từ tài liệu và script. Tôi chỉ đối chiếu tham số `--baseline` và `--model` trong `registry.py`. Tôi không chạy lệnh nào.
