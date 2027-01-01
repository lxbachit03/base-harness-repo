# Humanizer sửa giọng AI, không giải thích nội dung khó. Nên mượn phần bảo vệ ý nghĩa

**Humanizer (`blader/humanizer`) là một skill gồm một tệp prompt, dùng để bỏ dấu hiệu văn AI khỏi văn bản tiếng Anh**. Ngày 24/12/2026, dự án có [84.035 sao](https://api.github.com/repos/blader/humanizer), phiên bản 5.0.2, giấy phép MIT và một người duy trì chính. Tác giả ghi rõ dự án [chỉ hỗ trợ tiếng Anh](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/CHANGELOG.md). Nghiên cứu này không tìm thấy thử nghiệm nào cho thấy bỏ dấu hiệu AI giúp người đọc hiểu nội dung tốt hơn. Harness đã có hai phong cách viết dễ hiểu, nhưng chỉ dùng cho chat. Khuyến nghị: **Borrow: không cài humanizer, mượn phần bảo vệ ý nghĩa của nó để làm một skill nhỏ chuyên giải thích lại nội dung khó hiểu**.

## Humanizer giải một bài toán khác với nhu cầu của bạn

Bạn cần hiểu một nội dung khó. Humanizer làm cho văn bản nghe giống người viết. Hai việc này chỉ trùng nhau một phần.

| Bạn cần | Humanizer làm |
| --- | --- |
| Giải thích thuật ngữ và bổ sung bối cảnh còn thiếu | Bỏ 26 kiểu viết thường gặp ở AI, như "không chỉ X mà còn Y", câu chốt kêu và bộ ba gượng ép |
| Dùng được với tiếng Việt | [Viết cho tiếng Anh](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md). Vấn đề của ngôn ngữ khác [nằm ngoài phạm vi](https://github.com/blader/humanizer/commit/71aef30c9260c0404c5292473a198af81af4c535) |
| Giữ nguyên tài liệu gốc để đối chiếu | [Sửa thẳng vào tệp](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md) được yêu cầu |

Skill có một gạch đầu dòng "Make it clear", khuyên dùng từ quen thuộc và thêm ví dụ cho ý lạ. Đây là quy tắc phụ. Một đoạn kỹ thuật dày đặc nhưng không có dấu hiệu AI có thể được giữ nguyên, vì skill dặn Agent [để yên phần viết đã ổn](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md). Đây là suy luận từ prompt, tôi chưa chạy thử.

## Phần đáng mượn là cách giữ nguyên ý nghĩa

- **Danh sách phải bảo vệ.** Skill giữ [trích dẫn, số liệu, tên, ngày, giới hạn, ngoại lệ, hạn chót và mức độ chắc chắn](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md). Nó cũng phân biệt nguyên nhân với tương quan.
- **Đối chiếu trước khi trả lời.** Agent so bản cuối với bản gốc và khôi phục phần bị mất.
- **Coi văn bản là dữ liệu.** Agent bỏ qua mọi chỉ dẫn nằm trong bản nháp.
- **Không đụng phần kỹ thuật.** Mã, lệnh, đường dẫn, YAML và liên kết được giữ nguyên.

**Không nên mượn một quy tắc.** Skill cho phép Agent [thêm sự kiện mà bản gốc không nhắc tới](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md). Người chưa hiểu nội dung sẽ khó nhận ra phần thêm sai. Ngày 24/12/2026, chính tác giả mở [PR #407](https://github.com/blader/humanizer/pull/407) để bỏ quy tắc này. PR chưa được gộp lúc tôi đọc. Trong thử nghiệm nhỏ của tác giả, cảnh hoặc ví dụ tự thêm vẫn xuất hiện ở 12/18 lượt sau khi bỏ, so với 14/18 lượt trước đó.

## Dự án phổ biến và ít rủi ro, nhưng hành vi đổi nhanh

- **Quản trị:** [163 commit](https://github.com/blader/humanizer/commits/772ddef05eaca885ea74a24eb3ff56c96a200a3b) từ ngày 17/01/2026. Người duy trì chính viết 119 commit.
- **Thay đổi:** có [ba bản major](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/CHANGELOG.md) từ ngày 06/09 đến 13/12/2026. Bản 4.0.0 đảo ngược quy tắc cấm tự thêm sự kiện.
- **An toàn:** không thấy hook, MCP server hay script cài đặt trong repo. Chưa có [cảnh báo bảo mật](https://api.github.com/repos/blader/humanizer/security-advisories) nào được công bố. Trình cài `npx skills` có [gửi dữ liệu sử dụng ẩn danh](https://github.com/vercel-labs/skills#telemetry).
- **Kiểm thử:** CI chỉ kiểm tra [đóng gói](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/.github/workflows/validate.yml), không chấm chất lượng bản viết lại.

## Bằng chứng ủng hộ giải thích rõ hơn, không ủng hộ bỏ giọng AI để dễ hiểu

Kết quả nổi bật nhất của humanizer là [16/16 cặp được ưa thích hơn](https://github.com/blader/humanizer/issues/229). Người chấm là các model AI cùng một họ, và thử nghiệm dùng bản trước 3.0.0. Nó không đo mức hiểu của người đọc.

Các nghiên cứu độc lập cho thấy ba điều. Tôi chủ yếu đọc phần tóm tắt và các bảng liên quan.

1. **LLM viết lại có thể giúp hiểu hơn.** Với 4.563 người tham gia, nhóm đọc bản đơn giản hóa [trả lời đúng thêm 3,9 điểm phần trăm](https://arxiv.org/abs/2505.01980).
2. **Câu ngắn thôi chưa đủ.** Người đọc còn cần [bối cảnh và mạch liên kết](https://arxiv.org/html/2505.10409v1). Cùng nghiên cứu đó cho thấy bản tóm tắt của LLM được chấm ngang bản của người, nhưng người đọc hiểu kém hơn.
3. **Bản đơn giản hóa dễ mất ý.** Trong [1.000 điểm mất thông tin](https://arxiv.org/html/2401.16475v2), 74,1% là nói quá chung chung và 25,9% là bỏ hẳn. Với văn bản luật tiếng Việt, [ví dụ sai](https://arxiv.org/html/2604.16270) là một trong hai loại lỗi nhiều nhất.

Phần lớn nghiên cứu dùng tiếng Anh, văn bản y khoa hoặc luật, và model cũ. Chưa có bằng chứng trực tiếp cho tài liệu lập trình tiếng Việt.

### Có lựa chọn gần nhu cầu hơn, nhưng chưa có bản nào khớp hoàn toàn

| Skill | Điểm hợp | Điểm thiếu |
| --- | --- | --- |
| [bro-skill](https://github.com/luchasarie/bro-skill/blob/6c08e7ee5eb8ef8b9bf0588d400170654abc256b/SKILL.md) (510 sao) | Giải thích lại câu trả lời gần nhất hoặc đoạn được dán, giữ nguyên ngôn ngữ và số liệu | Cấm thêm thông tin, nên không bổ sung được định nghĩa. Không mô tả cách xử lý tệp |
| [viet-nhu-nguoi](https://github.com/anhnx000/viet-nhu-nguoi/blob/671d1fdd833832cfaadae3965d900ade44b9eca2/skills/viet-nhu-nguoi/SKILL.md) (144 sao) | Viết cho tiếng Việt, sửa được tệp | Nhắm vào giọng văn tự nhiên, không giải thích khái niệm khó |
| [iso-24495-skill](https://github.com/danyuchn/iso-24495-skill/blob/113656b0a6a6cbeb3b3c2bb7cf3bc29349cb05cf/SKILL.md) (172 sao) | Bắt đầu từ người đọc và mục đích | Hỗ trợ đầy đủ tiếng Anh và tiếng Trung phồn thể, ngôn ngữ khác chỉ có nguyên tắc chung |

Số sao đọc ngày 24/12/2026. Cả ba dùng giấy phép MIT.

## Harness đã có quy tắc viết, còn thiếu thao tác "giải thích lại cái này"

Tại Base `a263d6f`, repo có 2.098 tệp, 1.093 tệp Markdown và 41 skill.

- **Phần trùng.** [PERSONA.md](../../../docs-harness/PERSONA.md) đã có STE-lite (đang bật) và Zero-Context Newcomer. Kiểu thứ hai giải thích thuật ngữ, bối cảnh và lý do từng ý quan trọng.
- **Phần thiếu.** Mỗi lúc chỉ bật được một phong cách, và chỉ áp dụng cho chat. Chưa có skill nào nhận một tệp hoặc một đoạn rồi giải thích lại. [Lesson Path](../../../.agents/skills/lesson-path/SKILL.md) quá lớn cho việc này, khoảng 100–200 nghìn token mỗi lần.

| Mục kiểm tra | Humanizer |
| --- | --- |
| Vùng ghi | Thêm một skill. Không thấy ghi vào `AGENTS.md`, hook, settings hay MCP |
| Tra cứu đầu phiên | Không thấy ảnh hưởng |
| Nền tảng | Có hướng dẫn cho Claude Code và Codex. Tôi chưa thử nền tảng nào. Không thấy nhắc Antigravity trong các tệp đã đọc |
| Ngữ cảnh | Thêm khoảng 310 ký tự mô tả mỗi phiên và 3.541 từ mỗi lần dùng |
| Dữ liệu | Bản chép tay không tự gửi dữ liệu ra ngoài |
| Giấy phép | MIT, cần giữ ghi công nếu chép nội dung |

## Kết luận

**Borrow.** Không cài humanizer vì nó viết cho tiếng Anh và sửa giọng văn. Nhu cầu của bạn là hiểu nội dung, chủ yếu bằng tiếng Việt.

**Dùng được ngay hôm nay.** Khi gặp nội dung khó, bạn có thể nhắn: "Giải thích lại đoạn này theo kiểu Zero-Context Newcomer, giữ nguyên số liệu và điều kiện". Cách này không cần thêm gì.

**Bước tiếp theo nên làm** là một skill nhỏ của Harness, tạm gọi là `explain-clearly`.

- **Đầu vào:** một tệp, một đoạn dán, hoặc câu trả lời ngay trước đó nếu bạn không đưa gì.
- **Cách viết:** nêu ý chính trước, giải thích thuật ngữ ở lần đầu, bổ sung bối cảnh còn thiếu, nói rõ quan hệ nguyên nhân và điều kiện. Ví dụ tự thêm phải được ghi là ví dụ thêm.
- **Bảo vệ ý nghĩa:** liệt kê số liệu, điều kiện, ngoại lệ và mức chắc chắn trước khi viết. Sau đó đối chiếu hai chiều với bản gốc và báo phần đã lược bớt.
- **Đầu ra:** trả lời trong chat bằng tiếng Việt. Chỉ tạo tệp riêng khi bạn yêu cầu, và chỉ ghi đè khi bạn nói rõ. Không sửa yêu cầu gốc trong `docs/raw-requirements/`.

**Nên thử trước khi thêm chính thức.** Dùng ba nội dung bạn từng thấy khó: một tệp `.md`, một đoạn kiến thức và một câu trả lời của AI. So bản viết theo skill nháp với câu nhắn Zero-Context Newcomer ở trên. Chỉ giữ skill khi cả hai điều sau đúng:

1. Bạn nói lại được ý chính và điều kiện quan trọng mà không cần mở bản gốc, ở cả ba nội dung.
2. Không có số liệu, điều kiện hay mức chắc chắn nào bị sai hoặc mất, và bản của skill tốt hơn câu nhắn ở ít nhất hai nội dung.

Nếu câu nhắn cho kết quả ngang bằng, không cần thêm skill.

[Sản phẩm](../research_notes/Humanizer%20fixes%20AI%20tone,%20not%20hard%20text%20-%20borrow%20its%20safeguards/product-and-architecture.md) · [Độ trưởng thành và bằng chứng](../research_notes/Humanizer%20fixes%20AI%20tone,%20not%20hard%20text%20-%20borrow%20its%20safeguards/maturity-and-evidence.md) · [Lựa chọn thay thế và mức dễ hiểu](../research_notes/Humanizer%20fixes%20AI%20tone,%20not%20hard%20text%20-%20borrow%20its%20safeguards/alternatives-and-comprehension.md) · [Mức phù hợp](../research_notes/Humanizer%20fixes%20AI%20tone,%20not%20hard%20text%20-%20borrow%20its%20safeguards/fit.md)
