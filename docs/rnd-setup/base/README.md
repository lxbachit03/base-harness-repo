# Bước 1: nền tảng

Bắt buộc. Xong bước này, Claude Code đọc được Harness và hook chạy được.

## 1. Cài chương trình

Mở PowerShell và chạy từng lệnh. Chương trình đã có thì bỏ qua.

```powershell
winget install --id Git.Git -e
```

```powershell
winget install --id OpenJS.NodeJS.LTS -e
```

```powershell
winget install --id Python.Python.3.14 -e
```

```powershell
winget install --id Google.Chrome -e
```

Ứng dụng Claude trên máy tính (có tab Code):

```powershell
winget install --id Anthropic.Claude -e
```

Claude Code trong dòng lệnh:

```powershell
winget install --id Anthropic.ClaudeCode -e
```

| Chương trình | Vì sao cần |
| :--- | :--- |
| Git, kèm Git Bash | Tải repo; hook lúc mở phiên chạy bằng `bash` |
| Node.js 22 trở lên | Skill dựng trang, hình, video |
| Python 3.9 trở lên | Hook chặn tìm kiếm và `harness-check`; lệnh phải tên là `python` |
| Google Chrome | Tự kiểm trang, chụp hình, dựng video |

Repo đã dùng với Node.js 24.18 và Python 3.14.7.

## 2. Kiểm tra lệnh

Đóng PowerShell, mở cửa sổ mới:

```powershell
git --version; node --version; python --version; claude --version
```

Nếu `python` mở Microsoft Store: vào Settings, tìm "App execution aliases" và tắt hai dòng `python`.

## 3. Tải repo

Repo có nhiều tên tệp dài, nên bật đường dẫn dài trước. Lệnh này đổi cấu hình Git của tài khoản bạn:

```powershell
git config --global core.longpaths true
```

```powershell
git clone https://github.com/lxbachit03/base-harness-repo.git
```

```powershell
cd base-harness-repo
```

## 4. Mở lần đầu

1. Mở thư mục repo bằng Claude Code và đăng nhập tài khoản Claude của bạn.
2. Claude Code hỏi có tin thư mục này không. Đồng ý thì hook mới chạy.
3. Claude Code hỏi về máy chủ `blender`. Chỉ chấp nhận khi bạn định làm [phần Blender](../../../.agents/skills/asset-design-3d-object/setup/README.md).

## 5. Kiểm tra đã xong

```powershell
python -I -X utf8 .agents/skills/harness-check/scripts/harness_check.py
```

Kết quả đúng có dòng `RESULT: clean`.

```powershell
powershell -ExecutionPolicy Bypass -File docs/rnd-setup/check.ps1
```

Mọi dòng `base` phải ghi `co`.
