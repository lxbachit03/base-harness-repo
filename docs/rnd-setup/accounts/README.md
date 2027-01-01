# Khóa, tài khoản và phần thêm

Không mục nào ở đây bắt buộc. Khóa của `typesafe-ai` nằm trong [skill đó](../../../.agents/skills/typesafe-ai/setup/README.md). Bạn tự nhập khóa; đừng dán khóa vào chat và đừng ghi vào tệp trong repo.

## 1. Khóa API

Lệnh dưới lưu khóa vào biến môi trường của tài khoản Windows và không để lại khóa trong lịch sử lệnh. Đổi
`FIGMA_TOKEN` thành tên khóa bạn cần:

```powershell
$k = Read-Host 'Khoa' -AsSecureString; [Environment]::SetEnvironmentVariable('FIGMA_TOKEN', [Net.NetworkCredential]::new('', $k).Password, 'User'); Remove-Variable k
```

Mở lại Claude Code để nhận khóa.

| Khóa | Dùng cho | Thiếu thì sao |
| :--- | :--- | :--- |
| `FIGMA_TOKEN` | `figma`: tạo ở figma.com, Settings, Security, Personal access tokens, chỉ cần quyền đọc | Không đọc được file Figma |
| `ELEVENLABS_API_KEY`, `GEMINI_API_KEY` | Giọng đọc và nhạc trong `media-use` | Dùng giọng khác hoặc làm video câm |

HeyGen dùng đăng nhập thay cho khóa: `npx hyperframes@0.8.181 auth login`.

## 2. GitHub

Cần khi tạo PR hoặc cài mod riêng của bạn:

```powershell
winget install --id GitHub.cli -e
```

```powershell
gh auth login
```

```powershell
gh auth setup-git
```

## 3. Mod của Claude Code

- Bốn mod `lxbachit03/claude-mods` (repo riêng tư, cần mục 2): [hướng dẫn](../../claude-mods/README.md).
- Mod cây thư mục `filetree`: [hướng dẫn](../../../docs-harness/claude-instructions/mods/filetree.md).

## 4. Phần thêm cho video

| Cần | Lệnh |
| :--- | :--- |
| Chép lời từ video (`embedded-captions`) | `winget install --id astral-sh.uv -e` |
| Phân tích nhịp nhạc (`music-to-video`) | `python -m pip install librosa numpy soundfile` |

Các mô hình giọng đọc chạy trên máy: xem
[requirements.md](../../../.agents/skills/media-use/audio/references/requirements.md).

## 5. Kiểm tra và gỡ

`check.ps1` báo khóa nào đã có mà không in giá trị. Xóa khóa trong cửa sổ "Edit environment variables for your
account" của Windows.
