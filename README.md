# Trang web Pitech Lab

Trang tĩnh chỉ gồm HTML, CSS và JavaScript, dựng từ bản tĩnh của trang PitechLab. Không có máy chủ riêng, không framework, không cần cài đặt.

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
| `about.html` | Giới thiệu, tầm nhìn sứ mệnh |
| `team.html` | Đội ngũ |
| `doi-tac.html` | Đối tác |
| `nghien-cuu.html` | Hoạt động nghiên cứu khoa học |
| `san-pham.html` | Sản phẩm phần mềm |
| `webdoc.html` (WebDoc Genadata; `genadata.html` chuyển hướng về đây), `poseai.html`, `face-recognition.html` | Trang chi tiết từng sản phẩm |
| `dao-tao.html` | Đào tạo Kỹ sư AI, khóa học ứng dụng |
| `training-software-development.html` | Thực tập CNTT |
| `blog.html`, `blog-detail.html` | Các sự kiện, bài viết |
| `contact.html` | Liên hệ |

Nội dung nằm trực tiếp trong từng tệp HTML. Ảnh nằm trong `assets/`; nên dùng WebP, cạnh dài không quá 1600 px.

Không có máy chủ, nên biểu mẫu Liên hệ và Đăng ký thực tập mở ứng dụng email với nội dung đã điền sẵn, gửi tới địa chỉ `EMAIL` khai báo trong `js/main.js`.

Menu được điều khiển bởi bảng `MENU` trong `js/main.js`: thêm trang mới thì thêm tên mục và tệp tương ứng.

Sửa xong thì commit và push. Người đọc thấy bản mới sau khoảng 10 phút.

## Tự lấy lại nội dung khi bị sửa

`sw.js` (cùng `cau-hinh.js` và `js/bao-ve.js`) chạy nền trong trình duyệt của người đọc. Nó lấy danh sách mã băm từ GitHub, so với từng tệp nhận từ máy chủ. Tệp nào khác thì hiển thị bản gốc từ GitHub. Trang lạ không có trong repo thì không mở được.

Giới hạn:

- Không sửa được tệp trên hosting. Khi bị tấn công, vẫn phải tải lại tệp từ GitHub lên.
- Lần truy cập đầu tiên chưa được bảo vệ đầy đủ, vì phần kiểm tra được cài từ chính trang đó.
- Kẻ tấn công sửa cả `sw.js` thì vượt qua được cơ chế này.
- Repo GitHub là bản gốc, nên hãy bật xác thực hai bước cho tài khoản. Với GitHub Pages, trang được xuất thẳng từ repo; nếu repo bị sửa nhầm, dùng `git revert`.
