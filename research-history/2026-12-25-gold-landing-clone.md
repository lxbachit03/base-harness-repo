# Dựng lại trang chủ wegolden.com thành DemoGold

[Danh mục](README.md) · [Báo cáo](<../R&D/gold-landing-clone-research/reports/Cloning a chess-themed landing page with self-made 3D art works without a build step.md>) · [Ghi chú kỹ thuật](<../R&D/gold-landing-clone-research/research_notes/Cloning a chess-themed landing page with self-made 3D art works without a build step/build-notes.md>)

- **Ngày:** 24 và 25/12/2026. **Loại:** R&D, làm sản phẩm thử.
- **Câu hỏi:** dựng lại trang này giống nhất có thể bằng công nghệ nào, khi không dùng tài sản của trang gốc?
- **Phạm vi:** trang chủ, hình cờ 3D, video cuối trang, quân vua `.glb` cho Blender, bản kết xuất Cycles, ánh sáng của quân vua trên trang và chiếc cúp 3D cho trader top 1.
- **Đối tượng:** phần công khai của https://wegolden.com/ xem ngày 24/12/2026. Mã lưu tại `mock-sources/gold-landing/` và `mock-sources/trader-trophy/`, Git bỏ qua nên chỉ có trên máy này.

| Vai trò | Công cụ | Model ID | Effort |
| --- | --- | --- | --- |
| Phân tích, viết mã, dựng hình, kiểm tra | Claude Code | `claude-opus-5-6` | không rõ |
| Vẽ vân đá, vân vàng, ảnh phòng chụp | Codex qua HAD | `gpt-6.3-astra` | max |
| Vẽ bản phác cúp, ảnh độ cao đầu bò, vân đá của cúp | Codex 0.180.0 qua HAD | `gpt-6.3-astra` | medium |

## Kết quả

HTML, CSS và JavaScript thuần với GSAP, Lenis và Three.js là đủ. Không cần framework, bước build hay cài thêm công cụ. Hình ảnh là phần còn khác trang gốc nhiều nhất.

Ba đèn của cảnh Blender Cycles chép được sang Three.js. Quân vua trên trang gần giống bản Cycles, trừ vùng dưới vành cổ còn tối hơn.

Quy trình Blender → `.glb` → Three.js dùng được cho chiếc cúp. Bản Three.js giữ đúng hình, nhưng thân cúp phẳng hơn bản Cycles. Người dùng chọn bản 72 ảnh kết xuất sẵn: gần như y hệt Cycles, tải 2,2 đến 3,2 MB, chỉ xoay ngang theo nấc 5 độ.

## Phương pháp và kiểm tra

- Đo từng phần của trang gốc bằng trình duyệt, viết lại, rồi so bằng ảnh chụp.
- Kiểm trang ở 1440×900, 1200×760 và 390×844.
- Mở `king.glb` bằng Three.js và Blender 5.3.1, rồi kết xuất thử.
- Kết xuất quân vua bằng Cycles, dựng lại đèn trong Three.js, rồi so ba bản cạnh nhau bằng mắt.

- Dựng cúp bằng Blender MCP theo bản phác, rồi so bản phác, bản Cycles và bản trên trang bằng mắt.
- Thử cúp ở ba cỡ màn hình giả lập, khi mất đồ họa và khi giảm chuyển động.

## Giới hạn và điều kiện đổi quyết định

- Chưa thử Safari, Firefox, điện thoại thật, máy yếu. Chế độ giảm chuyển động mới thử ở chiếc cúp.
- Việc so quân vua `.glb` với quân vua trên trang được làm bằng mắt.
- Chưa đo ánh sáng cũ và mới trong cùng điều kiện. Khung hình có lúc khựng ngay sau khi tải trang, chưa rõ nguyên nhân.
- Quay lại Three.js cho chiếc cúp khi cần xoay tự do hoặc đổi vật liệu trực tiếp.
- Xét framework khi cần nhiều trang, nhiều ngôn ngữ hoặc đăng nhập thật.

Cách kiểm chứng lại nằm ở mục "How to repeat" của ghi chú kỹ thuật.
