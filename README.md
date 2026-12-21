# Trang web Pitech Lab

Trang tĩnh chỉ gồm HTML, CSS và JavaScript. Không có máy chủ riêng, không framework, không cần cài đặt.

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

## Sửa nội dung

| Tệp | Nội dung |
| --- | --- |
| `data/lab.js` | Tên, lời giới thiệu, địa chỉ, email, điện thoại |
| `data/nghien-cuu.js` | Hướng nghiên cứu, đề tài |
| `data/nhan-su.js` | Nhân sự |
| `data/doi-tac.js` | Đối tác, hình thức hợp tác |
| `data/san-pham.js` | Sản phẩm công nghệ |
| `data/bai-viet.js` | Bài viết hoạt động |

Ảnh đặt trong `assets/images/`, tên không dấu và không có khoảng trắng. Ví dụ: `"anh": "assets/images/nguyen-van-a.jpg"`.

Trong `noiDung` của bài viết, mỗi phần tử là một đoạn văn bản hoặc một trong các dạng:

```js
{ "muc": "Tiêu đề mục" }
{ "ds": ["Ý thứ nhất", "Ý thứ hai"] }
{ "anh": "assets/images/hoi-thao.jpg", "chuThich": "Hội thảo tháng 12" }
```

Sửa xong thì commit và push. Người đọc thấy bản mới sau khoảng 10 phút.

## Tự lấy lại nội dung khi bị sửa

`sw.js` chạy nền trong trình duyệt của người đọc. Nó lấy danh sách mã băm từ GitHub, so với từng tệp nhận từ máy chủ. Tệp nào khác thì hiển thị bản gốc từ GitHub. Trang lạ không có trong repo thì không mở được.

Giới hạn:

- Không sửa được tệp trên hosting. Khi bị tấn công, vẫn phải tải lại tệp từ GitHub lên.
- Lần truy cập đầu tiên chưa được bảo vệ đầy đủ, vì phần kiểm tra được cài từ chính trang đó.
- Kẻ tấn công sửa cả `sw.js` thì vượt qua được cơ chế này.
- Repo GitHub là bản gốc, nên hãy bật xác thực hai bước cho tài khoản. Với GitHub Pages, trang được xuất thẳng từ repo; nếu repo bị sửa nhầm, dùng `git revert`.
