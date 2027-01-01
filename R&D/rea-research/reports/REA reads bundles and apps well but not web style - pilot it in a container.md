# REA đọc tốt mã đóng gói và ứng dụng, nhưng không đọc được style web: nên thử hẹp trong container

> **Cập nhật 24/12/2026:** [phép thử trên một web app](<REA trial on a Next.js bundle - no gain over built-in tools for web logic.md>) cho thấy REA không hơn công cụ có sẵn khi đọc logic web. Kết luận cho phần này chuyển thành Borrow. Phân tích app chưa thử.

**REA (`morluto/rea`, "Reverse Engineer Anything") là một MCP server kiêm CLI chạy trên máy, giúp agent thu bằng chứng từ website, ứng dụng JavaScript/Electron, Android, .NET và file nhị phân.** Ngày 24/12/2026, dự án có 509.647 sao ([GitHub API](https://api.github.com/repos/morluto/rea)), bản npm 7.2.0 ([npm](https://registry.npmjs.org/rea-agents)), giấy phép MIT và mới 8 tháng tuổi. Một bài thử độc lập xác nhận REA dựng lại được cấu trúc một app Electron và đọc đúng hằng số trong một file nhị phân ([jacar.es](https://jacar.es/en/rea-reverse-engineering-mcp-coding-agents/), 18/10/2026, bản 6.7.0). Tôi chưa tìm thấy bài thử độc lập nào cho phần website. Trong năm nhu cầu của bạn, REA mạnh ở logic front-end và phân tích app, yếu ở nhận diện công nghệ, và không làm phần style. Trình duyệt có sẵn của Claude Code đã làm được phần lớn việc xem luồng, công nghệ và style.

Nghiên cứu ngày 24/12/2026 bằng Claude Code (`claude-opus-5-6`, effort không rõ), không dùng subagent. Mã REA đọc tại commit `2dc96f4`, Harness đo tại `1086b28`.

Khuyến nghị: **Pilot: thử REA bằng CLI trong một container Linux dùng xong xóa, chỉ cho logic trong mã đóng gói và app. Không chạy `rea setup`, không đăng ký MCP.**

## REA thu bằng chứng, còn agent phải tự hiểu và viết mã mới

REA phát hành một gói npm tên `rea-agents`, lệnh `rea`, và một skill cho người dùng là `reverse-engineer-anything` ([README](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/README.md)). Sáu skill `rea-*` khác trong repo phục vụ người phát triển REA. Bản 6.7.0 có 207 công cụ MCP và 6 prompt, theo số đếm độc lập ([jacar.es](https://jacar.es/en/rea-reverse-engineering-mcp-coding-agents/)). Bản 7.2.0 chưa được đếm lại.

Cách làm việc gồm ba bước. Bạn đưa đối tượng và câu hỏi. Agent gọi công cụ REA để lấy bản ghi bằng chứng. Agent đọc bằng chứng rồi trả lời hoặc viết mã. REA không trả lại mã nguồn gốc.

| Nhu cầu | REA làm được | REA không làm được | Mức |
| --- | --- | --- | --- |
| Clone logic | Lưu script của trang, dựng đồ thị module, liệt kê route và endpoint có thể có ([hướng dẫn](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/guides/web/browser-observation.md)) | Không thấy mã phía server. Route tìm được chưa chứng minh là chạy được ([route inventory](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/javascript-route-inventory.md)) | Khá |
| Nghiệp vụ, luồng web | Ghi lại một chuỗi thao tác kèm DOM, ảnh chụp và network ([scenario](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/guides/web/browser-scenario-contract.md)) | Không tự rút ra quy tắc nghiệp vụ. Luồng cần đăng nhập phải có tài khoản thử | Trung bình |
| Công nghệ | Nhận 8 tên: webpack, Vite, React, Vue, Next.js, Angular, Svelte, Supabase ([mã nguồn](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/src/domain/webBundleAnalyzerInspection.ts#L655-L695)) | Không có CMS, CSS framework, analytics hay CDN | Yếu |
| Style | Chụp và so sánh ảnh màn hình | Không đọc màu, font, khoảng cách hay design token. Mã nguồn đặt `computedStyles: []` ([dòng 388](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/src/browser/CdpPageCapture.ts#L388)) | Không có |
| Phân tích app | Electron, Android, .NET, file nhị phân ([danh sách](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/reference/supported-targets.md)) | File nhị phân cần thêm Ghidra, IDA hoặc Hopper. Android cần JADX và JDK | Mạnh |

Các mức trong cột cuối là đánh giá của tôi từ tài liệu và mã nguồn. Tôi không chạy REA.

Mã đã nén cũng có giới hạn. REA gọi một công cụ khác là Wakaru để làm mã dễ đọc hơn. Tài liệu ghi rõ tên biến gốc vẫn không khôi phục được ([JavaScript recovery](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/guides/javascript/javascript-recovery.md)).

## Lệnh setup sửa cấu hình toàn máy, còn CLI thì không

`rea setup` thêm MCP server vào `~/.claude.json` hoặc `~/.codex/config.toml`, chép skill vào thư mục người dùng và để lại file `.rea.backup` ([jacar.es](https://jacar.es/en/rea-reverse-engineering-mcp-coding-agents/), bản 6.7.0). Thay đổi này có hiệu lực với mọi dự án trên máy. `rea uninstall` gỡ được. Tôi không thấy tài liệu nào nói REA thêm hook hoặc sửa `AGENTS.md`. Chạy CLI một lần thì không cần đăng ký gì.

Gói 7.2.0 giải nén ra khoảng 210 MB với 11.551 file ([npm](https://registry.npmjs.org/rea-agents)). REA hỗ trợ cả bốn host của Harness: Claude Code, Codex, OpenCode và Antigravity ([cấu hình client](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/getting-started/client-configuration.md)).

Trên Windows 11, REA chạy được nhưng có ba vướng mắc:

- **Phiên bản Node.** REA cần Node `^22.23.4`, `^24.22.1` hoặc từ `26.12.1` ([package.json](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/package.json)). Máy này có Node 24.18.0, nên REA nhiều khả năng từ chối chạy.
- **Làm rõ mã nén.** Chức năng tích hợp Wakaru chỉ có trên Linux x64.
- **Phần web chưa được kiểm chứng trên Windows.** Tài liệu của nhóm công cụ quan sát web lúc chạy ghi rằng họ mới kiểm trên Linux x64 với Chrome 153 và Node 24 ([web runtime](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/guides/web/web-runtime.md)).

Một container Linux x64 tránh được cả ba vướng mắc. Máy đã có Docker 29.7.2.

## Dự án rất sôi động, giấy phép thoáng, nhưng đổi phiên bản quá nhanh

- **Tuổi và nhịp phát hành.** Repo tạo ngày 14/04/2026. Từ 12/07/2026 đến nay có 45 bản phát hành trên GitHub, và số phiên bản lớn đã lên 7 ([releases](https://github.com/morluto/rea/releases)).
- **Số sao.** Một người đánh giá độc lập gọi mức phổ biến này là "unusual" ([jacar.es](https://jacar.es/en/rea-reverse-engineering-mcp-coding-agents/)). Tôi không xác định được sao có tự nhiên hay không, nên không dùng số sao để kết luận.
- **Người kiểm soát.** Repo thuộc một tài khoản cá nhân. Hai người viết khoảng 62% commit trong nhóm 100 người đóng góp nhiều nhất ([contributors API](https://api.github.com/repos/morluto/rea/contributors?per_page=100)).
- **Chuỗi cung ứng.** OpenSSF Scorecard cho 9/10 ([Scorecard](https://api.securityscorecards.dev/projects/github.com/morluto/rea)). Gói npm có chứng thực nguồn gốc. GitHub chưa có cảnh báo bảo mật nào được công bố ([advisories](https://api.github.com/repos/morluto/rea/security-advisories)).
- **Không có sandbox.** REA chạy với quyền của tài khoản đang dùng, và chỉ bản mới nhất được vá lỗi ([SECURITY.md](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/SECURITY.md)).
- **Dữ liệu.** REA nói không tải app của bạn lên đâu cả ([FAQ](https://rea.tools/faq/)). Phần agent đọc vẫn đi tới nhà cung cấp model. Khi ghi lại network, token đăng nhập có thể nằm trong file kết quả.

### Giới hạn pháp lý khi phân tích web hoặc app của người khác

Phần này là thông tin chung, không phải tư vấn pháp lý.

- Luật Sở hữu trí tuệ 2005 bảo hộ chương trình máy tính ở dạng mã nguồn và mã máy ([Điều 22](https://hethongphapluat.com/luat-so-huu-tri-tue-2005/dieu-22)). Sao chép, làm bản phái sinh không phép và vô hiệu hóa biện pháp bảo vệ là hành vi xâm phạm ([Điều 28](https://hethongphapluat.com/luat-so-huu-tri-tue-2005/dieu-28)). Tôi đọc bản 2005. Luật 07/2022/QH15 đã sửa đổi, và tôi chưa đối chiếu câu chữ hiện hành.
- REA không hỗ trợ vượt DRM, vượt đăng nhập, vượt chống bot, hay chép mã và tài sản có bản quyền ([DISCLAIMER](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/DISCLAIMER.md)).
- Điều khoản sử dụng của từng trang có thể cấm thu thập tự động hoặc dịch ngược. Cần đọc trước khi làm.

Cách an toàn hơn là tách hai bước. Trước tiên viết bản mô tả hành vi có bằng chứng. Sau đó viết mã mới từ bản mô tả, dùng hình ảnh và thương hiệu của mình.

## Không công cụ nào phủ cả năm nhu cầu

| Nhu cầu | Lựa chọn gần nhất | Ghi chú |
| --- | --- | --- |
| Logic trong bundle | REA, hoặc [Wakaru](https://github.com/pionxzh/wakaru) cùng Read và Grep | Wakaru nhẹ hơn nhiều, giấy phép Apache-2.0 |
| Luồng web | Trình duyệt có sẵn, [chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) | chrome-devtools-mcp bật thống kê sử dụng theo mặc định |
| Công nghệ | Trình duyệt có sẵn, [wappalyzer-next](https://github.com/s0md3v/wappalyzer-next) | wappalyzer-next dùng GPL-3.0 |
| Style | [dembrandt](https://github.com/dembrandt/dembrandt), [designlang](https://github.com/Manavarya09/design-extract) | Xuất design token từ trang thật, giấy phép MIT |
| Dựng lại cả trang | [ai-website-cloner-template](https://github.com/JCodesMore/ai-website-cloner-template) | Rủi ro bản quyền cao nhất nếu dùng với trang của người khác |
| App và file nhị phân | REA. Nếu chỉ cần file nhị phân: GhidraMCP hoặc IDA Pro MCP | REA phủ rộng hơn |

Tính năng trong bảng là do các dự án tự công bố. Tôi không chạy công cụ nào trong số này.

## Với Harness này, REA chỉ bù hai khoảng trống

Harness có 2.149 file được theo dõi, gồm 1.130 file Markdown, 8 file JavaScript và không có TypeScript (đo ngày 24/12/2026). REA vì thế không phục vụ chính repo này. Nó phục vụ các dự án khác mà bạn dùng Harness để làm.

Tôi đo thử trình duyệt có sẵn trên [react.dev](https://react.dev/) cùng ngày. Một đoạn script chỉ đọc quét 1.715 phần tử. Nó trả về màu chính, font kèm cỡ và độ đậm, độ bo góc, 547 khai báo biến CSS và dấu hiệu của Next.js. Trình duyệt cũng liệt kê được các request của trang.

| Tiêu chí | Kết quả |
| --- | --- |
| Trùng lặp | Trùng với trình duyệt có sẵn ở luồng, công nghệ và style. Phần mới là đồ thị bundle và phân tích app. Tôi chỉ đo trên Claude Code, chưa đo công cụ trình duyệt của Codex, OpenCode và Antigravity |
| Ghi vào máy | `rea setup` ghi cấu hình cấp người dùng. CLI thì không |
| Đọc đầu phiên | Không thấy hook chặn Read hoặc Grep |
| Bốn host | Đều có trong lệnh setup. Tôi chưa thử trên host nào |
| Ngữ cảnh | CLI không thêm gì. MCP đầy đủ khoảng 120 nghìn token nếu host không hoãn tải công cụ, theo [tài liệu REA](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/getting-started/client-configuration.md) |
| Dữ liệu và chuỗi cung ứng | Gói lớn, có chứng thực nguồn gốc, không có sandbox. Cần ghim phiên bản |
| Giấy phép và quản trị | MIT, phụ thuộc chủ yếu vào hai người |

### Phép thử đề xuất

**Đối tượng.** Một web app của bạn, có sẵn mã nguồn để chấm đáp án. Nếu bạn cần phân tích app, thêm một app Electron hoặc APK mà bạn có quyền.

**Các bước.**

1. Viết 10 câu hỏi về logic, kèm đáp án lấy từ mã nguồn. Ví dụ: màn hình nào gọi API nào, giá trị được kiểm tra ra sao.
2. Lượt A: agent chỉ dùng trình duyệt có sẵn, Read và Grep trên bundle đã build.
3. Lượt B: agent dùng thêm CLI `rea-agents@7.2.0` và Wakaru trong container Linux x64. Container chỉ thấy một thư mục đầu vào và một thư mục đầu ra.
4. Chấm hai lượt mà không cho agent xem mã nguồn hoặc đáp án.

**Giới hạn thời gian.** Một phiên làm việc. Dừng nếu dựng container không xong trong phiên đó.

**Giữ tắt.** `rea setup`, plugin, đăng ký MCP, Frida, Chrome cá nhân, tài khoản thật và mọi trang của bên thứ ba.

**Đạt khi** có đủ ba điều:

- Lượt B đúng hơn lượt A ít nhất 2 trong 10 câu.
- Mọi câu trả lời của lượt B dẫn được tới bằng chứng, và không có câu nào sai mà nói chắc chắn.
- Xóa container xong, máy không còn thay đổi nào.

Nếu lượt B chỉ hơn nhờ Wakaru, hãy chọn Wakaru và bỏ REA. Nếu không đạt, chuyển kết luận thành Borrow. Ngưỡng 2 câu là đề xuất của tôi cho một phép thử nhỏ, không phải chuẩn thống kê.

## Kết luận

**Pilot, phạm vi hẹp.** Lý do chính: REA bù đúng hai khoảng trống của Harness là logic trong mã đóng gói và phân tích app. Với luồng, công nghệ và style, trình duyệt có sẵn đã đủ hoặc tốt hơn. Cài REA thường trực cho cả năm nhu cầu sẽ thêm một gói lớn, đổi phiên bản nhanh, mà vẫn thiếu phần style.

**Bước tiếp theo.** Bạn chọn một web app của mình để làm phép thử, và cho phép tải ảnh Node cho Docker, gói `rea-agents@7.2.0` và Wakaru 1.14.0. Tôi sẽ nêu dung lượng từng file trước khi tải.

**Nên mượn dù kết quả thử ra sao.**

- Ghi rõ điều quan sát được, điều suy ra và điều chưa biết, kèm mã bằng chứng.
- Nêu phần chưa thu thập được, không bỏ qua trong im lặng.
- Tách bản mô tả hành vi khỏi bước viết mã.

**Nên tránh.** Gắn công cụ vào Chrome cá nhân, dùng `@latest`, và coi route tìm thấy trong mã là chức năng đang chạy.

**Điều có thể đổi kết luận.** REA thêm phần đọc style hoặc kiểm chứng web trên Windows thì có thể xem lại mức Adopt. Nếu bạn chỉ cần style và luồng web, không cần REA. Khi đó nên thử dembrandt hoặc viết một skill nhỏ dùng trình duyệt có sẵn.

Ghi chú tiếng Anh: [sản phẩm và host](<../research_notes/REA reads bundles and apps well but not web style - pilot it in a container/product-and-hosts.md>), [mức phủ từng nhu cầu](<../research_notes/REA reads bundles and apps well but not web style - pilot it in a container/web-and-app-coverage.md>), [độ trưởng thành và rủi ro](<../research_notes/REA reads bundles and apps well but not web style - pilot it in a container/maturity-licence-risk.md>), [lựa chọn thay thế và độ phù hợp](<../research_notes/REA reads bundles and apps well but not web style - pilot it in a container/alternatives-and-fit.md>).
