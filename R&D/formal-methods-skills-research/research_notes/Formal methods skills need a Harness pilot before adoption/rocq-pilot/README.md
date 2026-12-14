# Thử nghiệm Rocq với Permission Epoch

**Mục tiêu** là kiểm tra việc chọn và cập nhật đúng lệnh khi một task
có nhiều worker. [Bản Lean](../PermissionEpoch.lean) bắt đầu sau khi tìm
được một lệnh. Bản Rocq xét cả danh sách lệnh.

[Đặc tả](Specification.v) yêu cầu tồn tại một dòng thỏa mọi điều kiện.
[Thuật toán](Implementation.v) tìm dòng đầu tiên theo ID rồi kiểm tra bằng
các phép so sánh Boolean. [Chứng minh](Proofs.v) nối hai cách này bằng
`submit_correct` và `accepted_iff`. Tính duy nhất của ID là điều kiện
cho chiều đầy đủ. `unique_history` chứng minh điều kiện này được giữ sau
mọi chuỗi thao tác hữu hạn bắt đầu với danh sách rỗng.

| Định lý | Nội dung |
| --- | --- |
| R01 và R02 | Chỉ chấp nhận yêu cầu hợp lệ. Khi ID duy nhất, mọi yêu cầu hợp lệ đều được chấp nhận. |
| R03 và R04 | Từ chối giữ nguyên danh sách. Chấp nhận chỉ cập nhật lệnh đích. |
| R05 | Kết quả đã ghi không thể được nộp lại cho cùng ID. |
| R06 | Khi quyền giữ nguyên, hai lệnh khác ID cùng hợp lệ cho cùng kết quả cuối dù đổi thứ tự nộp. |
| R07 | Sau khi thu hồi rồi cấp lại cùng phạm vi, lệnh cũ bị từ chối kể cả khi yêu cầu khai epoch mới. |
| R08 | Mỗi bước giữ nguyên tính duy nhất của ID. |

## Chạy lại từ thư mục này trên Windows

Cần Docker Desktop chạy Linux amd64 và image đã lưu trong máy. Lệnh dưới
đây sao chép mã nguồn vào thư mục tạm riêng. Container không có mạng.
Xem [thông tin image](https://hub.docker.com/r/rocq/rocq-prover/) và
[hồ sơ thử nghiệm](../../../../../harness-improvements/1214-rocq-proofs.md)
để đối chiếu phiên bản. Kiểm tra nguồn trước khi thực thi.

```powershell
$stage = New-Item -ItemType Directory -Path (Join-Path $env:TEMP ([guid]::NewGuid().ToString()))
$files = 'Types.v','Specification.v','Implementation.v','Proofs.v','Extraction.v','adapter.ml','replay.py'
Copy-Item -LiteralPath $files -Destination $stage.FullName
Copy-Item -LiteralPath '../../../../../.agents/skills/tla-workflows/scripts/epoch.py' -Destination $stage.FullName
$image = 'rocq/rocq-prover@sha256:33926fb3757b2b560c3844157bd64173a26b6d338a256be1ae5eec8df2019025'
$commands = @'
rocq --version
ocamlc -version
rocq compile -q Types.v
rocq compile -q Specification.v
rocq compile -q Implementation.v
rocq compile -q Proofs.v
rocq check -silent -o Proofs
rocq compile -q Extraction.v
ocamlc -o replay receiver.mli receiver.ml adapter.ml
python3 -I replay.py epoch.py ./replay --log matches.jsonl
'@
docker run --rm --pull=never --network none --cap-drop ALL --mount "type=bind,src=$($stage.FullName),dst=/work" -w /work $image sh -ec ($commands.Replace("`r",""))
```

Kiểm tra 19 dòng `Closed under the global context` từ các định lý và bổ đề.
Phần tổng kết `rocq check` phải ghi `Axioms: <none>`. Lần chạy gốc với
Rocq 9.2.0 và OCaml 4.14.2 có 4.428 bước khớp nhau trên 101 chuỗi.
Có 2.916 thao tác được chấp nhận và 1.512 thao tác bị từ chối.

## Đọc kết quả

[Extraction.v](Extraction.v) trích xuất `step` và các phụ thuộc sang
OCaml. [Bộ chuyển đổi](adapter.ml) chỉ chuyển định dạng dữ liệu và gọi
hàm đã trích xuất. [Trình đối chiếu](replay.py) gọi `epoch.main` với
tham số CLI, mở lại SQLite để quan sát kết quả sau mỗi bước và dừng ở
sai khác đầu tiên. Mỗi dòng nhật ký chứa số chuỗi, số bước, lệnh và
kết quả. Kết quả gồm cờ chấp nhận, task, trạng thái, epoch, hành động,
đích và toàn bộ dòng lệnh theo thứ tự tạo.

Chuỗi 0 dựng lại 17 lần kiểm tra hoặc nộp từ thử nghiệm Lean cùng các
thao tác tạo lệnh và thay đổi quyền. Chuỗi 1–100 gồm 50 cặp đổi thứ tự
nộp. Mỗi cặp dùng chung dữ liệu sau bước hoán đổi. Mã số dương thay cho
nhãn, UUID và kết quả. Số 0 biểu diễn phạm vi hoặc kết quả còn trống.

Phạm vi gồm một task trên mỗi cơ sở dữ liệu, các bước tuần tự và nhãn
hợp lệ. Hai lệnh độc lập có thể đổi thứ tự trong mô hình. Tính nguyên
tử khi chạy đồng thời, giới hạn số nguyên, xác thực danh tính và tính
đúng đắn của công cụ trích xuất cần bằng chứng riêng.
