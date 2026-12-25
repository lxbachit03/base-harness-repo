# Các cách làm 3D cho web và best practice

[Danh mục](README.md) · [Báo cáo](<../R&D/web-3d-design-research/reports/Web 3D design approaches 2026.md>) · Ghi chú: [tạo mô hình](<../R&D/web-3d-design-research/research_notes/Web 3D design approaches 2026/asset_creation.md>), [công nghệ hiển thị](<../R&D/web-3d-design-research/research_notes/Web 3D design approaches 2026/web_runtimes.md>), [trang ấn tượng](<../R&D/web-3d-design-research/research_notes/Web 3D design approaches 2026/impressive_sites.md>), [tối ưu và chất lượng](<../R&D/web-3d-design-research/research_notes/Web 3D design approaches 2026/production_practice.md>), [phần tự kiểm chứng](<../R&D/web-3d-design-research/research_notes/Web 3D design approaches 2026/coordinator_checks.md>)

- **Ngày:** 25/12/2026. **Loại:** Deep Research.
- **Câu hỏi:** Ngoài quy trình Blender, `.glb`, Three.js đang có, còn cách làm 3D cho web nào ấn tượng hoặc tốt hơn?
- **Phạm vi:** đọc nguồn trên internet và một phép thử nhỏ trong thư mục tạm. Không cài thêm phần mềm, không sửa skill, không sửa trang DemoGold.
- **Đối tượng:** skill `asset-design-3d-object` tại `cb2c57e`; Blender 5.3.1; Three.js 0.170.0 và 0.188.0.

| Vai trò | Công cụ | Model ID | Effort |
| --- | --- | --- | --- |
| Điều phối, kiểm số liệu, phép thử KTX2, sửa báo cáo | Claude Code | `claude-opus-5-6` | không rõ |
| Bốn subagent thu bằng chứng, một subagent viết báo cáo | Claude Code | theo model của phiên, không xác nhận riêng | không rõ |

## Kết quả

**Quy trình hiện tại vẫn đúng.** Nên bổ sung bốn thứ vào skill: ngân sách và bộ nhớ GPU, cách tải trang có ảnh tĩnh trước, nút bấm và nút dừng, số đo cho agent. Cũng nên ghi phiên bản Three.js cạnh các quy tắc về ánh sáng.

| Hướng | Quyết định đề xuất | Lý do |
| --- | --- | --- |
| Blender bằng script, bake, `.glb`, Three.js | Giữ | Các dự án công bố cuối năm 2026 dùng cùng cách, trong đó có What the Rain Saw |
| WebGPU và TSL | Chỉ khi cần rất nhiều hạt hoặc ánh sáng động | Tài liệu Three.js vẫn ghi "experimental" |
| Gaussian splatting | Chỉ làm nền hoặc đạo cụ | Khó đổi ánh sáng, tệp nặng |
| AI tạo 3D từ ảnh | Bản nháp hoặc nguồn để bake | Lưới, UV và vật liệu còn phải làm lại |
| Chuỗi ảnh từ Cycles | Khi phải đúng vẻ Cycles và góc nhìn cố định | Không xoay tự do được |
| KTX2 xuất thẳng từ Blender 5.3.1 | Bỏ qua | Chỉ có một mức mipmap, bề mặt bị lấm tấm |

Nguồn cho từng kết luận nằm trong báo cáo và ghi chú.

## Phương pháp và kiểm tra

- Bốn hướng tìm chạy song song. Hướng "trang ấn tượng" có thêm một lượt để bù phần thiếu.
- Điều phối viên mở lại trang gốc và tìm đúng con số trong chữ của trang cho các số liệu chính. Danh sách nằm trong phần tự kiểm chứng.
- Phép thử: xuất một quả cầu có hai ảnh 2048 × 2048 ra PNG, WebP và KTX2, rồi nạp bằng Three.js 0.170.0. KTX2 giảm bộ nhớ mỗi ảnh từ 22,4 MB còn 4,2 MB.
- Đo `king.glb`: đạt mức tam giác của Khronos, vượt mức dung lượng và cỡ ảnh. Trang DemoGold không tải tệp này.
- Điều phối viên đổi khuyến nghị nâng Three.js từ "làm ngay" thành "khi cần", vì trang đang chạy tốt và bản mới làm đổi ánh sáng.

## Bằng chứng trái chiều

- Utsubo nói WebGPU đã sẵn sàng từ r171. Tài liệu Three.js nói vẫn thử nghiệm.
- Tốc độ splat trên iPhone: 77,6 khung/giây theo PlayCanvas, khoảng 26 theo một bài nghiên cứu. Cảnh và phần mềm khác nhau.
- Có thử nghiệm thực địa cho thấy công cụ thử sản phẩm ảo giúp bán hàng. Trong thử nghiệm của Baymard, 83% người dùng không thử chế độ xem 360 độ.

## Giới hạn và điều kiện đổi quyết định

- Chưa đo trên điện thoại thật. Phép thử KTX2 chỉ có một máy, ảnh nhân tạo và một lần đo.
- Chưa kiểm lại giá, phiên bản dịch vụ AI và tốc độ splat. Bảng ngân sách Khronos có từ năm 2020.
- Không tìm thấy thử nghiệm có đối chứng nào về 3D trang trí ở đầu trang.
- Xem lại KTX2 nếu Blender ghi đủ mipmap, hoặc khi thử glTF-Transform thành công.
- Xem lại WebGPU khi tài liệu Three.js bỏ chữ "experimental".

Để kiểm chứng lại, mở các liên kết trong báo cáo và làm lại phép thử theo phần tự kiểm chứng. Phiên bản, tỷ lệ hỗ trợ trình duyệt và giá thay đổi theo thời gian.
