# Đối chiếu ID trước và sau khi gộp hai lịch sử

Ngày 22/12/2026, chủ repo duyệt một ngoại lệ cho [quy tắc định danh](../../docs-harness/templates/README.md#immutable-identity)
trong [kế hoạch #231](../../docs-harness/plans/completed/1222-reconcile-base-histories.md).
Giữ #212–#214 cho YGZ. Ba hồ sơ từ `origin/main` dùng #232–#234.
Đây vẫn là ba cải tiến ngày 20/12/2026. Đợt Runtime Verification kết thúc ở #230.

## Tra cứu theo nguồn

Tổ tiên chung là `c5ce828` (tag `2.1.0`). Hai đầu trước khi gộp là
`9f51222` ở local và `b801fa7` ở remote. Các mã trong bảng có cùng đuôi
`_IMPROVE_HARNESS_1220`. Khi đọc trích dẫn trước lần gộp, dùng cả commit
và tên hồ sơ để xác định nghĩa của ID.

| Nguồn | ID lúc tạo | ID hiện hành | Hồ sơ và đường dẫn giữ nguyên |
| --- | --- | --- | --- |
| `0599e96` · local | #212 | #212 | [YGZ · Rà soát ẩn nhãn](../../harness-improvements/1220-ygz-blind-verification-trial.md) |
| `65d1fbc` · local | #213 | #213 | [YGZ · Checkout và phục hồi coupon](../../harness-improvements/1220-ygz-checkout-blind-review.md) |
| `15406b6` · local | #214 | #214 | [YGZ · Kiểm chứng Checkout](../../harness-improvements/1220-ygz-checkout-runtime-verification.md) |
| `d887f75` · remote | #212 | #232 | [Codex Desktop và phép đo đối chứng](../../harness-improvements/1220-codex-desktop-benchmarks.md) |
| `a4979fc` · remote | #213 | #233 | [Visual Explainer và lựa chọn researcher](../../harness-improvements/1220-visual-explainer-researcher.md) |
| `b801fa7` · remote | #214 | #234 | [Lịch sử nghiên cứu](../../harness-improvements/1220-research-history.md) |

Muốn xem bản gốc, dùng commit ở cột đầu và đường dẫn tương ứng trong
`harness-improvements/`. Ví dụ cho hồ sơ Codex Desktop:

```powershell
git show d887f75:harness-improvements/1220-codex-desktop-benchmarks.md
git diff b801fa7 HEAD -- harness-improvements/1220-codex-desktop-benchmarks.md
```

Ở lần gộp này, ba hồ sơ YGZ giữ nguyên toàn bộ nội dung. Ba hồ sơ remote
chỉ thay dòng `ID`. Tên tệp, `CREATED`, trạng thái, nội dung kiểm chứng và
các commit gốc đều được giữ. [Danh mục](../../harness-improvements/README.md)
dẫn thẳng tới cả sáu bản. Các protocol đã khóa, số issue của dự án khác
và báo cáo về xung đột lúc đánh giá #230 giữ nguyên ý nghĩa lịch sử.

## Điều kiện đã dùng khi tích hợp

1. Chốt hai SHA, tổ tiên chung, phạm vi chưa commit và mã băm các tệp cần giữ.
   Tách phần #219 và hai handoff cá nhân khỏi bản gộp.
2. Kiểm tra tham chiếu theo đường dẫn và revision. Giữ nguyên liên kết tới
   YGZ trong các nghiên cứu và cập nhật đúng ba dòng danh mục từ remote.
3. Dựng bản gộp tạm. Kiểm tra sáu hồ sơ, ID và liên kết, hai cây skill,
   đầu vào Registry cùng các ca đạt, sai và bằng chứng hết hiệu lực.
4. Thử trên bản sao Consumer. `research-history/` và `benchmarks/` chỉ được
   phân phối trong Base. Hướng dẫn dùng chung chỉ rõ vị trí ở Base.
   [README của Base](../../README.md) giữ các liên kết trực tiếp.
5. So sánh lại hai đầu nhánh và các tệp riêng trước khi gộp. Nếu đầu vào
   đổi, dừng thao tác phụ thuộc và dựng lại bản thử. Xem kết quả và giới hạn
   trong [hồ sơ #231](../../docs-harness/plans/completed/1222-reconcile-base-histories.md).

Quyết định trên chỉ áp dụng cho lần tích hợp local này. Không có quy tắc
đổi số tự động cho lần sau. Push, phát hành và nâng cấp Consumer thật cần
được yêu cầu riêng.
