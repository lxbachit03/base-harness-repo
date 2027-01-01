# Quy trình Blender hiện tại vẫn đúng, chỉ thiếu giới hạn bộ nhớ và cách tải trang

Cách làm hiện tại vẫn đúng cho một vật thể được thiết kế riêng: dựng bằng script trong Blender, bake bằng Cycles, xuất `.glb`, hiện bằng Three.js. Nên thêm ngay bốn thứ: giới hạn bộ nhớ card đồ họa, cách tải trang có ảnh tĩnh trước, nút bấm thay cho kéo chuột, và số đo để agent tự kiểm tra. Chưa cần nâng Three.js cho trang đang chạy tốt, vì bản mới làm đổi ánh sáng. WebGPU, Gaussian splatting và AI tạo 3D từ ảnh rất ấn tượng, nhưng chỉ cần khi có nhu cầu cụ thể.

- **Bake**: tính sẵn màu, bóng hoặc ánh sáng rồi lưu vào ảnh. **Cycles** là bộ dựng hình chính xác của Blender.
- **`.glb`**: một tệp chứa hình khối, ảnh bề mặt và chuyển động.
- **GPU**: card đồ họa. **Shader**: chương trình nhỏ chạy trên GPU.
- **"Tự báo cáo"**: số do chính người làm hoặc người bán đưa ra.

## 1. Tám hướng làm 3D cho web, mỗi hướng thắng ở một việc

| Hướng | Là gì | Thắng khi | Thua khi | Ví dụ thật |
| --- | --- | --- | --- | --- |
| Three.js trực tiếp (đang dùng) | Trình duyệt vẽ vật thể theo thời gian thực qua WebGL | Vật thiết kế riêng, cần xoay hoặc cuộn | Cần giống hệt ảnh Cycles | [What the Rain Saw](https://tympanus.net/codrops/2026/12/02/what-the-rain-saw/), 2026-12-02 |
| WebGPU và TSL | WebGPU là cách mới để web dùng GPU. TSL là cách viết shader bằng JavaScript của Three.js | Rất nhiều hạt, hiệu ứng ánh sáng nặng | Chỉ có một vật đã bake | [The Spark](https://tympanus.net/codrops/2026/12/22/the-spark/), khoảng 30 hệ hạt (tự báo cáo) |
| Chuỗi ảnh hoặc video | Dựng sẵn từng khung hình, đổi khung khi cuộn | Cần đúng vẻ Cycles, góc nhìn cố định | Cần xoay tự do; nhiều ảnh phải tải | [OPTIKKA](https://tympanus.net/codrops/2025/10/16/creating-smooth-scroll-synchronized-animation-for-optikka-from-html5-video-to-frame-sequences/), 1.182 khung trên máy tính, 880 trên máy nhỏ (tự báo cáo) |
| Gaussian splatting | Ghép cảnh từ rất nhiều đốm màu mờ, thường học từ ảnh chụp | Nơi chốn hoặc vật có thật | Cần đổi ánh sáng, cần tệp nhẹ | [Lusion Oryzo](https://blog.lusion.co/oryzo-bts-part-2-7-3d-design-and-motion-graphics), 78.233 đốm trên máy tính (tự báo cáo) |
| AI tạo 3D từ ảnh | Đưa ảnh vào, nhận lưới 3D | Hình hữu cơ, vật nền, bản nháp | Cần tách bộ phận hoặc đúng kích thước | [6G Studio](https://tympanus.net/codrops/2026/12/04/6g-studio-portfolio/), nhân vật kính làm bằng Meshy |
| AI agent điều khiển Blender | Agent viết Python hoặc gọi Blender qua MCP (cổng nối agent với phần mềm) | Vật cứng, có số đo, cần làm lại được | Nhân vật, vải, chân dung | [What the Rain Saw](https://tympanus.net/codrops/2026/12/02/what-the-rain-saw/), dùng Claude |
| Công cụ thiết kế như Spline | Kéo thả cảnh 3D trên trình duyệt | Người không viết mã cần tự sửa | Muốn tự lưu trữ: chỉ [gói Enterprise](https://spline.design/pricing) có | Chưa tìm được ca có tài liệu kỹ thuật |
| `<model-viewer>` | Thẻ HTML của Google để xem một mô hình, có thực tế tăng cường | Chỉ cần xoay xem sản phẩm | Cần chuyển động hoặc shader riêng | [Trang mẫu của Google](https://github.com/google/model-viewer/blob/master/packages/modelviewer.dev/examples/lighthouse.html), không phải trang thương mại |

**WebGPU chưa phải bước nâng cấp mặc định.** Tài liệu Three.js vẫn ghi `WebGPURenderer` là "experimental" và khuyên dùng `WebGLRenderer` cho ứng dụng thuần WebGL 2 ([Three.js](https://threejs.org/manual/pages/webgpurenderer.html)). Một công ty làm web lại nói WebGPU đã sẵn sàng từ r171 ([Utsubo](https://www.utsubo.com/blog/webgpu-threejs-migration-guide)). Báo cáo này theo tài liệu chính thức. WebGPU được hỗ trợ đầy đủ ở 86,74% lượt dùng, còn WebGL 2 là 97,26% ([caniuse](https://raw.githubusercontent.com/Fyrd/caniuse/main/data.json)).

**Splat vẫn khó đoán trên điện thoại.** Với khoảng 1 triệu đốm, PlayCanvas tự báo cáo 77,6 khung/giây bằng WebGPU trên iPhone 13 Pro Max ([PlayCanvas](https://blog.playcanvas.com/new-in-supersplat-webgpu-and-streaming-bring-huge-performance-wins)). Một bài nghiên cứu đo 38,5 ms mỗi khung trên iPhone 15 Pro Max, tức khoảng 26 khung/giây ([WebSplatter](https://arxiv.org/html/2602.03207)). Hai phép đo khác cảnh và phần mềm.

**AI tạo lưới nhanh nhưng chưa tạo tài sản hoàn chỉnh.** Một bài tổng quan nói ba việc vẫn phải làm tay ([arXiv, 2026-05-09](https://arxiv.org/html/2604.23629v2)): dựng lại lưới cho gọn (retopology), trải bề mặt ra ảnh phẳng (UV) và làm vật liệu. Bước bake đang có giúp chuyển chi tiết sang lưới sạch (suy luận).

## 2. Sáu trang ấn tượng, mỗi trang một kỹ thuật đáng học

Các số dưới đây đều là tự báo cáo và đã được đối chiếu với chữ trên trang gốc.

| Trang | Kỹ thuật đáng học | Kết quả được nêu |
| --- | --- | --- |
| [Aether 1](https://tympanus.net/codrops/2025/08/06/building-aether-1-sound-without-boundaries/), 2025-08-06 | Vật có xoay thì chỉ bake AO (bóng ở khe kẽ). Phần kính dùng matcap: ảnh quả cầu có sẵn ánh sáng, dán lên vật thay cho tính đèn | 60 khung/giây trên iPhone SE 2020; hiệu ứng chất lỏng chạy ở 7,5% độ phân giải |
| [Brice Deguigne](https://tympanus.net/codrops/2026/11/25/brice-deguigne-3d-portfolio/), 2026-11-25 | Phòng đứng yên thì bake toàn bộ ánh sáng, rồi chia bốn mức chất lượng theo GPU | Tải ban đầu giảm từ 8,8 MB còn khoảng 3 MB |
| [Clipo](https://tympanus.net/codrops/2026/12/23/clipo/), 2026-12-23 | Gửi "công thức" JSON từ Blender, trình duyệt tự dựng lại hình | Cảnh đầu trang chỉ 63 KB sau nén gzip |
| [Emotion Agency](https://tympanus.net/codrops/2026/12/18/emotion-agency/), 2026-12-18 | Biên dịch shader trước khi cho xem | Thời gian chờ liên kết shader giảm từ 1.555 ms còn 1,5 ms trong một lần đo |
| [What the Rain Saw](https://tympanus.net/codrops/2026/12/02/what-the-rain-saw/), 2026-12-02 | Thử hiệu ứng trên máy yếu trước khi chốt | Ban đầu khoảng 14 khung/giây ở 720p trên GPU Intel tích hợp; GPU Adreno 610 mất ngữ cảnh WebGL (trình duyệt thu lại quyền vẽ) |
| [Bruno Simon](https://www.awwwards.com/brunos-portfolio-case-study.html), 2026-03-11 | Tiền tố trong tên vật thể Blender là chỉ dẫn cho mã | Không có số đo tốc độ; [README](https://github.com/brunosimon/folio-2025) dặn nén sau khi xuất, không nén lúc xuất |

What the Rain Saw gần giống quy trình của nhóm nhất. Thành phố được dựng bằng script Python qua Blender MCP với Claude, rồi bake ánh sáng trong Cycles.

Hai trang 3D thắng giải năm của Awwwards là Lando Norris và Messenger ([Awwwards](https://www.awwwards.com/annual-awards/winners)). Bảng trên bỏ qua chúng vì không tìm thấy tài liệu kỹ thuật của người làm.

## 3. So với skill hiện tại: nền đúng, vài điều đã cũ, tám điều còn thiếu

Bản được so là [skill `asset-design-3d-object`](../../../.agents/skills/asset-design-3d-object/SKILL.md).

### Những điều được xác nhận

- Gộp AO, độ nhám và độ kim loại vào ba kênh của một ảnh: [Shopify](https://help.shopify.com/en/partners/resources/creating-3d-models) yêu cầu đúng cách xếp này.
- Chỉ vẽ khi có thay đổi: vòng lặp vẽ liên tục là thứ hao pin nhất ([pmndrs](https://github.com/pmndrs/react-three-fiber/blob/master/docs/advanced/scaling-performance.mdx)).
- Tone mapping (cách quy đổi độ sáng ra màn hình): chọn Neutral cho màu đậm, vì AgX làm nhạt màu ([model-viewer](https://modelviewer.dev/examples/tone-mapping), do người thiết kế Neutral viết). Một họa sĩ lại thấy AgX tự nhiên hơn ([Julia Moller](https://sites.google.com/view/juliamoller/blog/colour-accuracy)).
- Bỏ tán xạ dưới bề mặt khỏi tệp: phần mở rộng này vẫn là bản nháp đầu ([danh mục glTF](https://github.com/KhronosGroup/glTF/blob/main/extensions/README.md)).

### Những điều đã cũ vì phiên bản Three.js

Skill được thử với bản 0.170.0, ra ngày 2024-10-31. Bản mới nhất là 0.188.0, ra ngày 2026-12-21 ([npm](https://registry.npmjs.org/three)). Các thay đổi dưới đây lấy từ [hướng dẫn nâng cấp của Three.js](https://github.com/mrdoob/three.js/wiki/Migration-Guide).

| Điểm trong skill | Thay đổi | Việc cần làm |
| --- | --- | --- |
| Kim loại thiếu environment map (ảnh môi trường để phản chiếu) thì đen | Từ r188, đèn phủ đều (ambient, hemisphere) cũng tạo phản chiếu, nên kim loại không còn đen khi có chúng | Vẫn dùng environment map; giảm đèn phụ nếu quá sáng |
| Độ đậm của AO đã bake | Từ r188, AO yếu đi rõ trên bề mặt sáng và kim loại | Bake lại hoặc làm đậm ảnh AO; không tăng `aoMapIntensity` quá 1 |
| So trang với ảnh Blender | Phản chiếu đổi ở r181 và r187; `RoomEnvironment` đổi ở r183 | So ảnh lại sau mỗi lần nâng cấp |
| AO là tùy chọn | r188 gỡ các bộ tính AO theo màn hình như `GTAOPass` khỏi phía WebGL | Ưu tiên AO đã bake |

Meshopt (cách nén lưới) có một bẫy. Blender 5.3 có hai kiểu, EXT (mặc định) và KHR ([mã nguồn Blender](https://github.com/blender/blender/blob/blender-v5.3-release/scripts/addons_core/io_scene_gltf2/__init__.py)). Three.js chỉ đọc kiểu KHR từ r183 ([mã nguồn Three.js](https://github.com/mrdoob/three.js/blob/r183/examples/jsm/loaders/GLTFLoader.js)). Trang ghim ở 0.170 phải giữ EXT.

### Những điều còn thiếu, theo thứ tự ưu tiên

1. **Bộ nhớ GPU của ảnh.** WebP chỉ giảm dung lượng tải. Trên GPU, ảnh WebP, PNG hay JPEG đều bung ra đầy đủ ([Don McCurdy](https://www.donmccurdy.com/2024/02/11/web-texture-formats/)). Công thức là rộng × cao × 4 × 1,333 byte. Hệ số 1,333 dành cho mipmap: chuỗi bản thu nhỏ của ảnh, giúp vật ở xa không bị lấm tấm. Một ảnh 2048 × 2048 tốn 22,4 MB ([phép thử nội bộ](../research_notes/Web%203D%20design%20approaches%202026/coordinator_checks.md)).
2. **Ngân sách bằng số.** Với một vật trên web di động, Khronos đề ra tối đa 3 MB, 150.000 tam giác và ảnh 2K. Mục tiêu là dưới 20 draw call, tức số lệnh vẽ gửi tới GPU ([Khronos, 2020](https://github.com/mlimper/3DC-Asset-Creation/blob/main/asset-creation-guidelines/full-version/sec99_PublishingTargets/PublishingTargets.md)). Shopify nêu khoảng 4 MB ([Shopify](https://help.shopify.com/en/partners/resources/creating-3d-models)).
3. **Cách tải.** LCP là thời điểm phần tử lớn nhất trên màn hình hiện ra; mức tốt là 2,5 giây trở xuống. `canvas` không được tính vào LCP, và Chromium bỏ qua phần tử phủ kín màn hình ([web.dev](https://web.dev/articles/lcp)). Vì vậy cần một ảnh tĩnh thật, không phủ kín màn hình. Sau đó tải mã 3D, gọi `compileAsync` và `initTexture` ([Three.js](https://threejs.org/docs/pages/WebGLRenderer.html)), vẽ một khung, rồi mới thay ảnh.
4. **Nút bấm và nút dừng.** Kéo để xoay cần cách thay thế bằng một lần bấm; chỉ có bàn phím là chưa đủ ([WCAG 2.5.7](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)). Chuyển động tự chạy quá 5 giây bên cạnh nội dung khác cần nút dừng ([WCAG 2.2.2](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)).
5. **Số đo cho agent.** Khi có thêm số đo từng bộ phận, điểm giống hình của Opus 5 tăng từ 0,813 lên 0,856 ([3DHarnessBench, 2026-12-08](https://arxiv.org/html/2609.06535)). Ở bài thử khác, chỉ 42,2% kết quả của GPT-6-Astra và 25,6% của Opus-5 đạt mọi tiêu chí ([BlenderWorld, 2026-10-14](https://arxiv.org/html/2610.23986)).
6. **Xử lý khi hỏng.** Khi GPU mất ngữ cảnh, trang nên hiện lại ảnh tĩnh. Tỷ lệ điểm ảnh 2 là mức trần, không phải đích trên điện thoại (suy luận).
7. **Danh sách kiểm vật liệu.** Vát mọi cạnh ([Khronos](https://github.com/mlimper/3DC-Asset-Creation/blob/main/asset-creation-guidelines/full-version/sec03_Geometry/Geometry.md)). Giữ màu gốc trong khoảng 30-243, độ kim loại là 0 hoặc 1, và không bake AO giữa hai bộ phận di chuyển so với nhau ([Khronos](https://github.com/mlimper/3DC-Asset-Creation/blob/main/asset-creation-guidelines/full-version/sec05_MaterialsAndTextures/MaterialsAndTextures.md)).
8. **KTX2 khi có nhiều ảnh lớn.** KTX2 là định dạng ảnh giữ nguyên dạng nén trên GPU. Tùy chọn sẵn trong Blender chưa dùng được ngay (xem phép thử dưới).

### Phép thử KTX2 trên máy nội bộ

Phép thử dùng Blender 5.3.1, Three.js 0.170.0, một quả cầu và hai ảnh 2048 × 2048 ([ghi chú kiểm tra](../research_notes/Web%203D%20design%20approaches%202026/coordinator_checks.md)).

| Cách xuất | Dung lượng tệp | Bộ nhớ GPU mỗi ảnh | Thời gian tải, đo một lần |
| --- | --- | --- | --- |
| PNG | 1.388.016 byte | 22,4 MB (tính) | 53 ms |
| WebP | 738.228 byte | 22,4 MB (tính) | 46 ms |
| KTX2, bật nén và tắt ảnh dự phòng | 2.004.824 byte | 4,2 MB (đọc từ ảnh đã nạp) | 321 ms, gồm khởi động bộ giải mã |

KTX2 giảm bộ nhớ khoảng 5 lần. Tuy vậy, ảnh do Blender ghi chỉ có một mức mipmap, và Three.js không tự tạo thêm được cho ảnh nén. Vì vậy quả cầu bị lấm tấm. Bản PNG vẫn nằm trong tệp dù đã tắt dự phòng. Nếu có đủ mipmap, mức giảm bộ nhớ còn khoảng 4 lần (phép tính của báo cáo này).

### Tệp `king.glb` của DemoGold vượt ngân sách

**Trang đang chạy không tải tệp này.** Trang dựng quân vua bằng mã Three.js, nên đây là nhận xét về tệp xuất, không phải lỗi của trang.

| Mục | `king.glb` ([ghi chú](../research_notes/Web%203D%20design%20approaches%202026/coordinator_checks.md)) | Mức [Khronos](https://github.com/mlimper/3DC-Asset-Creation/blob/main/asset-creation-guidelines/full-version/sec99_PublishingTargets/PublishingTargets.md) | Kết quả |
| --- | --- | --- | --- |
| Tam giác | 107.776 | 150.000 | Đạt |
| Dung lượng | 4.451.612 byte | 3 MB | Vượt |
| Ảnh lớn nhất | 2048 × 4096 | 2K | Vượt |
| Bộ nhớ GPU của ảnh | 123 MB (tính) | Không có mức chính thức | Hai ảnh lớn chiếm 44,7 MB mỗi ảnh |

Nếu giảm hai ảnh lớn xuống 1024 × 2048, tổng còn khoảng 56 MB (phép tính của báo cáo này).

## 4. Khuyến nghị: sửa quy trình trước, thêm công nghệ sau

Hãy hỏi trước: 3D có trả lời câu hỏi nào của người xem không? Trong thử nghiệm của Baymard, 83% người dùng không thử chế độ xem 360 độ ([Baymard](https://www.baymard.com/ecommerce-design-examples/video-and-360-views)). Đừng giấu thông tin quan trọng trong vật thể 3D.

| Mức | Việc | Lý do |
| --- | --- | --- |
| **Làm ngay** | Thêm bộ nhớ GPU và ngân sách vào bước kiểm tra tệp | Chỉ là phép tính, đã lộ vấn đề ở `king.glb` |
| **Làm ngay** | Thêm ảnh tĩnh, biên dịch shader trước, nút xoay và nút dừng | Hiện nhanh hơn, dễ tiếp cận hơn, không cần thư viện mới |
| **Làm ngay** | Đưa agent số đo thật, ảnh từ góc cố định và phép kiểm bằng số | Điểm tăng trong 3DHarnessBench |
| **Làm ngay** | Ghi phiên bản Three.js cạnh từng quy tắc về ánh sáng trong skill | Một số quy tắc đúng ở 0.170 nhưng đã khác ở r188 |
| **Khi cần** | Nâng Three.js lên r180, rồi r187, so ảnh ở mỗi bước; xét r188 sau khi kiểm AO | Làm trang mới hoặc cần tính năng mới. [Hướng dẫn nâng cấp](https://github.com/mrdoob/three.js/wiki/Migration-Guide) khuyên đi khoảng 10 bản mỗi lần |
| **Khi cần** | KTX2 có đủ mipmap, tạo bằng glTF-Transform với KTX-Software hoặc gltfpack | Có nhiều ảnh 2K. Đường này chưa được thử |
| **Khi cần** | AI tạo 3D từ ảnh, làm nguồn chi tiết để bake | Hình hữu cơ mà script làm kém |
| **Khi cần** | Chuỗi ảnh dựng từ Cycles | Phải đúng vẻ Cycles, không cần xoay tự do |
| **Khi cần** | WebGPU và TSL, có đường lùi WebGL 2 | Cần rất nhiều hạt hoặc ánh sáng động |
| **Khi cần** | Splat làm nền, lưới 3D làm vật chính | Có nơi chốn thật để chụp |
| **Bỏ qua** | KTX2 xuất thẳng từ Blender 5.3.1 | Thiếu mipmap nên ảnh bị lấm tấm |
| **Bỏ qua** | Chuyển sang Spline | Nhóm đã viết script; Spline thêm phí và ràng buộc |
| **Bỏ qua** | Mô hình mở Hunyuan3D-2.1 cho trang công khai | [Giấy phép](https://huggingface.co/tencent/Hunyuan3D-2.1/raw/main/LICENSE) loại trừ EU, Anh và Hàn Quốc |
| **Bỏ qua** | Chiếm quyền cuộn trang | Đa số người thử bị mất phương hướng ít nhất ở mức nhẹ ([NN/g, 2023](https://www.nngroup.com/articles/scrolljacking-101/)) |

Mô hình AI mở TRELLIS.2 đòi ít nhất 24 GB bộ nhớ GPU ([Microsoft](https://github.com/microsoft/TRELLIS.2)), nhiều hơn card RTX 3060 12 GB. ComfyUI có bản nhẹ hơn ([ComfyUI](https://docs.comfy.org/tutorials/3d/trellis2)), chưa được chạy thử ở đây.

Script Python chạy nền nên vẫn là cách chính, vì dễ xem lại và chạy lại (suy luận). Blender MCP hợp để khám phá, nhưng nó chạy mã do AI viết mà không chặn việc xóa hoặc gửi dữ liệu ([Classmethod](https://dev.classmethod.jp/en/articles/claude-blender-connector-desktop-and-code/)). Hãy chạy nó trong môi trường tách riêng.

## 5. Giới hạn và những điều chưa kiểm chứng

- **Phép thử KTX2 rất hẹp:** một máy, một trình duyệt, ảnh nhân tạo, một lần đo. Vân đá thật có thể nén khác.
- **Chưa đo trên điện thoại thật.**
- **Bảng Khronos có từ năm 2020** và được đọc qua một bản sao. Chưa tìm thấy mức bộ nhớ GPU chính thức nào.
- **Chưa có bài thử đúng model đang dùng.** Các bài thử agent đo Opus 5, không đo Opus 5.6. Cũng chưa có bài so MCP với script chạy nền.
- **Chưa kiểm lại** gói giá, tốc độ splat và phiên bản các dịch vụ AI.
- **Chưa rõ 3D trang trí có tăng hiệu quả trang hay không.** Không tìm thấy thử nghiệm có đối chứng nào.
