DU_LIEU['bai-viet'] = [
  {
    "id": "trang-web-tu-khoi-phuc",
    "loai": "Hoạt động",
    "ngay": "2026-12-21",
    "tacGia": "",
    "tieuDe": "Trang web của Lab và cách nó tự lấy lại nội dung",
    "tomTat": "Trang giới thiệu mới của Lab có thể hiển thị lại nội dung gốc khi tệp trên máy chủ bị sửa trái phép. Bài này giải thích cơ chế đó.",
    "noiDung": [
      {
        "muc": "Vấn đề"
      },
      "Trang web có thể bị chèn liên kết quảng cáo hoặc thay nội dung mà người quản trị không biết ngay. Trong thời gian đó, người đọc vẫn thấy nội dung sai.",
      {
        "muc": "Bản gốc nằm ở nơi khác"
      },
      "Mã nguồn của trang được lưu trên GitHub, tách khỏi nơi đặt trang web. GitHub cũng lưu mã băm của từng tệp, giống như dấu vân tay: tệp chỉ đổi một ký tự là mã băm khác hẳn.",
      {
        "muc": "Trình duyệt tự đối chiếu"
      },
      {
        "ds": [
          "Ở lần truy cập đầu, trình duyệt cài một đoạn mã kiểm tra chạy nền.",
          "Từ đó, mỗi tệp tải về đều được tính mã băm và so với bản gốc.",
          "Tệp không khớp sẽ bị bỏ, trình duyệt lấy bản gốc từ GitHub để hiển thị.",
          "Trang lạ không có trong bản gốc sẽ không được mở."
        ]
      },
      {
        "muc": "Giới hạn"
      },
      "Cách này bảo vệ những gì người đọc nhìn thấy, không sửa được tệp trên máy chủ. Người mới vào lần đầu chưa được bảo vệ đầy đủ. Vì vậy người quản trị vẫn cần giữ an toàn cho tài khoản và nơi đặt trang."
    ]
  },
  {
    "id": "dem-borda",
    "loai": "Kiến thức",
    "ngay": "2026-12-21",
    "tacGia": "",
    "tieuDe": "Đếm Borda: gộp nhiều bảng xếp hạng thành một",
    "tomTat": "Cách đơn giản để một nhóm chọn chung khi mỗi người có một thứ tự ưu tiên khác nhau.",
    "noiDung": [
      "Giả sử ba người chọn giữa X, Y và Z. Mỗi người xếp hạng cả ba. Hạng nhất được 2 điểm, hạng nhì 1 điểm, hạng ba 0 điểm. Lựa chọn có tổng điểm cao nhất thắng.",
      {
        "muc": "Ví dụ"
      },
      {
        "ds": [
          "An xếp X, Y, Z",
          "Bình xếp Y, X, Z",
          "Chi xếp Y, Z, X"
        ]
      },
      "X được 2 + 1 + 0 = 3 điểm. Y được 1 + 2 + 2 = 5 điểm. Z được 0 + 0 + 1 = 1 điểm. Cả nhóm chọn Y.",
      {
        "muc": "Khi nào nên cẩn thận"
      },
      "Phép đếm Borda chỉ nhìn thứ hạng, không biết khoảng cách giữa các hạng lớn hay nhỏ. Kết quả cũng có thể đổi khi thêm hoặc bớt một lựa chọn, kể cả lựa chọn không thể thắng. Vì vậy các hệ gợi ý cho nhóm thường kết hợp nó với những độ đo khác.",
      "Bạn có thể thử trực tiếp ở phần minh họa trên trang giới thiệu, với năm lựa chọn thay vì ba."
    ]
  },
  {
    "id": "nhan-dang-bang-tim-kiem",
    "loai": "Kiến thức",
    "ngay": "2026-12-21",
    "tacGia": "",
    "tieuDe": "Nhận dạng ảnh bằng cách tìm ảnh giống nhất",
    "tomTat": "Không phải lúc nào cũng cần huấn luyện mô hình phân loại. Đôi khi tìm đúng ảnh tương tự là đủ.",
    "noiDung": [
      "Một mô hình phân loại thông thường học trước danh sách nhãn cố định. Khi xuất hiện một loại mới, mô hình thường phải huấn luyện lại.",
      {
        "muc": "Cách làm khác"
      },
      "Mỗi ảnh được đổi thành một dãy số mô tả nội dung, gọi là vectơ đặc trưng. Khi có ảnh mới, hệ thống tìm những ảnh có vectơ gần nhất trong kho rồi cho chúng bỏ phiếu về nhãn.",
      {
        "muc": "Được và mất"
      },
      {
        "ds": [
          "Thêm loại mới chỉ cần thêm ảnh mẫu vào kho.",
          "Kết quả dễ kiểm tra, vì xem được những ảnh đã bỏ phiếu.",
          "Chất lượng phụ thuộc nhiều vào vectơ đặc trưng và cách xếp hạng.",
          "Kho càng lớn thì càng cần cấu trúc tìm kiếm hiệu quả."
        ]
      }
    ]
  }
];
