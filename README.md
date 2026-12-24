# Trang web Pitech Lab

Trang tĩnh chỉ gồm HTML, CSS và JavaScript. Không có máy chủ riêng, không framework. Các tệp `.html` được sinh bằng một bộ script Python nhỏ trong `tools/`.

**Xem thử:** mở `index.html` bằng trình duyệt.

## Đưa lên mạng bằng GitHub Pages

1. Tạo repo **công khai** trên GitHub.
2. Kiểm tra `khoGoc` trong `cau-hinh.js` đúng tên repo (hiện là `INU-KhoaCN/pitech-lab`).
3. Đẩy mã nguồn lên:
   ```bash
   git init -b main
   git add .
   git commit -m "Trang web Pitech Lab"
   git remote add origin https://github.com/INU-KhoaCN/pitech-lab.git
   git push -u origin main
   ```
4. Trong repo: Settings, Pages, chọn nhánh `main`, thư mục `/ (root)`.

Dùng hosting khác thì chép toàn bộ tệp lên đó và vẫn giữ repo GitHub làm bản gốc. Trang phải chạy qua HTTPS.

## Các trang

| Tệp | Trang |
| --- | --- |
| `index.html` | Trang chủ |
| `nghien-cuu.html` | Ba hướng nghiên cứu |
| `san-pham.html`, `webdoc.html`, `poseai.html`, `face-recognition.html` | Sản phẩm |
| `khoa-hoc.html` và `khoa-hoc-*.html` | Danh mục và 6 trang khóa học |
| `hoat-dong.html` | Công bố và đề tài |
| `thuc-tap.html` | Thực tập |
| `about.html`, `team.html`, `doi-tac.html` | Giới thiệu, đội ngũ, đối tác |
| `contact.html` | Liên hệ |
| `genadata.html`, `dao-tao.html`, `training-software-development.html`, `blog.html`, `blog-detail.html` | Chuyển hướng từ địa chỉ cũ |

## Địa chỉ không có đuôi .html

Link trong trang dùng địa chỉ gọn, ví dụ `.../pitech-lab/khoa-hoc` thay cho `.../khoa-hoc.html`. GitHub Pages tự tìm tệp `khoa-hoc.html`; `sw.js` cũng hiểu như vậy. Ai mở địa chỉ cũ có `.html` vẫn vào được, và thanh địa chỉ tự đổi về dạng gọn. Vì vậy mở thẳng tệp trên máy (`file://`) sẽ không bấm link được; muốn xem thử trên máy, hãy chạy một máy chủ có hỗ trợ địa chỉ không đuôi.

## Sửa nội dung

Không sửa tay các tệp `.html`. Sửa trong `tools/` rồi chạy lại:

```bash
python3 tools/build.py
```

- `tools/build.py`: nội dung từng trang, ba hướng nghiên cứu, danh sách công bố và đề tài (`ACTIVITIES`).
- `tools/courses.py`: nội dung 6 khóa học và lộ trình.
- `tools/team_data.py`: lý lịch khoa học các thành viên.
- `tools/layout.py`: menu, đầu trang, chân trang, thông tin liên hệ.

Giao diện nằm trong `css/site.css` (màu, font, khoảng cách khai báo ở `:root`), tương tác trong `js/site.js`. Font Be Vietnam Pro được lưu sẵn trong `assets/fonts`. Ảnh trong `assets/img`, nên dùng WebP hoặc SVG, cạnh dài không quá 1600 px.

Không có máy chủ, nên biểu mẫu Liên hệ và Đăng ký thực tập mở ứng dụng email với nội dung điền sẵn, gửi tới địa chỉ `LAB_MAIL` khai báo trong `tools/layout.py`.

Sửa xong thì chạy `tools/build.py`, commit và push. Người đọc thấy bản mới sau khoảng 10 phút.

## Tự lấy lại nội dung khi bị sửa

`sw.js` (cùng `cau-hinh.js` và `js/bao-ve.js`) chạy nền trong trình duyệt của người đọc. Nó lấy danh sách mã băm từ GitHub, so với từng tệp nhận từ máy chủ. Tệp nào khác thì hiển thị bản gốc từ GitHub. Trang lạ không có trong repo thì không mở được.

Giới hạn:

- Không sửa được tệp trên hosting. Khi bị tấn công, vẫn phải tải lại tệp từ GitHub lên.
- Lần truy cập đầu tiên chưa được bảo vệ đầy đủ, vì phần kiểm tra được cài từ chính trang đó.
- Kẻ tấn công sửa cả `sw.js` thì vượt qua được cơ chế này.
- Repo GitHub là bản gốc, nên hãy bật xác thực hai bước cho tài khoản. Với GitHub Pages, trang được xuất thẳng từ repo; nếu repo bị sửa nhầm, dùng `git revert`.
