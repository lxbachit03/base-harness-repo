# Sản phẩm của skill visual-explainer

Benchmark này lưu các sản phẩm mà skill `visual-explainer` làm ra, kèm tệp nguồn. Khi skill
đổi, dựng lại từ cùng nguồn rồi so hai bản để thấy phần nào tốt lên hay hỏng đi.

## Các lượt

| Lượt | Skill | Kết quả |
| :--- | :--- | :--- |
| [2026-12-26](runs/2026-12-26-merged-skill/README.md) (mốc) | Bản gộp ở [#248](../../harness-improvements/1226-merge-visual-explainer-skills.md), upstream `916b212` | Bốn trang HTML, một bộ slide, một video đều dựng được |

## Thêm một lượt

1. Tạo `runs/<ngày>-<thay-đổi>/` và chép các tệp nguồn của lượt mốc vào.
2. Dựng lại bằng các lệnh trong README của lượt mốc, chạy từ gốc repo.
3. Mở hai bản cạnh nhau ở khổ máy tính và khổ 390 px. Ghi phần tốt hơn, phần kém hơn.
4. Dựng trang kế hoạch với biến môi trường `VISUAL_EXPLAINER_EDITOR=none`, để trang không chứa đường
   dẫn trên máy bạn.

Dựng lại cùng một nguồn chỉ đo phần mã của skill. Muốn đo cách agent viết trang, phải giao lại cùng
một yêu cầu cho agent mới, ít nhất ba lần mỗi bên.
