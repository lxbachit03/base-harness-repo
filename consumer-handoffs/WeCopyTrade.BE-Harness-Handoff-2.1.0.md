# WeCopyTrade.BE · Nâng cấp Harness lên 2.1.0

**Bàn giao ngày 20/12/2026.** Base đã phát hành [tag 2.1.0](https://github.com/lxbachit03/base-harness-repo/tree/2.1.0). Đã thử nâng cấp và khôi phục trên bản sao. **WeCopyTrade.BE thật vẫn ở `d3b6c60`.** Tài liệu này chỉ ghi nhận kết quả và hướng dẫn. Chỉ ghi vào Consumer khi người dùng giao việc trong phiên Consumer.

[Prompt để dùng trong phiên Consumer](WeCopyTrade.BE-Harness-Prompt-2.1.0.md) · [Ghi chú phát hành](https://github.com/lxbachit03/base-harness-repo/blob/2.1.0/CHANGELOG.md)

| Mốc | Giá trị đã kiểm tra |
| --- | --- |
| Base cục bộ | `E:\personal\base-harness-repo` |
| Consumer | `E:\lfglobaltech\harness-v8\WeCopyTrade.BE` |
| Mốc đã cài trong `docs-harness/.base-revision` | `d3b6c60dc7057843823c2c41a0b05b14c8dd080e` |
| Tag có chú thích | `2.1.0` · đối tượng `dbac0114990aa85c4fe8732b1e934a914ac1ef76` |
| Commit đích để ghi vào tệp mốc | `c5ce828a635c01a391a757cd1195d891a3a4c07a` |

Mốc ứng dụng lúc thử là `b6efe1e` trên `feat/94871-localize-emails-TS`. Ghi nhận lại HEAD ứng dụng ngay trước khi làm. Phiên bản Harness có vòng đời riêng. Dùng SHA của commit đích cho tệp mốc, kể cả khi `main` đã đi tiếp.

## 1. Kết quả và quyết định nâng cấp

Consumer đã có #202. Bản này bổ sung #203–#211 về truy xuất theo nhiệm vụ, persona, kiểm tra liên kết hai chiều, hướng dẫn riêng theo model và tài liệu. Nên cập nhật cả hướng dẫn lẫn công cụ trong cùng lần nâng cấp. Chỉ thay checker sẽ làm lộ 35 liên kết còn thiếu ở bản cài cũ.

| Kế hoạch trước nâng cấp | Chép | Gộp tự động | Bỏ qua | Xung đột |
| --- | ---: | ---: | ---: | ---: |
| Từ mốc đã cài | 49 | 1 | 19 | 1 |
| Cả 718 đường dẫn của Base | 49 | 1 | 667 | 1 |

Hai kế hoạch trả exit 1 và chọn cùng 51 tệp hiện hữu. Cần duyệt đúng xung đột đã thử. Có 33 tệp chép trong `docs-harness/`, 8 trong mỗi cây skill. Bộ lập kế hoạch đếm 50 tệp cần sao lưu. Thêm tệp xung đột và tệp mốc thành **52 tệp**. Không cần thêm hoặc xóa tệp tại Consumer.

| Tệp gộp | SHA-256 đầu vào | SHA-256 dự kiến |
| --- | --- | --- |
| `docs-harness/INDEX.md` | `61e8c476c901023953c76c1bbd095c4396a5026134f9a3d1fe7cf5f169dfed75` | `b45b0edfb6b86571a3063e80fccb42f6e11e8650260564ec3338202ce9c06a94` |
| `docs-harness/tickets/README.md` | `99b1f5d9f053f71f97303e501e79caf258c8fa4c630d2fb1450d44c6bf789c58` | `6b32dc8cf3b55313096d0177d289d79b89307a19575c5a6d14e8f85020501080` |

- Giữ nguyên khối **Folder Tree** của INDEX. Các phần khác theo tag. Kết quả phải khớp với bản gộp ba bên của công cụ.
- Giữ nguyên từng byte hiện có của tài liệu ticket. Chỉ nối một dòng trống và `[Harness Index](../INDEX.md)` ở cuối theo kiểu xuống dòng cũ.
- Bản sao gồm **2.304 tệp** với Git riêng. Sau khi ghi mốc, 52 tệp thay đổi và 2.252 tệp giữ nguyên. Trong 1.602 tệp thuộc hai cây ticket, chỉ hai README cấp danh sách active và completed được phép đổi. Giữ nguyên toàn bộ 1.600 tệp còn lại. Đã khôi phục đủ 2.304 mã băm ban đầu.
- Checker cũ trên bản cài cũ đạt. Cùng checker 2.1.0 trước và sau nâng cấp cho kết quả từ 35 lỗi `guide-routes` xuống 0, không có lỗi mới. Sau nâng cấp, kiểm tra đầy đủ đạt 17 OK, 8 thông tin, 0 sai lệch, 0 lỗi. Có 48 trang hướng dẫn, 262 thư mục, hai cây skill trùng 39 skill và 300 tệp mỗi bên.
- Giữ nguyên hồ sơ 52 ticket (38 đang mở trong active, 14 trong completed), DoD và 3 cặp PRD. Cả `--ticket` và `--prd` đạt trên #93996, #94296, #94297. Đã kiểm tra danh sách đọc của GPT-6, Claude Code với coding và Claude trên Antigravity với PRD bằng CLI.
- **Registry cá nhân chưa được khởi tạo.** Trước và sau, `--formal` riêng trả exit 2, `INCONCLUSIVE: No personal registry in docs-harness/formal-verification/local/`. Không coi đây là bằng chứng PASS. Giữ nguyên hai tệp dữ liệu đã có cạnh README và mọi kho cá nhân. Nếu trạng thái thay đổi, kiểm tra lại trước khi nâng cấp.
- Bản sao chỉ chứa Harness, không có source C#, lịch sử nhánh hay Git index ứng dụng. 851 liên kết ngoài Harness thiếu đích trong bản sao. Đối chiếu ở nhánh thật trước và sau, không tự sửa. Không kiểm thử nghiệp vụ C# hay chạy phiên Claude, Antigravity thực.

## 2. Chuẩn bị bản đề xuất

Làm việc từ Consumer bằng PowerShell 7, Git và Python 3.9 trở lên. Đọc `AGENTS.md`, hoàn thành Session retrieval và kiểm tra quyền. Đọc `.agents/skills/harness-retro/LOOP.md` tại đúng tag, nhất là mục Preview a sync và Sync to the consumer. Dùng cùng phiên PowerShell cho các khối dưới.

Ghi nhận tại chỗ SHA của HEAD, nhánh, trạng thái `git --no-optional-locks status --porcelain -uall`, SHA-256 Git index và từng tệp đang sửa hoặc chưa theo dõi. Kiểm kê SHA-256 theo đường dẫn của mọi tệp trong `docs-harness/`, `.agents/`, `.claude/`, `AGENTS.md`, `CLAUDE.md` và `formal-verification/` nếu có, kể cả tệp ẩn và bị ignore. Không đi qua liên kết hay junction. Lưu riêng tư ngoài hai repo.

Khối sau chỉ ghi vào thư mục tạm. Nó xác minh tag và mốc, so sánh hai kế hoạch, kiểm tra Git bỏ qua 52 đích, chuẩn bị hai bản gộp và 49 bản chép giữ kiểu xuống dòng. Nó kiểm tra SHA-256 của toàn bộ danh sách đường dẫn cùng mã băm từng tệp trước khi xuất `manifest.json`. Nếu có lỗi, dừng và xem xét lại dữ liệu mới. Không nới điều kiện để bỏ qua sai lệch.

~~~powershell
$ErrorActionPreference = 'Stop'
$OutputEncoding = [Console]::OutputEncoding = [Text.UTF8Encoding]::new($false)
$source = 'E:\personal\base-harness-repo'
$consumer = 'E:\lfglobaltech\harness-v8\WeCopyTrade.BE'
$old = 'd3b6c60dc7057843823c2c41a0b05b14c8dd080e'
$target = 'c5ce828a635c01a391a757cd1195d891a3a4c07a'
$tag = 'dbac0114990aa85c4fe8732b1e934a914ac1ef76'
$marker = Join-Path $consumer 'docs-harness/.base-revision'
$prior = (Get-Content -LiteralPath $marker -Raw -Encoding utf8).Trim()
if ($prior -eq $target) { throw 'Already at target. Verify the existing installation.' }
if ($prior -ne $old) { throw 'Baseline changed. Review before continuing.' }
$scratch = Join-Path ([IO.Path]::GetTempPath()) ('wct210-' + [guid]::NewGuid().ToString('N'))
$null = New-Item -ItemType Directory -Path $scratch
$base = Join-Path $scratch 'base'
$payload = Join-Path $scratch 'payload'
$guard = Join-Path $base '.agents/skills/harness-retro/scripts/sync_guard.py'
$checker = Join-Path $base '.agents/skills/harness-check/scripts/harness_check.py'
$installed = Join-Path $consumer '.agents/skills/harness-check/scripts/harness_check.py'
$before = Join-Path $scratch 'all.json'
$inventory = Join-Path $scratch 'inventory.txt'
git clone --quiet --no-local --no-checkout --no-recurse-submodules -- $source $base
if ($LASTEXITCODE) { throw 'Clone failed' }
git -C $base checkout --quiet --detach refs/tags/2.1.0
if ($LASTEXITCODE -or (git -C $base rev-parse HEAD) -ne $target -or
    (git -C $base rev-parse refs/tags/2.1.0) -ne $tag -or
    (git -C $base status --porcelain -uall)) { throw 'Unexpected tag, commit or checkout' }
git -C $base merge-base --is-ancestor $old $target
if ($LASTEXITCODE) { throw 'Wrong baseline' }
Write-Output $scratch

@'
from pathlib import Path
from hashlib import sha256
import json, runpy, subprocess, sys

base, consumer, scratch = (Path(a).resolve(strict=True) for a in sys.argv[1:])
old = 'd3b6c60dc7057843823c2c41a0b05b14c8dd080e'
guard = '.agents/skills/harness-retro/scripts/sync_guard.py'
idx, tix = 'docs-harness/INDEX.md', 'docs-harness/tickets/README.md'
marker = 'docs-harness/.base-revision'

def git(root, *args, data=None):
    return subprocess.check_output(['git', '--no-optional-locks', '-C', str(root), *args], input=data)

def plan(label, *args):
    cmd = [sys.executable, '-I', '-B', str(base/guard), str(consumer), '--plan', str(base), '--json', *args]
    p = subprocess.run(cmd, stdout=subprocess.PIPE)
    if p.returncode not in (0, 1):
        raise SystemExit('Incomplete plan')
    (scratch/label).write_bytes(p.stdout)
    result = json.loads(p.stdout)
    print(label, result['counts'], 'backup', result['backup_count'])
    return result

def changes(report):
    return {r['path']:r['action'] for r in report['items'] if r['action'] != 'skip'}

def digest(data):
    return sha256(data).hexdigest()

def sha(path):
    return digest(path.read_bytes())

def manifest_hash(entries):
    return digest(''.join(n+'\t'+entries[n]+'\n' for n in sorted(entries)).encode())
def make_payload(consumer,base,plan,out):
    src=runpy.run_path(str(base/guard))
    safe=src['local']
    norm=src['normalized']
    snapshot=changes(plan)
    if {k:v for k,v in snapshot.items() if v!='copy'}!={idx:'merge',tix:'conflict'} or len(snapshot)!=51:
        raise ValueError('reassess plan')
    if plan['baseline']!=old or plan['backup_count']!=50:
        raise ValueError("reassess baseline and backups")
    out.mkdir()
    result={}
    before={}
    for name,action in sorted(snapshot.items()):
        f=safe(consumer,name)
        if not f.is_file():raise ValueError(name)
        before[name]=sha(f)
        current=f.read_bytes()
        orig=git(base,'show',old+':'+name)
        proposed=safe(base,name).read_bytes()
        if action=='copy':
            if norm(orig)!=norm(current):raise ValueError("review consumer changes: "+name)
            result[name]=norm(proposed)
        elif name==idx:
            def split(data):
                left,sep,right=norm(data).partition(b'## Folder Tree\n')
                body,tail,rest=right.partition(b'## Routing\n')
                if not sep or not tail: raise ValueError("unexpected headings")
                return left,sep+body,tail+rest
            a,b,c=split(orig)
            x,tree,z=split(current)
            u,v,w=split(proposed)
            if (a,c)!=(x,z) or b!=v:raise ValueError('unexpected INDEX customization')
            result[name]=u+tree+w
            if result[name]!=src['classify'](base,consumer,name,orig)[2]:raise ValueError('merge preview differs')
        elif name==tix:
            suffix=b'\n[Harness Index](../INDEX.md)\n'
            if norm(proposed)!=norm(orig)+suffix or b'](../INDEX.md)' in current:raise ValueError("ticket delta changed")
            result[name]=norm(current)+suffix
        style=b'\r\n' if b'\r\n' in current else b'\n'
        if style==b'\r\n':
            result[name]=result[name].replace(b'\n',style)
        if name==tix and not result[name].startswith(current):raise ValueError("local bytes changed")
        dest=out/name
        dest.parent.mkdir(parents=True,exist_ok=True)
        with dest.open('xb') as h:h.write(result[name])
    for name in result:
        if name.startswith('.agents/skills/') and result[name]!=result.get('.claude/'+name[len('.agents/'):]):raise ValueError("mirror mismatch "+name)
    return before,{n:digest(content) for n,content in result.items()}

inventory = scratch/'inventory.txt'
inventory.write_bytes(git(base, '-c', 'core.quotepath=false', 'ls-files', '--',
                          'AGENTS.md', 'docs-harness', '.agents', '.claude'))
delta = plan('delta.json')
all_files = plan('all.json', '--list', str(inventory))
if changes(delta) != changes(all_files) or delta['baseline'] != old:
    raise SystemExit('Reassess changes and inventory')
if delta['counts'] != dict(copy=49, merge=1, skip=19, conflict=1):
    raise SystemExit('Delta changed')
if all_files['counts'] != dict(copy=49, merge=1, skip=667, conflict=1):
    raise SystemExit('Inventory changed')
names = sorted([*changes(all_files), marker])
paths = b''.join(n.encode('utf8') + b'\0' for n in names)
if git(consumer,'ls-files','-z','--cached','--',*names):
    raise SystemExit('Tracked destination')
ignored = git(consumer,'check-ignore','--stdin','-z',data=paths)
if set(ignored.rstrip(b'\0').decode('utf8').split('\0')) != set(names):
    raise SystemExit('Review Git visibility')
before, after = make_payload(consumer,base,all_files,scratch/'payload')
if manifest_hash(before) != '0b184c02b8787efd04c862d59f583fd6392b6399ed56902982238c87026821e8':
    raise SystemExit('Local inputs changed. Inspect customizations.')
if manifest_hash(after) != '12e4d4e1d3a9ace1ccdfc16d442249847a028064a31993bbd4f0ced2c6c7dd0b':
    raise SystemExit('Different proposed output')
manifest = {n: {'before':before[n], 'after':after[n]} for n in before}
(scratch/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf8')
print('51 verified files in scratch. The Consumer is untouched.')
'@ | python -I -B -X utf8 - $base $consumer $scratch
if ($LASTEXITCODE) { throw 'Stop. Reassess the changed inputs.' }
$manifest = Get-Content -LiteralPath (Join-Path $scratch 'manifest.json') -Raw -Encoding utf8 | ConvertFrom-Json -AsHashtable
$paths = @($manifest.Keys | Sort-Object)
if ($paths.Count -ne 51) { throw 'Wrong file count' }
$raw = python -I -B -X utf8 $checker --root $consumer --json
if ($LASTEXITCODE -notin 0,1) { throw 'Incomplete candidate baseline' }
$raw | Set-Content -LiteralPath (Join-Path $scratch 'pre.json') -Encoding utf8
$pre = ($raw -join [Environment]::NewLine) | ConvertFrom-Json
$issues = @($pre.rows | Where-Object { $_.status -eq 'drift' })
if ($issues.Count -ne 1 -or $issues[0].check -ne 'guide-routes' -or $issues[0].items.Count -ne 35) {
    throw 'Review findings before the upgrade'
}
~~~

## 3. Sao lưu và áp dụng theo danh sách

Chỉ tiếp tục khi người dùng đã cấp quyền nâng cấp thật. Kiểm tra `$scratch\delta.json`, `all.json`, `manifest.json`, `pre.json` và diff hai bản gộp. Lưu kết quả `python -I -B -X utf8 $checker --root $consumer --formal --full --json` riêng làm mốc so sánh Formal trước khi ghi. Không dùng nhánh mặc định làm nguồn thay thế. Nếu mục đích, công tắc hoặc đường dẫn thay đổi, giữ bản địa phương và báo phần cần quyết định.

~~~powershell
$saveTool = Join-Path $base '.agents/skills/improve-harness/scripts/backup_host_files.py'
$savePaths = @($paths | ForEach-Object { Join-Path $consumer $_ }) + @($marker)
if ($savePaths.Count -ne 52) { throw 'Unexpected backup scope' }
foreach ($name in $paths) {
    $src = Join-Path $payload $name
    $dst = Join-Path $consumer $name
    if ((Get-FileHash -LiteralPath $src).Hash -ne $manifest[$name].after -or
        (Get-FileHash -LiteralPath $dst).Hash -ne $manifest[$name].before) { throw "Changed file $name" }
}
if ((Get-Content -LiteralPath $marker -Raw).Trim() -ne $old) { throw 'Marker changed' }
$saveLog = python -I -B -X utf8 $saveTool @savePaths
if ($LASTEXITCODE) { throw 'Backup failed' }
$saveLog | Set-Content -LiteralPath (Join-Path $scratch 'backup-log.txt') -Encoding utf8
$saveLog | Select-Object -Last 1
~~~

Kiểm tra đủ 52 dòng tương ứng trong `RESTORE.md` tại thư mục được in ra. Đối chiếu từng bản sao với đúng đường dẫn gốc và SHA-256 trước khi ghi. Lưu cả báo cáo và bản sao lưu đến khi người dùng nghiệm thu.

1. Quét lại Git và mã băm trước khi ghi. Kiểm tra tập tệp không đổi. Nếu có chỉnh sửa đồng thời, dừng phần liên quan.
2. Chép từng tệp trong `$paths` từ `$payload` đến đúng đường dẫn tương đối trong Consumer. Ngay trước mỗi lần chép, kiểm tra lại `before` của đích và `after` của nguồn theo manifest. Sau mỗi lần chép, xác minh SHA-256 và ghi nhật ký những tệp đã ghi ngoài repo. Không sao chép nguyên cây. Giữ mốc cũ.
3. Giữ nguyên mọi tệp ngoài 51 đường dẫn, gồm `AGENTS.md`, cấu hình host, hook, công tắc và các tệp skip. Không ghi vào ticket, quyết định, dữ liệu dự án, Registry hay mã ứng dụng. Trong `docs-harness/formal-verification/` chỉ README dùng chung nằm trong kế hoạch.

## 4. Nghiệm thu và ghi mốc

~~~powershell
foreach ($name in $paths) {
    $dst = Join-Path $consumer $name
    if ((Get-FileHash -LiteralPath $dst).Hash -ne $manifest[$name].after) { throw "Mismatch $name" }
}
if ((Get-Content -LiteralPath $marker -Raw).Trim() -ne $old) { throw 'Marker changed too early' }
python -I -B -X utf8 $guard $consumer --before $before
if ($LASTEXITCODE) { throw 'Protected data changed' }
python -I -B -X utf8 $installed --root $consumer --quick --session --model gpt-6
if ($LASTEXITCODE) { throw 'Session check failed' }
$raw = python -I -B -X utf8 $installed --root $consumer --json
if ($LASTEXITCODE) { throw 'Full check failed' }
$raw | Set-Content -LiteralPath (Join-Path $scratch 'post.json') -Encoding utf8
$post = ($raw -join [Environment]::NewLine) | ConvertFrom-Json
foreach ($key in 'tickets','dod','prd') {
    $a = ConvertTo-Json -InputObject $pre.data.$key -Depth 40 -Compress
    $b = ConvertTo-Json -InputObject $post.data.$key -Depth 40 -Compress
    if ($a -cne $b) { throw "Changed evidence $key" }
}
foreach ($id in 'skill-mirror','guide-routes') {
    if (!($post.rows | Where-Object { $_.check -eq $id -and $_.status -eq 'ok' })) { throw $id }
}
$post.counts
~~~

- Kiểm tra đầu ra phải hết 35 sai lệch về liên kết và không có lỗi mới. So sánh từng mục theo loại, đường dẫn, dòng, thông báo. So sánh cả các thông báo về liên kết ngoài. Nếu còn vấn đề, giữ mốc cũ, giải thích khác biệt và khôi phục khi cần.
- Chạy `--ticket` và `--prd` trên ba thư mục nêu ở mục 1. Lấy đường dẫn từ `$post.data.prd`. Đối chiếu thêm `--quick --session --model claude-opus-5-5 --host claude --intent coding` và `--quick --session --model claude-opus-5-5 --host agy --intent prd-research` trên checker mới. Đây chỉ là kiểm tra danh sách đọc.
- Kiểm tra trạng thái Formal riêng bằng `--formal --full --json` với cùng checker trước và sau nếu có dữ liệu. Tách trường hợp thiếu Registry cá nhân đã biết khỏi các lỗi khác. Không tạo hoặc di chuyển Registry. Không coi exit 2 là PASS.
- Trước khi ghi mốc, kiểm kê lại toàn bộ. Đủ 51 đầu ra đúng hash, mọi tệp khác kể cả mốc còn nguyên, không thêm hoặc mất đường dẫn. So sánh cả trạng thái Git, SHA-256 Git index và dữ liệu ứng dụng đang thay đổi. Không chạy lệnh sửa Git của Consumer.
- **Chỉ khi đã đạt**, kiểm tra lại SHA-256 của bản gốc tệp mốc rồi ghi một dòng `c5ce828a635c01a391a757cd1195d891a3a4c07a` với UTF-8 không BOM, kết thúc bằng LF vào `docs-harness/.base-revision`. Mã băm sau ghi là `24ae2b18f670cdc849f42048ae174e76da5f6113bccdf44eac61622c341102b6`.

~~~powershell
if ((Get-Content -LiteralPath $marker -Raw).Trim() -ne $target) { throw 'Unexpected marker' }
foreach ($range in @('delta','all')) {
    $options = @('--plan',$base,'--json')
    if ($range -eq 'all') { $options += @('--list',$inventory) }
    $raw = python -I -B -X utf8 $guard $consumer @options
    if ($LASTEXITCODE) { throw 'Plan failed' }
    $plan = ($raw -join [Environment]::NewLine) | ConvertFrom-Json
    if ($plan.baseline -ne $target -or $plan.counts.copy -or $plan.counts.merge -or
        $plan.counts.conflict -or ($range -eq 'all' -and $plan.counts.skip -ne 718)) {
        throw "Inspect $range again"
    }
    $plan.counts
}
python -I -B -X utf8 $installed --root $consumer --quick
if ($LASTEXITCODE) { throw 'Final routing check failed' }
~~~

Chạy lại kiểm tra đầy đủ và kiểm kê Git cùng SHA-256. Hai kế hoạch phải không còn việc chép, gộp hoặc xung đột. Toàn danh mục bỏ qua 718/718. Nếu tệp mốc đã ở đích ngay từ đầu, chỉ xác minh bản cài, không chạy lại bước áp dụng.

## 5. Khôi phục và báo cáo

Nếu một bước lỗi sau khi ghi, dừng các lần ghi mới. Đối chiếu nhật ký với `manifest.json`, tệp mốc và `RESTORE.md`. Chỉ khôi phục đường dẫn đã được chính phiên này cập nhật và còn khớp hash đầu ra dự kiến. Nếu tệp đã khớp bản gốc thì bỏ qua. Khi gặp hash khác cả hai, giữ nguyên tệp đó và xin quyết định. Không ghi đè công việc mới.

Dùng đúng bản sao có hash khớp trong `RESTORE.md`. Khôi phục mốc cũ sau cùng khi đã khôi phục nội dung. Đối chiếu toàn bộ hash ban đầu và trạng thái Git. Báo rõ phần chưa phục hồi nếu có. Không dùng `git reset`, `git clean` hoặc xóa hàng loạt.

Khi bàn giao, nêu mốc trước và sau, số tệp cập nhật, cách bảo vệ tùy chỉnh, nơi sao lưu, tình trạng kiểm tra, phần chưa xác minh và kết quả hai kế hoạch cuối. Giữ thông tin riêng trên máy.

## Prompt cho WeCopyTrade.BE

Chỉ gửi khối sau khi muốn cấp quyền nâng cấp tại Consumer.

~~~text
Nâng cấp phần Harness dùng chung trong E:\lfglobaltech\harness-v8\WeCopyTrade.BE từ d3b6c60dc7057843823c2c41a0b05b14c8dd080e lên Base Harness 2.1.0, commit c5ce828a635c01a391a757cd1195d891a3a4c07a. Dùng E:\personal\base-harness-repo\consumer-handoffs\WeCopyTrade.BE-Harness-Handoff-2.1.0.md làm hướng dẫn.

Đọc AGENTS.md và làm đủ Session retrieval của Consumer trước. Dùng bản sao Git sạch của E:\personal\base-harness-repo tại tag 2.1.0. Không đổi checkout Base. Xác minh tag và SHA, kiểm kê đường dẫn và SHA-256, đối chiếu kế hoạch từ mốc cũ với toàn bộ danh mục. Kiểm tra Git, dữ liệu cá nhân và kết quả checker trước khi ghi.

Trong phiên này tôi cho phép sao lưu ngoài hai repo và cập nhật Harness cá nhân theo đúng phương án đã thử. Chỉ áp dụng khi khớp 49 tệp copy, bản gộp INDEX.md giữ nguyên cây thư mục dự án và bản gộp docs-harness/tickets/README.md chỉ nối backlink. Giữ mọi tùy chỉnh riêng. Kiểm tra mã băm của 51 đầu vào và đầu ra theo handoff, sao lưu đủ 52 tệp kể cả mốc. Không ghi đè khi dữ liệu đầu vào thay đổi. Nếu khác mốc, phạm vi hoặc xung đột đã thử, báo khác biệt và xin quyết định cho phần phát sinh.

Không sửa ứng dụng, AGENTS.md, ticket, DoD, quyết định, bằng chứng, cấu hình host, hook, công tắc, Registry cá nhân hay các tệp skip. Không cài phụ thuộc, khởi tạo Registry, đổi cấu hình Git, stage, commit hoặc push. Việc chưa có Registry cá nhân phải được báo riêng. Không tự sửa dữ liệu lịch sử.

Dùng cùng checker 2.1.0 trước và sau. Nghiệm thu đúng mục 4 của handoff, đối chiếu toàn bộ tệp ngoài phạm vi và Git. Chỉ khi đạt mới ghi SHA đích đủ 40 ký tự vào docs-harness/.base-revision. Lập lại cả hai kế hoạch và kiểm tra sau ghi mốc. Nếu thất bại, phục hồi riêng các tệp phiên này đã ghi theo mục 5, không ghi đè chỉnh sửa xen giữa. Báo mốc cũ và mới, vị trí sao lưu, hai bản gộp, số tệp, kết quả kiểm tra và giới hạn còn lại.
~~~
