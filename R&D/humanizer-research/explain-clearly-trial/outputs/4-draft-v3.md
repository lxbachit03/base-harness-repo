**Ý chính:** Trước khi sửa thứ gì mà các bằng chứng kiểm chứng hình thức (formal verification) đang dựa vào, bạn chụp lại "ảnh" tình trạng hiện tại. Sau khi sửa, bạn so với ảnh đó để biết chính xác sửa đổi của mình làm kiểm tra nào bị ảnh hưởng. Mục này chỉ hướng dẫn cách chụp ảnh và cách so sánh.

**Vì sao cần.** Registry lưu kết quả của từng kiểm tra (check), kèm các file đầu vào mà kết quả đó dựa trên. Sửa một file đầu vào thì kết quả cũ không còn dùng lại được (trạng thái `STALE`). Nhưng nếu chỉ so với commit HEAD, bạn có thể đổ nhầm cho sửa đổi của mình những thay đổi dở dang có từ trước. Vì vậy ảnh phải chụp từ working tree hiện tại, gồm cả các sửa đổi local chưa commit.

**Khi nào áp dụng.** Khi bạn sửa code trực tiếp, hoặc làm một cải tiến Harness đã được cho phép, hoặc giải một ticket, và thay đổi đó đụng tới claim hay đầu vào của formal verification. Với thay đổi nhỏ không liên quan thì không cần (bảng ở đầu README nói vậy).

**Làm thế nào (PowerShell, chạy từ thư mục gốc repo):**

1. Trước khi sửa, lưu báo cáo đầy đủ ra file tạm ngoài repo:
   - `python -I $checker --json | Set-Content -LiteralPath $before -Encoding utf8`
   - Trong đó `$checker` là `.agents/skills/formal-verification/scripts/registry.py`, còn `$before` là một đường dẫn file JSON tạm do lệnh đầu tạo ra.
   - Mỗi can thiệp hoặc mỗi ticket dùng một baseline riêng.
2. Mở xem baseline trước khi sửa. Giữ file này cho tới lần so sánh cuối cùng.
3. Sau khi sửa, chạy `python -I $checker --baseline $before`. Thêm `--json` nếu muốn xem bản đồ `impact` (ảnh hưởng) dạng máy đọc.

**Điều kiện để so sánh có nghĩa:**
- Hai lệnh phải dùng cùng bộ lọc model. Nên chạy toàn bộ catalog, vì rule và runner dùng chung có thể ảnh hưởng nhiều model.
- Baseline phải do đúng phiên bản checker này sinh ra. Baseline thiếu, hỏng hoặc lọc khác đi thì lệnh trả exit 2.
- Mỗi checkout cần baseline riêng, và cần chụp lại sau khi migrate. Checksum của file tạm gắn nó với checkout và vị trí đó.
- Nếu không so sánh được, hãy xem từng dòng trạng thái hiện tại và dùng diff gốc để tự xác định claim nào bị ảnh hưởng.

**Đọc kết quả thế nào:**
- **Impact:** liệt kê check được thêm, bị xóa hoặc thay đổi, kể cả các check phụ thuộc (theo thứ tự tiên quyết). Hãy đối chiếu các đường dẫn đó với diff của bạn. Ví dụ của README: sửa thêm lần nữa một file Lean vốn đã stale vẫn tính là ảnh hưởng tới Lean và replay.
- **Freshness và exit code:** vẫn mô tả toàn bộ phần đang chọn, không chỉ phần bạn sửa. Một check stale không liên quan có thể cho exit 1 trong khi impact trống. Check bị xóa có thể biến mất khỏi danh sách hiện tại nhưng vẫn cần xem lại.
- **Bước tiếp theo:** với các claim bị ảnh hưởng, dùng skill `formal-verification` để kiểm lại. Impact trống không có nghĩa là mọi thứ ổn: nó không nói gì về các thay đổi chưa đăng ký trong registry. Kết quả mới ghi trong câu trả lời, bản ghi cải tiến hoặc ticket, không ghi vào `evidence.json`. Báo cáo tạm này tách biệt với `evidence.json`.

Mình giữ nguyên mọi lệnh và tên file như trong README. Mình không giải thích các mục khác của README (consumer setup, đăng ký check, status), và chưa mở các file mà mục này dẫn tới (skill `improve-harness`, phần formal evidence của ticket).
