# Tập 41 • Bản VoiceStudio

## Những gì thay đổi

Bản studio_v4 dùng nền trắng, bút và bàn tay của kênh. Tranh chính lấy từ bộ tranh đã duyệt cho bản bảng trắng và thư viện tập 41. Bảng tiêu đề do Gemini tạo theo bốn prompt ở banners/prompts.txt. Dùng dòng đầu ghép lần lượt với từng dòng sau để có bốn câu lệnh đầy đủ.

- Giọng dẫn dùng mẫu Adam của kênh, có thay đổi cách đọc theo tình huống. Cá vàng dùng mẫu chú ngơ ngác. Mỗi đoạn có tệp WAV và mốc từ riêng. Tiếng bút xuất hiện khi vẽ, tiếng báo ngắn khi thẻ hiện.
- Nền giấy kẻ được thay bằng trắng thuần. Nhãn có tiêu đề và một dòng giải thích. Mũi tên được vẽ từ thẻ đến chi tiết cụ thể rồi hiện vòng đánh dấu.
- Mỗi hàng của cards.txt gồm bốn trường ngăn bởi dấu |. Lần lượt là tiêu đề, dòng giải thích, tọa độ x y tương đối trong tranh đã cắt biên, từ kích hoạt. Tọa độ chạy từ 0 đến 1. Thời điểm được giới hạn để thẻ xuất hiện sau nét vẽ và đủ lâu để đọc.
- Bản dài dùng 12 chương. Short có banner riêng và dùng lại một đoạn trong bản dài để đưa ra câu hỏi về chuông bị co.

## Dựng lại trên máy này

Làm việc trong projects/tap-41-nhen-lan-chuong/studio_v4. Giữ nguyên thư mục whiteboard_v3 và các tệp assets của dự án. Mở PowerShell và dùng các lệnh sau nếu cần làm lại từ đầu.

~~~powershell
python -X utf8 prepare.py
$v = "$env:LOCALAPPDATA/com.debpalash.omnivoice-studio/project/.venv/Scripts/python.exe"
& $v -X utf8 ../../../src/audio/omnivoice_tts.py --ref ../../../assets/voice_refs/adam_funny_ep1.wav --jobs jobs.json --steps 16
python -X utf8 align.py
python -X utf8 graphics.py
python -X utf8 produce.py
~~~

Lệnh tạo tiếng ghi lại toàn bộ thư mục giọng, kết quả có thể thay đổi mỗi lần. Nếu chỉ sửa hình, giữ nguyên voice và chạy lại graphics.py rồi produce.py. Trước đó sao lưu và đổi tên tệp MP4 của chương cần dựng lại trong clips, vì chương đã có MP4 sẽ dùng bản lưu. Số 00 tới 11 là bản dài và 12 là Short. Khi tạo giọng mới cần kiểm tra lại lời thực đọc bằng review.py và nghe các chỗ lệch trước khi xuất. Không đưa bí mật tài khoản vào prompt.

## Các mốc phát triển đã đối chiếu trong Git

- 894c651 lưu xưởng sản xuất với 50 tập và 4 bản tổng hợp, bộ nhớ gu dựng và tài liệu vận hành.
- 95107a0 bổ sung hướng dẫn chuyển máy.
- a2ab1e4 bổ sung Mega 05 cùng lịch đăng nhóm tập 41–50.
- 06ab233 bổ sung tập 51–60, Mega 06 và thay đổi cách dùng siêu dữ liệu tiếng Anh.
- 916ec8a thử nghiệm tập 61 dạng thủ công giấy và cập nhật quy tắc mở đầu, giữ chân người xem.

Phiên bản này ưu tiên yêu cầu riêng của tập 41 về phong cách vẽ tay. Không thay đổi lịch đăng, cấu hình các tập khác hoặc tự động thay video trên YouTube.
