# MathCAT

*Trang này được dịch bằng máy (AI) và chưa được người dịch kiểm tra. Bản gốc là [bản tiếng Anh](https://github.com/daisy/MathCATForPython/blob/main/readme.md).*

* Tác giả: Neil Soiffer
* Tương thích NVDA: 2025.1 trở lên. Cùng một add-on dùng được cho cả NVDA 32-bit và 64-bit.
* Tải [bản ổn định (0.7.7)][1]
* Tải [bản ứng viên phát hành (0.7.9-rc.1)][2]

MathCAT thay thế MathPlayer vì MathPlayer không còn được hỗ trợ. MathCAT tạo lời đọc và chữ nổi từ MathML. Lời đọc công thức toán do MathCAT tạo ra được bổ sung ngữ điệu để nghe tự nhiên hơn. Có thể điều hướng lời đọc theo ba chế độ với cùng các lệnh như MathPlayer. Ngoài ra, nút điều hướng hiện tại được hiển thị trên màn hình chữ nổi.

Các ngôn ngữ được hỗ trợ: tiếng Trung (giản thể), tiếng Trung (phồn thể), tiếng Anh, tiếng Phần Lan,
tiếng Pháp, tiếng Đức, tiếng Hy Lạp, tiếng Hungary, tiếng Indonesia, tiếng Nhật, tiếng Na Uy, tiếng Ba Tư, tiếng Ba Lan,
tiếng Bồ Đào Nha (Brazil), tiếng Nga, tiếng Tây Ban Nha, tiếng Thụy Điển và tiếng Việt.

Các mã chữ nổi được hỗ trợ: Nemeth, UEB Technical, CMU (Tây Ban Nha/Bồ Đào Nha),
và các chuẩn mã chữ nổi tiếng Pháp, tiếng Nga, tiếng Thụy Điển và tiếng Việt.
Ngoài ra còn hỗ trợ các chuẩn mã chữ nổi Đức/Áo cho cách viết toán ASCIIMath và LaTeX.

Các bản dịch sang ngôn ngữ và mã chữ nổi khác đang được thực hiện.

MathCAT có nhiều tùy chọn cấu hình để điều chỉnh lời đọc, điều hướng và chữ nổi.
Nhiều tùy chọn trong số đó có thể đặt trong hộp thoại cài đặt MathCAT (trong menu Tùy chọn của NVDA).
Để biết thêm về các cài đặt này, xem [tài liệu MathCAT](https://nsoiffer.github.io/MathCAT/users.html) (bằng tiếng Anh).
Tài liệu có liên kết đến [bảng liệt kê tất cả các lệnh điều hướng trong MathCAT](https://nsoiffer.github.io/MathCAT/nav-commands.html).

Lưu ý: MathCAT là một thư viện chung để tạo lời đọc và chữ nổi từ MathML. Ngoài NVDA, thư viện này còn được các dự án công nghệ hỗ trợ khác sử dụng. Để biết thông tin chung về dự án MathCAT, xem [trang tài liệu MathCAT](https://nsoiffer.github.io/MathCAT).

Ai nên dùng MathCAT:

* Người dùng một trong các ngôn ngữ hoặc mã chữ nổi được hỗ trợ.
* Người cần chữ nổi Nemeth chất lượng cao (Nemeth của MathPlayer dựa trên phần tạo Nemeth của liblouis, vốn có một số lỗi nghiêm trọng khó sửa về mặt kỹ thuật).
* Người dùng giọng đọc Eloquence.
* Người đọc tài liệu PDF hoặc HTML được tạo từ LaTeX có bật gắn thẻ (tagging). Các tài liệu này dùng một tính năng mới của MathML để thể hiện ý định của tác giả, giúp lời đọc tốt hơn.

Ai KHÔNG nên dùng MathCAT:

* Người thích dùng Access8Math hơn (vì lời đọc hoặc các tính năng khác).

## Nhật ký cập nhật MathCAT

### Phiên bản 0.7.9 (bản ứng viên phát hành 1)

Đây là những thay đổi kể từ phiên bản 0.7.7.

#### Điểm nổi bật cho người dùng

* **Lời đọc**
  * Ngôn ngữ mới: **tiếng Nhật**, **tiếng Trung giản thể** và **tiếng Ba Tư**
  * Cập nhật lớn cho **tiếng Tây Ban Nha**, **tiếng Na Uy**, **tiếng Nga**, **tiếng Ba Lan**, **tiếng Hungary** và **tiếng Thụy Điển**
  * Đơn vị đo và tiền tệ được nhận diện và đọc tốt hơn nhiều
  * Phép chia dài và phép cộng/trừ đặt tính được đọc ở mọi ngôn ngữ
* **Chữ nổi**
  * Nhiều sửa lỗi cho **Nemeth**, được kiểm tra với các ví dụ của bộ mã Nemeth năm 2022
  * **UEB** được cập nhật theo Guidance for Technical Material (GTM) mới nhất
  * Hỗ trợ **CMU** đầy đủ hơn nhiều
  * Sửa chữ viết tay (script) trong mọi mã chữ nổi
* **Điều hướng**
  * Hệ phương trình được điều hướng từng phương trình một
  * Những phần không đọc gì sẽ được bỏ qua
  * Có thể điều hướng phép chia dài và phép tính đặt tính theo chữ số, hàng và cột
* **Add-on NVDA**
  * **Ngôn ngữ: Tự động** giờ đây xác định ngôn ngữ cho từng biểu thức
  * Chữ nổi toán học được cập nhật ngay tại chỗ
  * Được phát hành trên kênh **beta** của NVDA
* **Độ tin cậy**
  * Công thức rất lớn hoặc lồng nhau rất sâu không còn làm MathCAT bị treo hoặc gặp sự cố

Để xem toàn bộ chi tiết của phiên bản này và các phiên bản trước, xem [nhật ký cập nhật bằng tiếng Anh](https://github.com/daisy/MathCATForPython/blob/main/readme.md#mathcat-update-log).

[1]: https://github.com/daisy/MathCATForPython/releases/download/V0.7.7/MathCAT-0.7.7.nvda-addon
[2]: https://github.com/daisy/MathCATForPython/releases/download/rc-0.7.9/MathCAT-0.7.9.nvda-addon
