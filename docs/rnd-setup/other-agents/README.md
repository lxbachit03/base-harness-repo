# Cài agent khác và HAD

Repo chạy được chỉ với Claude Code. Cài thêm khi bạn muốn dùng agent khác hoặc nhờ chúng nghiên cứu, review.

## 1. Codex, OpenCode, Antigravity

| Công cụ | Lệnh cài | Đăng nhập | Bản đang dùng |
| :--- | :--- | :--- | :--- |
| Codex | `npm install -g @openai/codex` | `codex login` | 0.180.0 |
| OpenCode | `npm install -g @opencode/cli` | `opencode auth login` | 2.0.26 |
| Antigravity CLI | `irm https://antigravity.google/cli/install.ps1 \| iex` | Chạy `agy` rồi làm theo màn hình | theo bản mới nhất |

Codex, OpenCode và Antigravity đọc skill ở `.agents/skills`. Muốn chúng làm PowerPoint hoặc video giải thích,
cài thêm gói cho `.agents` theo [visual-explainer](../../../.agents/skills/visual-explainer/setup/README.md).

## 2. HAD (Herdr)

HAD cho agent này mở và điều khiển agent khác. Có ba phần riêng nhau:

| Phần | Lệnh cài |
| :--- | :--- |
| Ứng dụng HAD | `irm https://releases.herdr.dev/app/install.ps1 \| iex` |
| Lõi `hc` | `irm https://releases.herdr.dev/core/install.ps1 \| iex` |
| Bản chạy trong terminal | `irm https://herdr.dev/install.ps1 \| iex` |

Lệnh `irm ... | iex` chạy ngay một script tải từ trang chính thức. Muốn đọc trước, mở địa chỉ đó trong trình duyệt.

## 3. Kiểm tra

```powershell
codex --version; opencode --version; agy --version; herdr --version
```

```powershell
& "$env:LOCALAPPDATA\Programs\herdr-core\hc.exe" --version
```

## 4. Gỡ

`npm uninstall -g <tên gói>` cho Codex và OpenCode. Antigravity và HAD gỡ theo trang của chúng.
