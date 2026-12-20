# Agent Desktop và Codex Computer Use trên Windows

Dùng [desktop-control](../../docs-harness/DESKTOP-CONTROL.md#codex-on-windows)
cho nhánh CLI. Chỉ chạy cả hai công cụ khi người dùng yêu cầu so sánh.
Mỗi công cụ tự thực hiện và xác minh kết quả của mình.

## Cách đo

1. Ghi phiên bản công cụ, phiên bản Windows, ứng dụng, ngôn ngữ, kích thước
   cửa sổ và phương thức tương tác trong ghi chú của lần đo. Dùng dữ liệu giả.
2. Mở một cửa sổ Calculator riêng ở chế độ Standard. Chạy thử một lượt
   cho mỗi công cụ. Tách thời gian khởi tạo khỏi thời gian thao tác.
3. Đo 7 + 5, 9 × 4 và 8 − 3. Mỗi lượt bấm C, số, phép toán, số, dấu bằng.
   Đọc kết quả trên màn hình. Kết quả mong đợi lần lượt là 12, 36 và 5.
   Dùng cùng cửa sổ, đặt lại trạng thái và luân phiên thứ tự hai công cụ.
   Khuyến nghị 10 cặp mỗi bài. Dùng cùng số thứ tự trial trong mỗi cặp.
   Đặt tên task khác nhau nếu đổi điều kiện đo.
4. Bắt đầu trước lần đọc giao diện đầu tiên. Dừng sau khi xác minh kết quả.
   Tính cả thời gian thử lại. CLI dùng snapshot và ref. Computer Use dùng
   cây truy cập hoặc ảnh nếu cây không khả dụng. Ghi riêng lỗi và cách đọc.
   Không chuyển công cụ giữa lượt. Dừng khi bị từ chối quyền.
5. Có thể đo thêm Brave với Wikipedia tiếng Việt. Bắt đầu với một tab
   Wikipedia, mở thêm một tab, kiểm tra URL, tiêu đề và số tab tăng một.
   Ghi focus thành bài riêng. Chỉ đóng tab thử nghiệm sau khi xác minh.
6. Sao chép [runs.csv](runs.csv) thành tệp mới. Ghi mỗi lượt một dòng.
   Dùng tool `agent-desktop` hoặc `codex-computer-use`. Dùng status `ok` khi xác minh
   đúng, `wrong` khi sai, `error` khi không hoàn tất. Ghi lỗi kể cả khi
   không đo được thời gian. Chỉ lưu giá trị đã loại thông tin riêng tư.
7. Để trống số token nếu không có số đo từ host. Ghi riêng token văn bản
   và token ảnh của đầu ra công cụ. Số ảnh không quy đổi trực tiếp ra token.
   Không lưu ảnh màn hình, dữ liệu clipboard hay snapshot thô.

## Đo thời gian trong phiên

Chuẩn bị công cụ và xác định cửa sổ trước khi bấm giờ. Với CLI, đặt
toàn bộ thao tác của một lượt trong cùng tiến trình PowerShell.

```powershell
$timer = [Diagnostics.Stopwatch]::StartNew()
# Đọc snapshot, thao tác và xác minh tại đây.
$timer.Stop()
$timer.ElapsedMilliseconds
```

Với Computer Use, dùng cùng đồng hồ cho cả lượt trong phiên JavaScript.

```js
const started = Date.now()
// Đọc giao diện, thao tác và xác minh tại đây.
nodeRepl.write(Date.now() - started)
```

Nếu chỉ xác minh được bằng ảnh, dừng đồng hồ khi nhận ảnh cuối.
Ghi kết quả sau khi đọc ảnh. Không cộng thời gian soạn câu trả lời.

## Tổng hợp

Từ thư mục này chạy `python -I summarize.py calculator-pilot.csv` hoặc
thay tên CSV bằng tệp vừa đo. Script chỉ đọc CSV, không điều khiển máy.
Tỷ lệ đúng dùng mọi lượt đã ghi. Thời gian dùng các lượt đúng.
Chỉ so sánh theo cặp khi hai công cụ có cùng nhiệm vụ và trial.

## Dữ liệu thử nghiệm ban đầu

[Calculator pilot](calculator-pilot.csv) lưu lại các lượt có kết quả từ
phiên 2026-12-20. Agent Desktop 1.3.1 đọc 6 snapshot mỗi lượt và dùng
thư mục trạng thái tạm sau lỗi DACL. Computer Use dùng 2 ảnh và một lần
đọc cây truy cập thất bại mỗi lượt. Một đợt chạy theo nhóm bị gián đoạn
không có dữ liệu từng lượt. Hai công cụ chạy theo nhóm riêng, không xen kẽ.

Có 9 lượt CLI và 3 lượt Computer Use. Trung bình lần lượt là 2,68 giây
và 9,95 giây. Cả 12 lượt có số đo đều đúng. Các cặp trong báo cáo cũ
chỉ ghép theo số thứ tự, không phải thí nghiệm đối chứng xen kẽ.
Mẫu nhỏ, lịch sử phép tính tăng dần
và cách quan sát khác nhau. Không suy rộng sang ứng dụng khác. Ước lượng
13 và 32 token trước đây chỉ áp dụng cho dòng tóm tắt văn bản, chưa gồm
ảnh, lệnh hay chi phí phiên. Tổng token thực tế chưa xác định.
