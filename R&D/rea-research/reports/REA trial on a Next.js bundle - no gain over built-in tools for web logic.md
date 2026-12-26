# Thử REA trên một web app Next.js: không hơn công cụ có sẵn khi đọc logic web

**Trên bản build của app YGZ client, agent chỉ dùng công cụ có sẵn đã đúng 9 và 10 trên 10 câu. Agent dùng thêm REA cũng đúng 9 và 10 trên 10 câu, nhưng tốn nhiều hơn.** Phép thử không đạt ngưỡng đã đặt trong [báo cáo nghiên cứu](<REA reads bundles and apps well but not web style - pilot it in a container.md>). Vì vậy kết luận cho phần logic web chuyển từ Pilot thành **Borrow**: không cài REA, chỉ mượn cách làm. Phần phân tích app (Electron, Android, .NET, file nhị phân) chưa được thử.

Ngày 24/12/2026. Claude Code (`claude-opus-5-6`, effort không rõ) ra đề, chấm và viết báo cáo.

## Cách thử

- **Đối tượng.** `apps/client` của YGZ (Next.js 14.2.14) tại commit `b144931`. App được build trong Docker, không có source map. Agent chỉ nhận JavaScript, CSS và HTML đã build: 117 file, 2,97 MB.
- **Câu hỏi.** [10 câu về logic](../trial/questions.md). [Đáp án và cách chấm](../trial/answer-key.md) lấy từ mã nguồn và chốt trước khi chạy.
- **Lượt A.** Hai agent dùng lệnh thường như grep, sed, Python và Node.
- **Lượt B.** Hai agent dùng thêm REA 7.2.0 và Wakaru 1.14.0 trong container Linux x64 không có mạng.
- **Model.** Cả bốn agent dùng `claude-sonnet-5-6`. Effort: không rõ.
- **Kiểm tra độc lập.** Tôi đọc lại mọi lệnh của bốn lượt. Không lượt nào mở mã nguồn, đáp án hoặc thư mục của lượt khác. Lượt B1 có đọc một file kết quả công cụ của chính nó, do host lưu ngoài thư mục.

Câu 10 là câu bẫy: chỉ server mới biết đáp án. Cả bốn lượt đều nói đúng là không trả lời được.

## Kết quả

| | Đúng | Token xử lý | Chi phí ước tính | Thời gian |
| --- | --- | --- | --- | --- |
| A1, có sẵn | 9/10 | 2.737.128 | 0,84 USD | 3 phút 16 giây |
| A2, có sẵn | 10/10 | 2.905.474 | 0,88 USD | 3 phút 23 giây |
| B1, thêm REA | 9/10 | 3.555.377 | 1,02 USD | 5 phút 51 giây |
| B2, thêm REA | 10/10 | 3.878.157 | 1,00 USD | 5 phút 50 giây |

Trung bình lượt B tốn nhiều hơn khoảng 32% token, 17% chi phí và 76% thời gian. Phần lớn token là đọc lại từ cache. Chi phí tính theo giá Sonnet 5.6, với giá ghi cache là 1,25 lần giá đầu vào.

A1 và B1 mất điểm ở câu 5, cùng một lỗi. Hai bài nói trang kết quả thanh toán tự chuyển trang sau 10 hoặc 5 giây. Trong mã nguồn, biến bật bộ đếm không bao giờ thành `true`, nên việc này không xảy ra. B2 phát hiện đúng điều đó. A2 không nhắc tới. Chi tiết này nằm ngoài các ý chính của đáp án, nhưng quy tắc chấm cho 0 điểm nếu bài nói sai mà chắc chắn.

## So với ba điều kiện đạt

| Điều kiện | Kết quả |
| --- | --- |
| Lượt B đúng hơn ít nhất 2 câu | Không đạt: chênh lệch 0 câu |
| Mọi câu của lượt B có bằng chứng, không có câu sai mà chắc chắn | Không đạt: B1 sai một chi tiết ở câu 5 |
| Xóa xong, máy không còn thay đổi | Đạt với image, container và volume. Xem phần dọn dẹp |

## Phần nào của REA có ích

- **Có ích: `recover-javascript-sources`.** Lệnh này gọi Wakaru để tách và định dạng lại từng module. Cả hai lượt B dùng nó cho phần lớn câu trả lời. Lợi ích này đến từ Wakaru, không phải từ phần phân tích của REA.
- **Không có ích: `analyze-javascript-application`.** Lệnh chạy trên cả site và tạo file 127,6 MB. Trong đó không có endpoint `/api/v1/baskets` nào, dù mã có 10. Danh sách route có 15 mục, còn app có 23 trang. Kết quả có ghi rõ là chưa đầy đủ do giới hạn tài nguyên mặc định. Tôi chưa thử nâng các giới hạn đó.
- **Lỗi gặp phải.** Một lần gọi `recover-javascript-sources` với 11 file kèm theo bị lỗi. Chạy từng file thì được.

## Giới hạn

- **Bài thử có thể quá dễ.** Lượt A đã đúng 9 đến 10 câu, nên lượt B gần như không còn chỗ để hơn. Kết quả cho thấy REA không cần thiết với loại bundle này. Nó không chứng minh REA vô ích với mã bị làm rối mạnh.
- Chỉ có một app và hai lượt cho mỗi bên.
- Không lượt nào dùng trình duyệt, khác với kế hoạch ban đầu. App cần backend mới có dữ liệu.
- Tôi vừa ra đề, vừa chấm, và biết bài nào dùng REA.
- App YGZ giữ nguyên nhiều chuỗi dễ tìm, như tên action, log và thông báo lỗi. App khác có thể khó hơn.

## Cách chạy lại

Dùng [Dockerfile của REA](../trial/rea.Dockerfile) và [Dockerfile của app](../trial/ygz-client.Dockerfile). Đưa cho mỗi agent file câu hỏi, thư mục `.next/static` và HTML đã build. Bài làm của bốn lượt: [A1](../trial/answers/a1.md), [A2](../trial/answers/a2.md), [B1](../trial/answers/b1.md), [B2](../trial/answers/b2.md).

## Dọn dẹp

Image, container và volume Docker giống hệt trước khi thử. Các mục cache build do phép thử tạo ra đã được xóa theo từng ID, không đụng cache của dự án khác. Không có gì được cài lên Windows.

## Kết luận

**Borrow cho logic web.** Khi cần đọc logic của một web, làm theo thứ tự này:

1. Tải các file JavaScript mà trình duyệt nhận được, rồi tìm theo chuỗi như đường dẫn API, thông báo lỗi và tên action.
2. Trả lời kèm tên file và đoạn mã làm bằng chứng. Ghi riêng phần suy luận và phần chỉ server mới biết.
3. Nếu mã quá khó đọc, thử Wakaru một mình trước khi nghĩ tới REA. Tôi chưa thử Wakaru riêng.

**Phân tích app chưa có kết luận.** Chỉ thử REA cho phần này khi bạn có một app Electron, APK hoặc file nhị phân cần phân tích.

**Điều có thể đổi kết luận.** Một bundle mà công cụ có sẵn trả lời sai nhiều câu, hoặc một bản REA phân tích được endpoint đầy đủ với giới hạn mặc định.
