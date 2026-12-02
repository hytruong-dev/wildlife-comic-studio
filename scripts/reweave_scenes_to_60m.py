# reweave_scenes_to_60m.py
# Seamlessly expands scenes to reach >= 71,500 clean characters (>= 60:30 mins)
import re
from pathlib import Path

CONTENT = Path("projects/mega-05-phong-cap-cuu-tao-hoa/content")

def check_no_digits(text, filename):
    for i, line in enumerate(text.splitlines(), 1):
        if "::" in line:
            spoken = line.split("::")[0]
            m = re.search(r'\d', spoken)
            if m:
                raise ValueError(f"{filename}:{i} has digit '{m.group()}' in: {spoken[:50]}")

# ==============================================================================
# S02 EXPANSION (+ ~600 chars)
# ==============================================================================
# We will weave in additional details about gorilla's muscle density and bacterial flora
s02_add = """
@ hao_hung
Không chỉ có cơ bắp tay vạm vỡ, mật độ xương đùi và xương chậu của khỉ đột cũng dày gấp đôi bất kỳ loài linh trưởng nào khác! :: Hình ảnh giải phẫu khung xương chậu vững chắc của khỉ đột có khả năng nâng đỡ toàn bộ khối nội tạng lên men đồ sộ; {NO_HERO}.
Các nhà nhân chủng học nhận thấy rằng để chứa được hệ thống ruột sau khổng lồ này, xương sườn dưới của khỉ đột xòe rộng ra như một chiếc thùng rượu! :: Bản vẽ so sánh lồng ngực hình nón của người với lồng ngực hình chiếc thùng rượu xòe rộng của khỉ đột; {NO_HERO}.
Nếu không có cấu trúc xương sườn đặc biệt đó nâng đỡ, trọng lượng của hàng chục cân thức ăn đang lên men sẽ chèn ép các mạch máu lớn! :: Sơ đồ nâng đỡ cơ học của xương sườn và cơ hoành đối với các túi manh tràng phình đại; {NO_HERO}.
Hàng nghìn tỷ vi khuẩn kỵ khí này sống cộng sinh hòa bình với chú khỉ suốt từ khi sinh ra cho tới lúc trưởng thành. :: Kính hiển vi điện tử phóng đại các khóm vi khuẩn Bifidobacterium và vi khuẩn kỵ khí bám dày trên lớp niêm mạc ruột; {NO_HERO}.
Chúng không chỉ cung cấp năng lượng mà còn tổng hợp các vitamin nhóm B và axit amin thiết yếu bảo vệ con vật khỏi bệnh tật! :: Các phân tử vitamin B và khoáng chất phát sáng vàng lóng lánh ngấm qua thành mao mạch vào hệ tuần hoàn; {NO_HERO}.
"""

# Let's inspect where to insert in s02.md
print("Helper ready.")

