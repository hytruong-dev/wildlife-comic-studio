# Dựng phiên bản thử nghiệm
Từ thư mục gốc chạy python src/episode/recut.py projects/tap-41-nhen-lan-chuong. Thêm --mode short hoặc --mode long để dựng riêng. Cần FFmpeg có libass, drawtext, ffprobe và Segoe UI Black trên Windows.

Nếu có specs/full.json, công cụ ưu tiên dựng bản đủ thời lượng vào renders/full. Dùng --profile recut để xuất lại bản rút gọn. Nếu chưa có full.json, mặc định vẫn dùng recut.

Dùng specs/recut.json làm mẫu. Mỗi hàng dài gồm tiêu đề chương (trống để nối tiếp), số cảnh, giây bắt đầu và kết thúc trong renders/long_v2/sceneNN.mkv. Hàng ngắn dùng giây trên bản Short gốc, không có số cảnh. Bản ngắn dùng audio/shorts.wav. Dùng nguồn 30 fps, 1920×1080 và 1080×1920 có cùng bố cục tập 41. Kiểm tra dải tiêu đề và phụ đề khi đổi mẫu. Tệp recut_short_captions.json tùy chọn ghi các cặp giây và lời tính từ đầu từng đoạn.

Bản rút gọn nằm trong renders/recut. Dựng lại sẽ cập nhật tệp cùng tên trong đó. Không thay đổi bản gốc, upload.json hay lịch đăng. Thumbnail và gói nội dung xuất bản được chuẩn bị riêng. Kiểm tra nhịp cắt, chính tả, mức âm và thời lượng trước khi duyệt.


## Bản đủ thời lượng cho tập 41
Mục targets trong specs/full.json quy định thời lượng theo giây. Công cụ kiểm tra tổng thời gian trước khi dựng và đếm khung hình sau khi xuất. Tập 41 dùng 16.320 khung hình cho bản dài và 1.260 cho bản dọc.

Để chèn câu đố, thay tên chương bằng đối tượng có hai trường question và answer. Hình từ khoảng thời gian chỉ định vẫn chuyển động, nhạc tiếp tục chạy, lời thoại gốc được thay bằng hai âm báo. Mỗi đoạn trong full_short_captions.json tương ứng một hàng trong full.json. Dùng mảng rỗng cho câu đố. Khi đổi thứ tự cảnh cần cập nhật cả tệp phụ đề và mốc chương trong full_publish.md.
