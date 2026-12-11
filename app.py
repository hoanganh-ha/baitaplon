from flask import Flask, render_template

app = Flask(__name__)

chapters = [
    {
        "arc": "Mở đầu",
        "place": "Trạm Không Gian Herta",
        "title": "Hành Trình Bắt Đầu",
        "episodes": [
            ("Khởi đầu", "Kafka và Sói Bạc đột nhập Trạm Không Gian Herta, cài Stellaron vào cơ thể nhân vật chính. Từ đây, Nhà Khai Phá tỉnh dậy và gặp March 7th cùng Dan Heng."),
            ("Lên Đường", "Nhà Khai Phá gia nhập Đội Tàu Astral Express, bắt đầu chuyến hành trình khám phá vũ trụ và giải quyết những khủng hoảng liên quan đến Stellaron.")
        ]
    },
    {
        "arc": "Chương I",
        "place": "Jarilo-VI",
        "title": "Trong Một Đêm Đông Héo Tàn",
        "episodes": [
            ("Thành Phố Belobog", "Đội Tàu đến Jarilo-VI và phát hiện hành tinh bị bao phủ bởi bão tuyết. Tại Belobog, xã hội bị chia cắt thành Khu Hành Chính và Thế Giới Ngầm."),
            ("Bí Mật Của Stellaron", "Nhà Khai Phá cùng những người bạn khám phá sự thật về Stellaron, Cocolia và kế hoạch có thể đẩy Belobog đến bờ vực diệt vong."),
            ("Bình Minh Sau Bão Tuyết", "Sau cuộc đối đầu quyết định, Belobog có cơ hội bước sang một thời kỳ mới. Đội Tàu tiếp tục hành trình.")
        ]
    },
    {
        "arc": "Chương II",
        "place": "Xianzhou Luofu",
        "title": "Hành Trình Giữa Những Vì Sao",
        "episodes": [
            ("Con Tàu Bất Tử", "Đội Tàu đặt chân lên Luofu và bị cuốn vào vụ việc liên quan đến Stellaron, Ủy Ban Thập Vương và những thế lực bí ẩn."),
            ("Mầm Họa Nảy Sinh", "Các manh mối dẫn đến những bí mật của người Trường Sinh, kế hoạch của Sanctus Medicus và cuộc khủng hoảng đang lan rộng trên con tàu."),
            ("Kết Cục Trên Luofu", "Nhà Khai Phá sát cánh cùng các đồng minh để ngăn chặn hiểm họa, đồng thời hé lộ những âm mưu lớn hơn phía sau chuyến hành trình.")
        ]
    },
    {
        "arc": "Chương III",
        "place": "Penacony",
        "title": "Âm Thanh Và Cuồng Nhiệt",
        "episodes": [
            ("Xứ Sở Trong Mộng", "Đội Tàu nhận lời mời đến Penacony, nơi giấc mơ và hiện thực đan xen. Những cuộc gặp gỡ tại Khách Sạn Mộng Mơ nhanh chóng trở nên khó đoán."),
            ("Bí Ẩn Của Giấc Mơ", "Nhà Khai Phá điều tra các sự kiện bất thường, gặp nhiều phe phái có mục tiêu riêng và dần khám phá bí mật đằng sau giấc mơ vĩnh cửu."),
            ("Sự Thật Phía Sau", "Những bí mật về Penacony và các nhân vật liên quan được đưa ra ánh sáng. Nhà Khai Phá phải đưa ra lựa chọn ảnh hưởng đến tương lai nơi đây.")
        ]
    },
    {
        "arc": "Chương IV",
        "place": "Amphoreus",
        "title": "Vùng Đất Vĩnh Hằng",
        "episodes": [
            ("Lời Triệu Hồi", "Nhà Khai Phá bước vào Amphoreus, thế giới gắn với các Titan và những truyền thuyết cổ xưa."),
            ("Hành Trình Của Chrysos", "Cùng các chiến binh Chrysos, Nhà Khai Phá dấn thân vào hành trình liên quan đến sức mạnh Titan, vận mệnh và bí ẩn của thế giới."),
            ("Di Sản Của Các Titan", "Các sự kiện dần kết nối thành bức tranh lớn hơn về Amphoreus và vai trò của Nhà Khai Phá trong biến động tại đây.")
        ]
    },
    {
        "arc": "Chương tiếp theo",
        "place": "Các thế giới tiếp nối",
        "title": "Hành Trình Vẫn Tiếp Diễn",
        "episodes": [
            ("Những dấu chân mới", "Astral Express tiếp tục tiến về phía trước. Những thế giới, nhân vật và bí ẩn mới sẽ được bổ sung khi cốt truyện chính phát hành.")
        ]
    }
]

@app.route("/")
def index():
    return render_template("index.html", chapters=chapters)

if __name__ == "__main__":
    app.run(debug=True)
