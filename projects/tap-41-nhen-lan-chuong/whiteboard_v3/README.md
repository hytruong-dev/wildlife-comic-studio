# Nhện lặn chuông • Bản bảng trắng

Bản dựng dùng lời kể, nhạc và mốc phụ đề từ gemini_v2. Các cảnh dùng tranh mới G01–G36 kết hợp với tranh L và S trong thư mục assets của tập 41. Bàn tay, nền giấy, chữ và nhãn được dựng bằng bộ công cụ gốc trong src/render. Thứ tự tranh nằm ở main, extra và small trong build_board.py.

Chạy trong thư mục whiteboard_v3 của dự án bằng Python có OpenCV và NumPy, với FFmpeg trên PATH.

    python -X utf8 build_board.py short
    python -X utf8 build_board.py long

Bốn ảnh 01.png tới 04.png là các bảng tranh gốc từ Gemini. Trình dựng tự tách chúng thành từng hình. Tệp prompts.txt chứa hướng dẫn chung ở dòng đầu. Ghép dòng đầu với từng dòng tiếp theo để lấy bốn prompt hoàn chỉnh.

Lệnh dựng lại cập nhật tệp trong thư mục này. Lịch YouTube và video gốc không bị thay đổi. Mốc 9 phút 04 giây và 42 giây tương ứng với phần lời của gemini_v2. Nếu đổi lời kể, cần căn lại mốc.
