# Anatomy vẽ rất đẹp và chạy đủ trên Windows: giữ trọn bộ, nhưng chỉ dùng khi cần cho thấy một cơ chế

**Anatomy (`wheresryan22/anatomy`) giúp agent vẽ một ý kỹ thuật thành cỗ máy tương tác nhìn nghiêng, có nút bấm và bản in A4**. Ngày 26/12/2026 nó có 33.131 sao, nhưng mới ra đời ngày 8/10/2026 và không có commit mới từ ngày 18/10/2026 ([API](https://api.github.com/repos/wheresryan22/anatomy)). Giấy phép MIT. Harness đã có skill này từ #245, và bạn đã chọn để agent tự gọi. Lần thử tạo được đủ bốn loại đầu ra trong khoảng 23 phút, tốn khoảng 126.000 token, tính cả phần khởi động Harness.
Khuyến nghị: **Adopt: giữ trọn bộ; dùng cho cơ chế có bộ phận chuyển động, còn quy trình và so sánh thì dùng Visual Explainer**.

## Agent dựng từng khối bằng mã, rồi máy soát từng nét vẽ

Skill gồm một bộ dựng hình, tài liệu theo từng chủ đề và các script kiểm tra. Agent mô tả vật thể bằng mã. Bộ dựng tạo tệp HTML tự chứa, không cần mạng. Script dùng Chrome để soát thứ tự che khuất, nét vẽ bị hở, bàn phím và khổ điện thoại. Phần chạy chỉ cần Node và Chrome ([README](https://github.com/wheresryan22/anatomy/blob/1482e84/README.md)).

## Cả bốn loại đầu ra đều chạy, nhưng hình có hai số không đúng với bạn

Đề thử là giải thích bộ nhớ đệm (cache) của Claude Code bằng một cỗ máy có 12 chốt.

| Tính năng | Kết quả | Bằng chứng |
| :--- | :--- | :--- |
| Hình tương tác, nền sáng và tối | Chạy, 8 phút | Tôi bấm thử: gửi hai lượt, sửa khối 3 thì khối 3, 4, 5 cùng sụt; không lỗi |
| Bàn phím và khổ điện thoại | Chạy | Không phải kéo ngang; chữ số trên máy quá nhỏ ở khổ 390 px |
| Bản in A4, ba kiểu | Chạy sau khi viết thêm script | Nhãn có sẵn chỉ là tiếng Anh; bản tiếng Việt cần script riêng |
| Vật thể xoay được | Chạy, 6 phút | Đạt đủ các bước soát |
| Thành phần React | Chạy, 3 phút | Bấm và bàn phím đều được; phần kiểm tra kiểu dữ liệu chưa chạy được vì thiếu `@types/react` |
| Bộ kiểm thử của dự án | 286 trên 290 đạt | Ba lỗi do phép thử viết cho máy Unix; một lỗi do tiến trình Windows kết thúc sai mã |
| Dựng lại 7 ví dụ có sẵn | Chạy | Ví dụ nặng nhất mất 74 giây |
| Đăng hình lên thư viện chung | Không chạy | Lệnh này đăng công khai |

**Lỗi nội dung.** Hình ghi giá đọc cache là 0,1 lần và cache mất sau 5 phút. Với Opus 5.6, giá đọc là 0,05 lần ([bảng giá](https://platform.claude.com/docs/en/about-claude/pricing)). Với gói thuê bao còn trong hạn mức, cache của cuộc trò chuyện chính sống 1 giờ ([tài liệu](https://code.claude.com/docs/en/prompt-caching)). Bộ soát chỉ kiểm hình vẽ, không kiểm sự thật. Hình càng đẹp thì lỗi này càng dễ được tin.

**Vẫn phải nhìn bằng mắt.** Script buộc sửa ba vòng. Agent tự nhìn và tìm thêm khoảng năm lỗi, như kim đè lên số hoặc số lượt sai trong bản in.

## Dự án nổi tiếng nhưng đang đứng yên

- **57 PR và 19 issue đang mở**, trong đó có các bản sửa cho Windows ([PR](https://github.com/wheresryan22/anatomy/pulls)). Nếu gặp lỗi, ta có thể phải tự sửa.
- **CI chỉ chạy trên macOS** ([ci.yml](https://github.com/wheresryan22/anatomy/blob/1482e84/.github/workflows/ci.yml)).
- **Bộ soát có thể bỏ sót** ống mảnh vẽ sai thứ tự ([#128](https://github.com/wheresryan22/anatomy/issues/128)).
- **`publish.mjs --submit` đăng mã hình, câu lệnh và tên GitHub của bạn lên nơi công khai** ([mã](https://github.com/wheresryan22/anatomy/blob/1482e84/scripts/publish.mjs)). Lệnh có hỏi trước, trừ khi thêm `--yes`.

## Đẹp hơn sơ đồ thường, nhưng chưa chắc dễ hiểu hơn

- Trong thư viện cộng đồng, một hình tốn trung vị 360.000 token (13 hình) và 29,5 phút (16 hình), theo tác giả tự ghi ([thư viện](https://github.com/wheresryan22/anatomy-community)). Lần thử của tôi rẻ hơn.
- Chi tiết thú vị nhưng không liên quan làm giảm nhẹ kết quả học, theo một phân tích gộp 50 nghiên cứu năm 2026 ([EurekAlert](https://www.eurekalert.org/news-releases/1127304)).
- Tôi không tìm thấy nghiên cứu nào so hình nhìn nghiêng với sơ đồ phẳng khi giải thích phần mềm.
- **Nhận xét của agent làm hình, và tôi đồng ý sau khi xem:** một dòng thời gian đơn giản nói nhanh hơn về giá và thời hạn. Cỗ máy chỉ hơn ở một ý: sửa một khối thì mọi khối phía sau mất cache. Người xem phải học trước ý nghĩa của sáu bộ phận.

## Trong Harness: bản đang có chạy được ngay

| Mục | Kết quả |
| :--- | :--- |
| Trùng lặp | Visual Explainer lo sơ đồ, so sánh, review. `asset-design-3d-object` lo mô hình 3D thật. Anatomy lo hình cơ chế dạng nét vẽ |
| Nơi ghi tệp | Chỉ thư mục đầu ra bạn chọn, trừ lệnh đăng công khai |
| Khởi động phiên | Không chặn bước nào |
| Bốn host | Cài được cả bốn; mới chạy trên Claude Code. Môi trường cách ly của Codex có thể chặn Chrome |
| Ngữ cảnh | Mô tả 1.018 ký tự, khoảng 255 token mỗi phiên, dài nhất trong bốn skill của đợt này |
| Dữ liệu | Hình không gọi mạng. Chỉ lệnh đăng mới gửi dữ liệu |
| Giấy phép | MIT |

Tôi chạy thử một script của bản trong Harness trên hình vừa làm. Nó cho đúng kết quả như bản gốc.

## Tích hợp: giữ như hiện nay

Bản trong Harness chỉ thiếu trang ví dụ đã dựng sẵn, bộ kiểm thử và tệp quản lý repo. Ví dụ có thể dựng lại bằng một lệnh. Tôi không đề nghị bỏ thêm phần nào.

| Thay đổi nhỏ, tùy bạn chọn | Lý do |
| :--- | :--- |
| Nhắc agent đối chiếu mọi con số với nguồn trước khi vẽ | Lần thử có hai số không đúng với bạn |
| Thêm bản in có nhãn tiếng Việt | Nhãn gốc viết cứng bằng tiếng Anh |

## Kết luận

**Adopt, giữ trọn bộ.** Skill làm đúng điều nó hứa, chạy tốt trên Windows và tạo hình mà Visual Explainer không làm được. Hãy yêu cầu nó khi cần cho thấy cơ chế, và kiểm lại số liệu trong hình. Xem lại kết luận nếu agent tự gọi nó cho các sơ đồ thông thường, hoặc nếu dự án vẫn đứng yên khi Chrome thay đổi.
