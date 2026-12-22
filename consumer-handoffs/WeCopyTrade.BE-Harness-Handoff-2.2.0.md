# WeCopyTrade.BE · Bàn giao nâng cấp Harness lên 2.2.0

**Ngày 22/12/2026.** Base đã [phát hành 2.2.0](https://github.com/lxbachit03/base-harness-repo/tree/2.2.0).
Consumer vẫn dùng `d3b6c60`. Phiên này chỉ xem trước đồng bộ ở repo thật
bằng lệnh chỉ đọc. Chưa áp dụng thay đổi hay thử trên bản sao WeCopyTrade.BE.
Lần thử nâng cấp 2.1.0 → 2.2.0 dùng một Consumer giả lập riêng.

[Prompt dùng ở Consumer](WeCopyTrade.BE-Harness-Prompt-2.2.0.md) · [Ghi chú phát hành](https://github.com/lxbachit03/base-harness-repo/blob/2.2.0/CHANGELOG.md) · [Quy trình đồng bộ đúng phiên bản](https://github.com/lxbachit03/base-harness-repo/blob/2.2.0/.agents/skills/harness-retro/LOOP.md)

## 1. Xác nhận mốc

| Đối tượng | Giá trị khi xem trước |
| --- | --- |
| Base | `E:\personal\base-harness-repo` |
| Consumer | `E:\lfglobaltech\harness-v8\WeCopyTrade.BE` |
| Mốc Base đang cài | `d3b6c60dc7057843823c2c41a0b05b14c8dd080e` |
| Đối tượng annotated tag 2.2.0 | `4b67b70eff38fbc846bf86bf951155a6dab72911` |
| **Commit đích để ghi vào `docs-harness/.base-revision`** | **`d30fb3ec88c02c4266cc6bf9663be61515dbfe6e`** |
| Nhánh ứng dụng lúc xem trước | `hotfix/zerone`, HEAD `3bf4dff64cf62f4bfbf46525e3598af24ec405ec` |

Nâng trực tiếp từ mốc đã cài. Phiên bản 2.1.0 chỉ là mốc so sánh của Base.
Không cần cài trung gian. Giữ nhánh ứng dụng hiện tại. Đọc lại trạng thái
ngay trước khi thao tác. Nếu mốc đã bằng đích, chỉ xác minh bản cài.
Nếu phát hiện mốc khác, lập lại kế hoạch theo mốc thực tế.

## 2. Kết quả chỉ đọc

| Phạm vi | Tổng | Chép | Gộp | Giữ nguyên | Xung đột |
| --- | ---: | ---: | ---: | ---: | ---: |
| Thay đổi giữa hai commit | 166 | 158 | 2 | 5 | 1 |
| Danh mục bản đích | 814 | 158 | 2 | 653 | 1 |

Cả hai kế hoạch trả mã 1 do cùng một xung đột và chọn cùng 161 đường dẫn.
Có 62 tệp chép ở mỗi cây skill và 34 tệp chép trong `docs-harness/`.
Trong 158 tệp chép có 98 tệp mới và 60 tệp đã có. Thêm hai tệp gộp,
một tệp xung đột và tệp mốc, cần sao lưu **64 tệp hiện hữu** nếu áp dụng
đủ phạm vi. Lưu thêm danh sách 98 tệp chưa tồn tại để phục hồi.
Cả 162 đích gồm mốc đều được Git bỏ qua tại thời điểm kiểm tra.

| Tệp cần xem kỹ | Cách bảo toàn nội dung Consumer |
| --- | --- |
| `docs-harness/INDEX.md` | Gộp ba phía. Giữ nguyên cây ticket, route và mục kế hoạch của dự án. Nhận phần tra cứu mới và thêm `runtime-verification/` đúng một lần. Giữ hai vùng `local/` ngoài cây. |
| `docs-harness/claude-instructions/research-subagents.md` | Gộp ba phía. Giữ nguyên `- [ ] Code Mode worker on` đang tắt. Nhận liên kết xử lý lỗi tìm kiếm và liên kết về hướng dẫn Claude. |
| `docs-harness/tickets/README.md` | Xung đột. Lấy bản Consumer làm gốc. Chèn duy nhất phần `## Runtime evidence when solving` của tag ngay trước `## Automated ticket checks`. Nếu thiếu, thêm `[Harness Index](../INDEX.md)` ở cuối. Giữ nguyên hướng dẫn riêng và các mục còn lại. |

Đây là phương án gộp cần xem diff trước khi ghi. Không dùng nguyên tệp
Base thay cho ba tệp trên. Giữ kiểu xuống dòng của các tệp hiện hữu.
Không nhập #219 đang dở ở Base. Đọc nguồn từ tag đã xác minh.

## 3. Lập lại bản xem trước

Tại gốc Consumer, hoàn thành `AGENTS.md` và Session retrieval trước.
Khối PowerShell này cần Python 3.9+ và Git. Nó xuất hai revision **Base**
ra vùng tạm, kiểm tra Git và lưu hai kế hoạch cùng mã băm đầu vào.
Nó không chạy ứng dụng, sao chép Consumer hoặc ghi vào hai repo.
Giữ thư mục tạm riêng tư. Nếu có sai khác, xem xét nguyên nhân trước khi ghi.

~~~powershell
@'
from pathlib import Path
import hashlib, io, json, subprocess, sys, tempfile, zipfile

base = Path(r"E:\personal\base-harness-repo")
repo = Path(r"E:\lfglobaltech\harness-v8\WeCopyTrade.BE")
old = "d3b6c60dc7057843823c2c41a0b05b14c8dd080e"
target = "d30fb3ec88c02c4266cc6bf9663be61515dbfe6e"
tag = "4b67b70eff38fbc846bf86bf951155a6dab72911"
stamp = "docs-harness/.base-revision"
roots = ["AGENTS.md", "docs-harness", ".agents/skills", ".claude/skills"]

def git(root, *args, data=None):
    return subprocess.run(["git", "--no-optional-locks", "-C", str(root), *args],
                          input=data, stdout=subprocess.PIPE, check=True).stdout

def names(*args):
    return sorted(x.decode() for x in git(base, *args).split(b"\0") if x)

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None

def checked(ok, reason):
    if not ok:
        raise SystemExit(reason)

checked(Path.cwd().resolve() == repo.resolve(), "Run from Consumer root")
checked(git(base, "rev-parse", "refs/tags/2.2.0").decode().strip() == tag, "Tag changed")
checked(git(base, "rev-parse", "refs/tags/2.2.0^{}").decode().strip() == target, "Wrong target")
checked((repo / stamp).read_text(encoding="utf-8-sig").strip() == old, "Recheck installed revision")
work = Path(tempfile.mkdtemp(prefix="wct220-")).resolve()
checked(all(x.resolve() not in work.parents for x in (repo, base)), "Choose external scratch")
print("Private scratch", work)
for label, ref in (("old", old), ("release", target)):
    out = work / label
    out.mkdir()
    buf = git(base, "-c", "core.autocrlf=true", "archive", "--format=zip", ref)
    with zipfile.ZipFile(io.BytesIO(buf)) as package:
        for f in package.infolist():
            checked((out / f.filename).resolve().is_relative_to(out)
                    and ((f.external_attr >> 16) & 0o170000) != 0o120000, "Unsafe archive")
        package.extractall(out)

source = work / "release"
guard = source / ".agents/skills/harness-retro/scripts/sync_guard.py"
def plan(label, paths):
    listing = work / (label + ".txt")
    listing.write_bytes(("\n".join(paths) + "\n").encode())
    p = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", str(guard),
                        str(repo), "--plan", str(source), "--baseline-dir", str(work / "old"),
                        "--list", str(listing), "--json"], stdout=subprocess.PIPE)
    checked(p.returncode in (0, 1), "Plan incomplete")
    (work / (label + ".json")).write_bytes(p.stdout)
    d = json.loads(p.stdout)
    print(label, len(paths), d["counts"], "backup flags", d["backup_count"])
    return sorted((r["path"], r["action"]) for r in d["items"] if r["action"] != "skip")

delta = plan("delta", names("diff", "--no-renames", "--name-only", "-z", old, target, "--", *roots))
full = plan("full", names("ls-tree", "-rz", "--name-only", target, "--", *roots))
checked(delta == full and len(full) == 161, "Review changed scope")
rows = [(n, a, sha(repo / n), sha(source / n)) for n, a in full]
manifest = json.dumps(rows, ensure_ascii=False, separators=(",", ":")).encode()
(work / "inputs.json").write_bytes(manifest)
digest = hashlib.sha256(manifest).hexdigest()
print("Input SHA-256", digest)
checked(digest == "9d8de6a02f32a1b579fe4bf7cb9c8dea5ced22c7ed8736dbcda4ca7fae49ca11",
        "Inputs changed. Review before writing.")
paths = [n for n, a in full] + [stamp]
data = b"".join(n.encode() + b"\0" for n in paths)
checked(not git(repo, "ls-files", "-z", "--", *paths), "Tracked destination")
ignored = git(repo, "check-ignore", "-z", "--stdin", data=data)
checked(set(ignored.split(b"\0")) == set(data.split(b"\0")), "Review Git visibility")
print("Preview only. No Consumer writes.")
'@ | python -I -B -X utf8 -
if ($LASTEXITCODE -ne 0) { throw 'Review the preview before proceeding.' }
~~~

Mã SHA-256 tổng hợp tính trên tên tệp, hành động, hash đầu vào Consumer
và hash nguồn Base của cả 161 đường dẫn. Mã này xác minh đầu vào.
Cần kiểm tra riêng nội dung sau gộp. Mã 1 của Sync Guard cho biết có
xung đột chờ duyệt. Mã 2 cho biết kế hoạch chưa đủ dữ liệu.

## 4. Áp dụng khi người dùng giao việc ở Consumer

1. Đọc `release/.agents/skills/harness-retro/LOOP.md` trong vùng tạm.
   Lưu trạng thái Git, nhánh, HEAD, các thay đổi đang làm và hash từng
   tệp Harness, kể cả dữ liệu ẩn. Chạy checker từ bản đích với
   `--root <Consumer> --json` để lấy mốc trước sửa. Lưu riêng các mục
   cần rà soát theo nhóm, đường dẫn và nội dung. Kiểm kê các ticket thật.
2. Chuẩn bị danh sách đầu ra trong vùng tạm. Chỉ dùng các tệp chép của
   bản đích và ba bản gộp ở mục 2. Đối chiếu diff, xác nhận không đổi
   nội dung riêng, kiểm tra từng tệp ngoài phạm vi. Lưu hash trước và
   sau dự kiến. Dùng công cụ sao lưu của Base hoặc cách tương đương có
   SHA-256, bản sao riêng và `RESTORE.md` trước khi ghi.
3. Kiểm tra lại đầu vào và mốc ngay trước khi áp dụng. Nếu có thay đổi
   xen giữa, dừng phần bị ảnh hưởng. Giữ mọi tệp `skip`. Không ghi đè
   cả thư mục. Giữ hai cây skill đồng nhất. Giữ nguyên `AGENTS.md`,
   thiết lập host, công tắc, ticket, DoD, quyết định, tệp đính kèm và
   dữ liệu dự án. Hai README danh sách ticket ở active và completed
   nằm trong danh sách chép. Không thay đổi ticket con.
4. Bảo toàn toàn bộ `docs-harness/plans/active/` và
   `docs-harness/plans/completed/`, kể cả README. Giữ nguyên mọi dữ
   liệu kiểm chứng cá nhân, kể cả `.gitignore` ẩn. Không tạo Registry,
   sao chép pilot, khởi tạo kho runtime hoặc đưa `.gitattributes` của
   Base vào dự án. Hai thư mục cá nhân `local/` chưa có khi xem trước.
   Cần kiểm tra lại nếu trạng thái đã đổi.

## 5. Nghiệm thu và phục hồi

Đặt `$work` bằng đường dẫn in sau `Private scratch`. Chạy các kiểm tra
sau từ Consumer **trước khi ghi mốc mới**. Lưu từng kết quả và mã thoát.

~~~powershell
$guard = Join-Path $work 'release/.agents/skills/harness-retro/scripts/sync_guard.py'
$check = '.agents/skills/harness-check/scripts/harness_check.py'
python -I -B -X utf8 $guard . --before (Join-Path $work 'full.json')
if ($LASTEXITCODE -ne 0) { throw 'Check protected paths before accepting.' }
python -I -B -X utf8 $check --quick --session --model gpt-6 --intent coding
$sessionCode = $LASTEXITCODE
python -I -B -X utf8 $check --json | Out-File -Encoding utf8 -LiteralPath (Join-Path $work 'after.json')
$fullCode = $LASTEXITCODE
~~~

- Chạy thêm danh sách đọc với model và host thực dùng. Đối chiếu checker
  2.2.0 trước và sau theo từng mục. Yêu cầu không có lỗi mới, không mất
  tùy chỉnh, không mất ticket, không thay đổi trạng thái ứng dụng hay Git.
  Điều tra mọi mã 2. Nếu còn mã 1, nêu rõ các sai lệch cũ và đối chiếu
  từng mục trước khi kết luận. Không tự sửa lịch sử để lấy kết quả sạch.
- Kiểm tra hai cây tại đích với 41 skill và 348 tệp chung mỗi bên.
  Xác nhận `--before` trả 0 và kiểm tra các hash ngoài phạm vi.
  Nếu đã cài Registry, chạy thêm `--formal`. Khi thiếu bằng chứng, ghi rõ
  phần chưa kiểm chứng. Không suy ra nghiệp vụ C# đã đạt từ kết quả Harness.
- Chỉ sau khi đạt tiêu chí và có quyền áp dụng, ghi **commit đích** ở
  mục 1 vào `docs-harness/.base-revision`. Đọc lại. Lập lại kế hoạch
  bằng thư mục `release` làm cả nguồn và `--baseline-dir`, dùng danh sách
  `full.txt`. Kiểm tra không còn đề nghị ghi hoặc xung đột chưa xử lý.
  Khối mục 3 dành cho mốc cũ nên sẽ dừng khi mốc đã đổi.
- Nếu cần khôi phục, chỉ hoàn tác tệp đã được phiên này ghi khi hash
  hiện tại còn khớp đầu ra của phiên. Khôi phục mốc và tệp đã có từ bản
  sao. Chỉ loại bỏ đúng tệp mới của phiên, giữ mọi chỉnh sửa xen giữa.
  Kiểm tra lại hash trước sửa và Git. Báo vị trí sao lưu, kết quả,
  khác biệt còn lại và mốc thực tế.

Bản xem trước không cấp quyền ghi. Dùng [prompt đúng phiên bản](WeCopyTrade.BE-Harness-Prompt-2.2.0.md)
khi chuyển sang phiên Consumer.
