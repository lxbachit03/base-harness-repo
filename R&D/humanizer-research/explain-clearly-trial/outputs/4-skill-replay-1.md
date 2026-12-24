# Mục "Compare an improvement" nói gì

**Ý chính:** Khi bạn sửa một thứ mà kiểm tra hình thức (formal check) đã đăng ký phụ thuộc vào, mục này cho bạn cách biết sửa đó ảnh hưởng đến kiểm tra nào. Cách làm: chụp báo cáo trước khi sửa, sửa, rồi so sánh với báo cáo đó.

Kiểm tra hình thức là một phép chứng minh về một tính chất của quy tắc, thuật toán hoặc mô hình. Các kiểm tra này được đăng ký trong `registry.json`, cùng với các file đầu vào của chúng.

## Khi nào dùng

Dùng mục này khi một trong các trường hợp sau đúng:

- Bạn sửa code trực tiếp.
- Bạn làm một cải tiến Harness mà User đã cho phép. Theo quy tắc 0822, cải tiến Harness đi qua skill `improve-harness`.
- Bạn giải một ticket có ảnh hưởng đến claim hoặc input hình thức. Cách làm chi tiết nằm trong `tickets/README.md`, mục này tôi chưa mở.

Nếu sửa không chạm đến claim hoặc input nào đã đăng ký, không cần dùng mục này.

## Quy trình 3 bước

**Bước 1: Chụp báo cáo trước khi sửa.**

Chạy checker và lưu toàn bộ kết quả JSON ra ngoài repository. File này gọi là baseline (mốc so sánh).

```powershell
$checker = '.agents/skills/formal-verification/scripts/registry.py'
$before = Join-Path ([IO.Path]::GetTempPath()) ("registry-" + [guid]::NewGuid() + ".json")
python -I $checker --json | Set-Content -LiteralPath $before -Encoding utf8
```

- Chạy lệnh từ thư mục gốc của repository.
- Lưu cả các sửa chưa commit đang có sẵn. Đừng chỉ dựa vào HEAD. Nếu không, thay đổi cũ có thể bị tính nhầm là của bạn.
- Mỗi lần sửa hoặc mỗi ticket cần một baseline riêng.
- Giữ file này đến lần so sánh cuối.

**Bước 2: Sửa.**

**Bước 3: So sánh.**

```powershell
python -I $checker --baseline $before
```

- Dùng cùng bộ lọc `--model` như lúc chụp baseline.
- Thêm `--json` để xem phần `impact`.

Mã thoát có ba giá trị:

- 0: mọi kiểm tra còn CURRENT, nghĩa là khớp với đầu vào hiện tại.
- 1: có kiểm tra STALE, nghĩa là đầu vào đã đổi. Xem lại các file đã đổi, rồi chạy lại kiểm tra liên quan.
- 2: INCONCLUSIVE, nghĩa là không kết luận được. Nguyên nhân có thể là thiếu snapshot, catalog lỗi, model không rõ, hoặc baseline thiếu, hỏng, hoặc khác bộ lọc. Không được nói là đã đạt.

Nếu có nhiều giá trị cùng lúc, lấy giá trị cao nhất.

## Đọc kết quả

- **Impact** liệt kê các kiểm tra được thêm, xóa hoặc đổi. Nó cũng liệt kê các kiểm tra phụ thuộc, theo thứ tự tiên quyết. Đối chiếu đường dẫn trong impact với diff của bạn.
- **Mã thoát** mô tả trạng thái của toàn bộ, không chỉ phần bạn sửa. Một kiểm tra không liên quan đang cũ vẫn làm mã thoát bằng 1, dù impact rỗng.
- Impact rỗng không có nghĩa là sửa không ảnh hưởng gì. Nó chỉ nói về các kiểm tra đã đăng ký. File chưa đăng ký không được tính.
- Một kiểm tra bị xóa có thể biến mất khỏi danh sách hiện tại. Bạn vẫn phải xem lại nó.
- Nếu bạn sửa lần hai vào một file Lean đã cũ, file đó vẫn ảnh hưởng đến Lean và replay.

## Bước 4: Kiểm tra các claim bị ảnh hưởng

Với mỗi claim bị ảnh hưởng, dùng skill `formal-verification` để kiểm tra lại. Ghi kết quả mới vào câu trả lời, bản ghi cải tiến hoặc ticket. File baseline tạm không thay thế `evidence.json`.

## Nếu không so sánh được

Kiểm tra trạng thái hiện tại riêng. Sau đó dùng diff của bạn để tìm các claim bị ảnh hưởng.

---

Đã thêm: ý nghĩa của "cải tiến Harness được phép", lấy từ `harness-constraints/0822-user-authority-operation-gate.md`.
Đã bỏ qua: cấu trúc JSON chi tiết của `impact`, phần ticket trong `tickets/README.md`, và mục "Harness status".
