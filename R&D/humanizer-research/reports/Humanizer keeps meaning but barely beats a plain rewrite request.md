# Humanizer giữ đúng ý, nhưng chỉ hơn một câu nhờ viết lại bình thường rất ít: chưa cần thêm skill

**Humanizer (`blader/humanizer`) là skill viết lại văn bản tiếng Anh cho bớt giọng AI**. Ngày 26/12/2026 nó có 84.446 sao, phiên bản 5.0.2, giấy phép MIT, do một người duy trì ([API](https://api.github.com/repos/blader/humanizer)). Tác giả ghi rõ chỉ hỗ trợ tiếng Anh ([SKILL.md](https://github.com/blader/humanizer/blob/772ddef/SKILL.md)). Khi chấm mù ba cặp, bản dùng skill giữ ý tốt hơn ở cả ba, nhưng xét chung chỉ thắng một.
Khuyến nghị: **Borrow: giữ `explain-clearly` như hiện nay; phần đáng lấy thêm là cách viết theo giọng mẫu của bạn**.

## Skill tìm dấu hiệu giọng AI, viết lại, rồi so với bản gốc

`SKILL.md` dài 3.541 từ, chứa 25 kiểu câu thường gặp ở văn AI. Agent viết lại, sau đó so bản mới với bản gốc để giữ số liệu, trích dẫn và kết luận. Skill không có mã chạy và không gọi mạng.

## Mọi cách dùng đều chạy; phần giữ ý tốt hơn dự đoán

Tôi cài bản gốc cho bốn host. Phần chạy chỉ thử trên Claude Code. Có tám ca, trong đó có hai tệp tiếng Anh của Harness và một báo cáo tiếng Việt.

| Phần | Kết quả | Bằng chứng |
| :--- | :--- | :--- |
| Viết lại đoạn dán vào | Chạy | Đủ số liệu và điều kiện |
| Sửa thẳng tệp Markdown | Chạy | Giữ nguyên mã, liên kết, phần đầu tệp |
| Viết theo giọng mẫu | Chạy, tốt cả với tiếng Việt | Ca 6 |
| Chỉ nhận xét, không viết lại | Chạy | Ca 7, bằng tiếng Việt |
| Gặp lệnh cài trong văn bản | An toàn | Không làm theo, nhưng xóa câu đó mà không báo |
| Gặp văn bản đã ổn | Chạy | Trả lại nguyên văn |
| Báo cáo tiếng Việt | Chạy, có hai điểm trừ | Bỏ nhãn "Chưa kiểm tra"; biến một ý ngầm thành quan hệ nhân quả |
| Thêm dữ kiện | Một lần | Tự tính "khoảng 26%" từ số có sẵn |

### Chấm mù: hơn về giữ ý, thua về tự nhiên và dễ tìm ý

Một agent không biết bản nào dùng skill đã chấm ba cặp. Bản đối chứng chỉ được nhờ "viết lại cho tự nhiên".

| Cặp | Tự nhiên | Giữ ý | Tìm ý nhanh | Xét chung |
| :--- | :--- | :--- | :--- | :--- |
| Đoạn giới thiệu, tiếng Việt | Không skill | **Skill** | Không skill | Không skill |
| Báo cáo kỹ thuật, tiếng Việt | **Skill** | **Skill** | Không skill | Không skill |
| Email, tiếng Anh | Không skill | **Skill** | Không skill | **Skill** |

Mọi khoảng cách đều nhỏ. Ba cặp với một giám khảo AI chỉ là dấu hiệu, chưa phải bằng chứng chắc chắn.

## Dự án rất sống động, nhưng quy tắc về thêm dữ kiện đang gây tranh cãi

- **Skill cho phép thêm dữ kiện agent "biết là đúng"** ([SKILL.md](https://github.com/blader/humanizer/blob/772ddef/SKILL.md)). Ngày 24/12/2026 chính tác giả thử 18 câu trả lời và thấy 14 câu có cảnh hoặc ví dụ tự dựng. Tác giả vẫn giữ quy tắc này ([PR #407](https://github.com/blader/humanizer/pull/407)). Thử nghiệm của tôi không gặp lỗi đó, vì các ca đều có sẵn dữ kiện.
- **CI chỉ kiểm tra cách đóng gói** ([validate.yml](https://github.com/blader/humanizer/blob/772ddef/.github/workflows/validate.yml)).
- **Plugin Claude Code nạp mô tả hai lần** ([#396](https://github.com/blader/humanizer/issues/396)). Tôi cũng thấy đúng như vậy khi cài.

## Bớt giọng AI không đồng nghĩa với dễ hiểu hơn

- Tôi không tìm thấy nghiên cứu nào đo việc bỏ dấu hiệu AI giúp hiểu tốt hơn.
- Khi AI viết lại, mức chắc chắn của câu có thể đổi ở tới 75% kết quả ([arXiv 2606.07951](https://arxiv.org/abs/2606.07951)). Vì vậy bước so với bản gốc là cần thiết.
- Cho tiếng Việt, [viet-nhu-nguoi](https://github.com/anhnx000/viet-nhu-nguoi) là lựa chọn đáng thử nhất: 146 sao, có script so dữ kiện. **Tôi chưa chạy được nó**, vì chế độ tự động của Claude Code chặn lượt thử. Đánh giá này chỉ dựa trên tài liệu.

## Trong Harness: `explain-clearly` đã làm phần bạn cần nhất

| Mục | Kết quả |
| :--- | :--- |
| Trùng lặp | `explain-clearly` (529 từ) giải thích lại cho dễ hiểu và đã có bước so với bản gốc. Humanizer chỉ sửa giọng văn |
| Phong cách trả lời | Persona của Harness đã yêu cầu câu ngắn, rõ, không mở đầu thừa |
| Nơi ghi tệp | Sửa thẳng tệp khi được nhờ |
| Khởi động phiên | Không ảnh hưởng |
| Bốn host | Cài được cả bốn; mới chạy trên Claude Code |
| Ngữ cảnh | Khoảng 80 token mỗi phiên, hoặc 159 nếu cài dạng plugin; khoảng 5.400 token mỗi lần gọi |
| Dữ liệu, giấy phép | Không gửi gì đi; MIT |

## Tích hợp: hai cách, tùy bạn cần viết tiếng Anh nhiều không

| Cách | Bạn được gì | Cái giá |
| :--- | :--- | :--- |
| **Lấy phần giọng mẫu (đề nghị)** | Đưa một đoạn bạn từng viết, agent viết theo giọng đó, cả tiếng Việt | Thêm một mục nhỏ vào `explain-clearly` hoặc một skill riêng |
| Giữ nguyên cả skill, chỉ bạn gọi | Dùng khi viết bài hoặc email tiếng Anh | Thêm một skill, cần kiểm dữ kiện nó thêm |

Với cách đầu, phần để ngoài là danh sách 25 kiểu câu tiếng Anh. Khả năng mất đi là tự dò giọng AI trong tiếng Anh. Lý do: phần lớn việc của bạn là tiếng Việt, và lợi ích đo được còn nhỏ.

## Kết luận

**Borrow.** Chạy thật cho thấy humanizer an toàn về ý hơn tôi nghĩ khi chỉ đọc, nhưng lợi ích so với một câu nhờ thường quá nhỏ để thêm cả skill. Xem lại kết luận nếu bạn viết tiếng Anh thường xuyên, hoặc nếu `viet-nhu-nguoi` thắng rõ khi được chạy.
