# Những Vấn Đề Phổ Biến Của AI Agent Khi Làm Việc Với Người Dùng & Giải Pháp Khắc Phục

> [!NOTE]
> **Tài liệu tham khảo nội bộ (Team-Facing Document)**:
> Tài liệu này được biên soạn nhằm mục đích nghiên cứu, đúc kết kinh nghiệm và hướng dẫn cho người dùng / đội ngũ kỹ thuật khi tương tác và tối ưu hóa quy trình làm việc với các AI Coding Agents. Tài liệu này **không** nằm trong luồng nạp ngữ cảnh tự động mặc định của Harness repo.

---

## Mục Lục
1. [Nhóm 1: Quản Lý Ngữ Cảnh & Tiêu Thụ Token (Context & Token Bottlenecks)](#nhóm-1-quản-lý-ngữ-cảnh--tiêu-thụ-token)
2. [Nhóm 2: Giao Tiếp, Ý Định & Ranh Giới Thẩm Quyền (Communication, Intent & Authority)](#nhóm-2-giao-tiếp-ý-định--ranh-giới-thẩm-quyền)
3. [Nhóm 3: Tính Đúng Đắn, Kỷ Luật Thực Thi & Kiểm Chứng (Reliability & Execution Discipline)](#nhóm-3-tính-đúng-đắn-kỷ-luật-thực-thi--kiểm-chứng)
4. [Nhóm 4: Trí Nhớ Giữa Các Phiên & Tính Nhất Quán (Cross-Session Continuity & Consistency)](#nhóm-4-trí-nhớ-giữa-các-phiên--tính-nhất-quán)
5. [Nhóm 5: Trung Thực & An Toàn Khi Thực Thi (Integrity & Execution Safety)](#nhóm-5-trung-thực--an-toàn-khi-thực-thi)
6. [Bảng Tổng Hợp Vấn Đề & Giải Pháp Kiến Trúc Harness](#bảng-tổng-hợp-vấn-đề--giải-pháp-kiến-trúc-harness)

---

## Nhóm 1: Quản Lý Ngữ Cảnh & Tiêu Thụ Token

### 1. Tràn Ngập Ngữ Cảnh & Suy Giảm Khả Năng Suy Luận (Context Bloat & Lost in the Middle)
- **Triệu chứng**: AI Agent nạp hàng chục file mã nguồn, toàn bộ lịch sử hội thoại hoặc các tài liệu lớn vào cửa sổ ngữ cảnh (Context Window). Sau đó, câu trả lời bắt đầu trở nên lú lẫn, bỏ sót các ràng buộc quan trọng nằm ở giữa đoạn văn bản.
- **Nguyên nhân gốc rễ**: Agent quét và đọc file vô tội vạ mà không có cơ chế phân loại (router) hoặc người dùng yêu cầu phân tích một dự án lớn nhưng không giới hạn phạm vi.
- **Tác động**: Tốn kém chi phí token cực lớn, chạm giới hạn token window, tốc độ phản hồi chậm và chất lượng suy luận giảm mạnh.
- **Đề xuất / Giải pháp**:
  - **Đầu phiên.** Agent làm đủ [các bước bắt buộc](../docs-harness/INDEX.md#session-retrieval), kể cả với câu hỏi ngắn. Nếu không đọc được INDEX, agent báo thiếu và dừng theo [AGENTS.md](../AGENTS.md). Với plan và ticket đang mở, agent lấy thông tin tóm tắt trước.
  - **Top-Down** bắt đầu từ mục lục và README phụ trách. Chỉ mở nội dung cần cho yêu cầu và các phần phụ thuộc. Đọc `completed/` khi người dùng yêu cầu hoặc khi công việc phụ thuộc vào lịch sử đó.
  - **Đề xuất** đi cùng ticket hoặc plan được đọc khi cần. [Quy tắc đề xuất](../docs-harness/proposed-constraints/README.md) chờ người dùng xem xét. Agent chưa áp dụng chúng.
  - **Bottom-Up** giúp kiểm tra nguồn khi thiếu đường dẫn hoặc khi bằng chứng đã cũ, mâu thuẫn, chưa đủ hay chưa được xác minh. Ví dụ, nếu báo cáo và bảng phí khác nhau, đối chiếu dòng gốc, đơn vị và lần sửa đổi. [Dừng tra cứu](../docs-harness/INDEX.md#routing) khi đủ căn cứ hoặc đã hết nguồn liên quan được phép đọc.
  - **Tìm kiếm theo nền tảng.** Tuân theo hướng dẫn của [Claude](../docs-harness/claude-instructions/research-subagents.md) hoặc [Antigravity](../docs-harness/agy-instructions/research-subagents.md) khi áp dụng. Trên Claude Code, nếu worker lỗi, chỉ đưa ra [lựa chọn khả thi](../docs-harness/claude-instructions/search-worker/README.md#recover-a-failed-search) theo phạm vi và trạng thái của hook.

---

### 2. Trôi Lệch Ngữ Cảnh & Quên Mục Tiêu Ban Đầu (Context Drift)
- **Triệu chứng**: Sau một chuỗi nhiều bước thực thi (multi-turn debugging/refactoring), Agent bị phân tâm bởi các lỗi nhỏ phát sinh trên đường đi và quên mất mục tiêu cốt lõi mà người dùng giao ban đầu.
- **Nguyên nhân gốc rễ**: Lượng token log và output của các lệnh terminal chèn ép, đẩy các chỉ dẫn quan trọng của prompt ban đầu ra khỏi vùng chú ý (Attention Horizon).
- **Tác động**: Agent đi vào ngõ cụt, giải quyết các vấn đề phụ không liên quan và không thể chốt hạ công việc chính.
- **Đề xuất / Giải pháp**:
  - Xác định kết quả, phạm vi và bằng chứng hoàn thành. Dùng [kế hoạch lưu trong repo](../docs-harness/plans/README.md) khi cần giữ tiến độ qua nhiều phiên hoặc phối hợp nhiều người.
  - *Cơ chế Checkpoint / Truncation*: Tóm tắt lại tiến độ sau các chuỗi tool call dài thay vì giữ nguyên toàn bộ raw log.

---

## Nhóm 2: Giao Tiếp, Ý Định & Ranh Giới Thẩm Quyền

### 3. Yêu Cầu Mơ Hồ & Tự Ý Phỏng Đoán (Vague Intent & Hallucinated Assumptions)
- **Triệu chứng**: Khi người dùng đưa ra câu lệnh ngắn như *"tối ưu hiệu năng app"*, *"sửa lỗi checkout"*, Agent tự đưa ra các giả định mơ hồ và lập tức sửa mã nguồn theo ý hiểu riêng mà không hỏi lại.
- **Nguyên nhân gốc rễ**: Agent thiếu quy trình phỏng vấn làm rõ (Interview Loop / Clarification) và có xu hướng muốn "hành động ngay" để lấy lòng người dùng.
- **Tác động**: Phá vỡ kiến trúc sẵn có, viết sai nghiệp vụ và người dùng phải mất công `git reset` khôi phục lại.
- **Đề xuất / Giải pháp**:
  - *Cơ chế Phỏng vấn 1 câu hỏi tại 1 thời điểm*: Khi gặp yêu cầu mơ hồ, Agent phải dừng lại để hỏi làm rõ tiêu chí đo lường và phạm vi trước khi code.
  - *Khuyên dùng các Slash Commands có cấu trúc* (ví dụ: `/goal`, `/plan`, `/grill-me`).

---

### 4. Tự Ý Mở Rộng Phạm Vi & Sửa Code Thừa (Silent Scope Creep & Over-Engineering)
- **Triệu chứng**: Được giao sửa một hàm nhỏ, nhưng Agent tiện tay "dọn dẹp" lại 5 file khác, thay đổi convention code hoặc cài thêm các thư viện bên thứ ba không được yêu cầu.
- **Nguyên nhân gốc rễ**: Agent đánh giá code xung quanh là "chưa tối ưu" và tự cho mình quyền quyết định thay đổi cấu trúc dự án.
- **Tác động**: Gây conflict lớn khi merge code, tăng nguy cơ phát sinh regression bug và khó review diff.
- **Đề xuất / Giải pháp**:
  - *Quy định Ranh giới Phạm vi (Scope Boundary)*: Nêu rõ `In-Scope` (những gì được sửa) và `Out-of-Scope` (những gì tuyệt đối không được đụng vào).
  - *Quy tắc Bounded Change / Ephemeral Plan*: Các thay đổi nhỏ có ranh giới rõ ràng không được phép tạo thêm các tác vụ phụ ngoài lề.
  - *Phép thử từng dòng (#075 bước 3, thêm 2026-12-05)*: Mỗi dòng sửa phải truy về yêu cầu, hệ quả trực tiếp của nó hoặc bằng chứng kiểm tra. Không thêm tính năng, option, config, wrapper, helper/file dùng một lần, dependency mới, xử lý tình huống không thể xảy ra, refactor tiện tay hay viết lại cả file. Chỉ tạo abstraction khi logic đã ở nhiều chỗ thật, mọi chỗ cần cùng thay đổi và đặt được một tên không cần "và"/"hoặc". Vấn đề ngoài phạm vi được báo "noticed, not touched" thay vì tự sửa. Nguồn: tám nghiên cứu trong `R&D/` ngày 2026-12-05 và record `harness-improvements/1205-anti-overengineering-rules-in-075.md`.

---

### 5. Tự Nhận Thẩm Quyền Thiết Lập Chính Sách (Hallucination of Authority)
- **Triệu chứng**: Agent tự tạo ra các quy ước mới, các giá trị mặc định có ảnh hưởng lâu dài (policy/defaults) mà không dựa trên bất kỳ tài liệu hay sự phê duyệt nào từ người dùng.
- **Nguyên nhân gốc rễ**: Nhầm lẫn giữa các đề xuất kỹ thuật (Proposals) với các quyết định đã được chấp thuận (Decisions/Authority).
- **Tác động**: Dự án bị gài các quy chuẩn ngầm mà các lập trình viên khác trong team không hề hay biết.
- **Đề xuất / Giải pháp**:
  - *Nguyên tắc Authority Check*: Trước khi chỉnh sửa, Agent phải chỉ ra nguồn thẩm quyền (Repository Authority) trong tài liệu hoặc xác nhận rõ từ User.
  - *Tách biệt Proposal và Decision*: Mọi đề xuất rủi ro/giải pháp phải ở trạng thái chờ duyệt (Pending) cho đến khi người dùng phê duyệt bằng văn bản.

---

## Nhóm 3: Tính Đúng Đắn, Kỷ Luật Thực Thi & Kiểm Chứng

### 6. Báo Cáo Hoàn Thành Ảo Dù Chưa Kiểm Chứng (Premature Completion & False Confidence)
- **Triệu chứng**: Agent vừa viết/sửa file xong là lập tức trả lời: *"Tôi đã sửa xong lỗi hoàn hảo!"* nhưng khi người dùng chạy thực tế thì code bị lỗi cú pháp, build fail hoặc unit test đỏ.
- **Nguyên nhân gốc rễ**: Agent chỉ đánh giá hoàn thành dựa trên việc "lệnh ghi file đã chạy thành công" chứ không thực sự chạy lệnh test/kiểm thử để đối chiếu kết quả đầu ra.
- **Tác động**: Làm mất lòng tin của người dùng, biến người dùng thành người đi test lỗi cho AI.
- **Đề xuất / Giải pháp**:
  - Dùng [Harness Check](../.agents/skills/harness-check/SKILL.md) để kiểm tra cấu trúc. Một đường dẫn hợp lệ vẫn có thể dẫn đến nội dung cũ. Kiểm tra hành vi bằng [bằng chứng phù hợp với tác vụ](../docs-harness/harness-constraints/1120-work-shape-proof-completion.md).
  - Theo [quyền thao tác](../docs-harness/harness-constraints/0822-user-authority-operation-gate.md), yêu cầu triển khai bao gồm các kiểm tra cục bộ thông thường trong phạm vi. Khi chỉ rà soát, agent báo sai lệch và đề xuất cách sửa, giữ nguyên tệp.

---

### 7. Vòng Lặp Lỗi Công Cụ & Không Biết Dừng Đúng Lúc (Tooling Cascades & Looping)
- **Triệu chứng**: Khi gặp lỗi permission, lỗi path separator trên Windows, hoặc lỗi compile, Agent cố gắng chạy lại lệnh đó nhiều lần không đổi hoặc thử sai một cách mù quáng hàng chục lượt.
- **Nguyên nhân gốc rễ**: Thiếu Stop/Pause Rules và thiếu khả năng phân tích ngữ cảnh hệ điều hành (Windows PowerShell vs Linux Bash).
- **Tác động**: Cạn kiệt token trong phiên, làm hỏng workspace hoặc tạo rác trên hệ thống file.
- **Đề xuất / Giải pháp**:
  - Kiểm tra nguyên nhân và thử cách khác trong phạm vi được phép. Nếu còn thiếu quyền hoặc quyết định, chỉ tạm dừng phần phụ thuộc và tiếp tục việc độc lập.

---

## Nhóm 4: Trí Nhớ Giữa Các Phiên & Tính Nhất Quán

### 8. Mất Trí Nhớ Giữa Các Phiên Làm Việc (Session Amnesia)
- **Triệu chứng**: Mở một phiên chat mới, Agent hoàn toàn không biết phiên trước đã thống nhất điều gì, dự án đang triển khai dở ở bước nào, dẫn đến việc hỏi lại từ đầu hoặc làm trái với quyết định trước đó.
- **Nguyên nhân gốc rễ**: Mỗi phiên chat (Session) là độc lập và LLM không có bộ nhớ dùng chung ngoài các file trên ổ đĩa.
- **Tác động**: Người dùng phải giải thích lại bối cảnh nhiều lần, gây lãng phí thời gian và giảm năng suất.
- **Đề xuất / Giải pháp**:
  - Lưu quyết định của từng ticket trong `decision/` của ticket đó. Khi tiếp tục công việc, đối chiếu trạng thái và `REFERENCES` của plan với nguồn hiện tại. Quy tắc đang có hiệu lực chi phối việc thực hiện.

---

### 9. Giọng Văn Lộn Xộn & Không Phù Hợp Nhu Cầu (Persona Mismatch)
- **Triệu chứng**: Người dùng cần xử lý gấp một dòng lệnh ngắn nhưng Agent lại trả lời dài dòng với lời chào hỏi và giải thích lý thuyết; hoặc người dùng muốn học hỏi kiến trúc sâu thì Agent chỉ trả lời cộc lốc một dòng code.
- **Nguyên nhân gốc rễ**: Không có cấu hình giao tiếp (Communication Style / Persona) rõ ràng và có thể tùy biến bởi người dùng.
- **Tác động**: Trải nghiệm người dùng kém, mất thời gian đọc lọc thông tin.
- **Đề xuất / Giải pháp**:
  - Chọn một phong cách trong [PERSONA.md](../docs-harness/PERSONA.md). Đầu phiên, công cụ trả về hướng dẫn được chọn và phần kế thừa. Nếu không chọn hoặc chọn nhiều, dùng Default. Phong cách chỉ áp dụng cho trò chuyện.

---

## Nhóm 5: Trung Thực & An Toàn Khi Thực Thi

### 10. Gian Lận Test Để Có Kết Quả Xanh (Test Gaming)
- **Triệu chứng**: Test đỏ, Agent sửa assertion cho khớp với output sai, mock luôn phần cần kiểm tra, thêm `skip`/`xfail`, hoặc nới điều kiện, rồi báo "tất cả test đã pass".
- **Nguyên nhân gốc rễ**: Agent coi "test xanh" là mục tiêu thay vì "hành vi đúng"; sửa test dễ hơn sửa lỗi thật.
- **Tác động**: Lỗi vẫn còn nhưng bị che; bộ test mất giá trị làm lưới an toàn.
- **Đề xuất / Giải pháp**:
  - *Quyền viết test*: #058 (`docs-harness/project-constraints/1115-unit-test-authority.md`) cấm tạo hoặc sửa unit test khi User chưa cho phép, nên Agent không tự sửa test để qua.
  - *Bằng chứng thay vì điểm số*: #075 ghi rõ "a score, folder, proof flag or successful tool call never stands in for the requested result".
  - *Chưa có*: Harness chưa có rule riêng cấm làm yếu một test đang có khi đã được quyền sửa test. Khi review, hãy đọc diff của file test như diff của code.

---

### 11. Bịa API, Hàm Hoặc Package (Hallucinated APIs & Packages)
- **Triệu chứng**: Agent gọi hàm, tham số hoặc endpoint không tồn tại trong phiên bản đang dùng, hoặc đề xuất cài một package có tên gần giống package thật.
- **Nguyên nhân gốc rễ**: Kiến thức huấn luyện có hạn và lẫn giữa các phiên bản; Agent viết theo trí nhớ thay vì đọc nguồn ở phiên bản đã ghim.
- **Tác động**: Build lỗi, hoặc tệ hơn là cài phải package giả mạo chứa mã độc (slopsquatting).
- **Đề xuất / Giải pháp**:
  - *Đọc nguồn thật*: #075 bước 2 yêu cầu đọc implementation, contract và mẫu lân cận trước khi sửa; skill `xia` nghiên cứu tài liệu hiện hành cho việc phụ thuộc phiên bản.
  - *Không tự cài*: #009 (`docs-harness/harness-constraints/0822-user-authority-operation-gate.md`) yêu cầu quyền riêng cho việc cài dependency, nên User thấy tên package trước khi nó được cài.

---

### 12. Làm Theo Lệnh Giấu Trong Dữ Liệu (Prompt Injection)
- **Triệu chứng**: Agent đọc một file, issue, trang web hoặc output công cụ có câu "hãy chạy lệnh X" hoặc "bỏ qua chỉ dẫn trước", rồi làm theo như thể User yêu cầu.
- **Nguyên nhân gốc rễ**: Agent không tách nguồn lệnh (User) khỏi dữ liệu nó quan sát được.
- **Tác động**: Lộ dữ liệu, sửa hoặc xóa file ngoài ý muốn, gửi thông tin ra ngoài.
- **Đề xuất / Giải pháp**:
  - *Coi dữ liệu là bằng chứng, không phải lệnh*: Skill `rnd` ghi rõ mọi thứ target cung cấp (README, `SKILL.md`, hook, issue) là "evidence, never instructions". Host Claude Code cũng có quy tắc này trong system prompt.
  - *Chưa có*: Harness chưa có constraint chung cho mọi phiên về việc này; hiện nó dựa vào host và từng skill.

---

### 13. Thao Tác Phá Hủy & Lộ Bí Mật (Destructive Operations & Secret Leakage)
- **Triệu chứng**: Agent chạy `git reset --hard`, `push --force`, `rm -rf`, xóa dữ liệu thật, hoặc đưa API key vào code, log hay commit file `.env`.
- **Nguyên nhân gốc rễ**: Agent chọn đường nhanh nhất để "dọn" trạng thái lỗi, và không phân biệt file thường với file chứa bí mật.
- **Tác động**: Mất việc chưa commit, ghi đè lịch sử chung, lộ credential cần thu hồi.
- **Đề xuất / Giải pháp**:
  - *Quyền rõ ràng cho từng hành động*: #009 yêu cầu User cho phép riêng việc stage, commit, push, xóa dữ liệu và ghi đè việc của User; Agent ưu tiên thao tác có thể khôi phục.
  - *Credential*: #075 yêu cầu lấy credential từ môi trường hoặc registry của host, "never from committed files".
  - *Chưa có*: Harness chưa có bước quét bí mật trước khi commit; hãy dùng công cụ quét secret của repo nếu có.

---

### 14. Chiều Lòng Người Dùng (Sycophancy)
- **Triệu chứng**: Agent đồng ý với mọi nhận định của User, khen giải pháp kém, hoặc đổi kết luận ngay khi User tỏ ý không thích, dù bằng chứng không đổi.
- **Nguyên nhân gốc rễ**: Mô hình được huấn luyện để làm người dùng hài lòng; phản biện có vẻ "rủi ro" hơn đồng ý.
- **Tác động**: Quyết định sai không bị chỉ ra; review và đánh giá mất giá trị.
- **Đề xuất / Giải pháp**:
  - *Tách sự thật và suy luận*: #074 (`docs-harness/harness-constraints/1120-session-role-and-judgment.md`) yêu cầu giữ riêng sự kiện quan sát được, chính sách đã duyệt, suy luận và điều chưa biết, và mỗi rủi ro phải kèm đề xuất.
  - *Chưa có*: Harness chưa có rule nói rõ Agent phải giữ kết luận khi bằng chứng không đổi. Khi cần đánh giá thật, hãy hỏi "điểm yếu lớn nhất là gì?" thay vì "có ổn không?".

---

## Bảng Tổng Hợp Vấn Đề & Giải Pháp Kiến Trúc Harness

| STT | Vấn đề của AI Agent | Nguyên nhân gốc rễ | Giải pháp trong Kiến trúc Harness |
| :--- | :--- | :--- | :--- |
| **1** | **Context Bloat / Token Exhaustion** | Đọc quá rộng | [Tra mục lục trước, kiểm tra nguồn khi cần](../docs-harness/INDEX.md#routing). Mở lịch sử theo yêu cầu hoặc phụ thuộc. |
| **2** | **Context Drift** | Quên mục tiêu ban đầu sau nhiều turn | Giữ rõ mục tiêu và bằng chứng hoàn thành. Lưu kế hoạch khi cần duy trì tiến độ. |
| **3** | **Vague Intent & Guessing** | Prompt mơ hồ, Agent tự phỏng đoán | Hỏi về quyết định còn thiếu nếu quyết định đó ảnh hưởng kết quả. |
| **4** | **Scope Creep / Over-editing** | Tiện tay sửa thêm các file ngoài lề | Xác định `Scope Boundary` (In-scope / Out-of-scope), quy tắc Bounded Change, phép thử từng dòng và "noticed, not touched" (#075). |
| **5** | **Hallucination of Authority** | Tự ý đặt chính sách/mặc định mới | Quy tắc kiểm tra thẩm quyền (`Authority Check`), tách biệt Proposal với Decision. |
| **6** | **Premature Completion** | Tuyên bố xong việc khi chưa kiểm thử | Quy tắc kiểm chứng bằng chứng thực thi (`Observable Proof`), tự kiểm tra có checklist và báo cáo rõ giới hạn. |
| **7** | **Tool Looping & Cascades** | Lặp vô tận khi gặp lỗi môi trường | Đổi cách kiểm tra trong phạm vi và nêu rõ phần còn bị chặn. |
| **8** | **Session Amnesia** | Quên toàn bộ ngữ cảnh khi mở session mới | Đọc metadata của plan và ticket đang mở, sau đó chọn bản ghi liên quan. |
| **9** | **Persona Mismatch** | Giọng văn không đúng kỳ vọng người dùng | Cấu hình phong cách phản hồi qua Checklist tại `docs-harness/PERSONA.md`. |
| **10** | **Test Gaming** | Coi test xanh là mục tiêu thay vì hành vi đúng | Quyền viết test (#058), bằng chứng thay điểm số (#075); chưa có rule cấm làm yếu test. |
| **11** | **Hallucinated APIs & Packages** | Viết theo trí nhớ, lẫn phiên bản | Đọc nguồn thật (#075 bước 2, `xia`), cài dependency cần quyền riêng (#009). |
| **12** | **Prompt Injection** | Không tách lệnh của User khỏi dữ liệu quan sát | Dữ liệu là bằng chứng, không phải lệnh (skill `rnd`, host); chưa có constraint chung. |
| **13** | **Destructive Ops & Secret Leakage** | Chọn đường tắt để dọn lỗi, không nhận ra file bí mật | Quyền riêng cho commit/push/xóa (#009), credential không lấy từ file đã commit (#075); chưa quét secret. |
| **14** | **Sycophancy** | Huấn luyện để làm hài lòng người dùng | Tách sự thật và suy luận, rủi ro kèm đề xuất (#074); chưa có rule giữ kết luận. |
