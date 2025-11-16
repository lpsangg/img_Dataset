# pip install bing-image-downloader
# pip install unidecode
import os
import csv
import time
from unidecode import unidecode
from bing_image_downloader import downloader

# ================================
# LIST 101 MÓN ĂN
# ================================
foods = [
    "Phở Bò Hà Nội", "Bún Chả Hà Nội", "Chả Cá Lã Vọng", "Bún Thang",
    "Nem Rán (Chả Giò)", "Bún Bò Huế", "Mì Quảng", "Cao Lầu Hội An",
    "Nem Lụi", "Bánh Khoái", "Cơm Tấm Sườn Bì Chả", "Hủ Tiếu Nam Vang",
    "Bánh Xèo Miền Tây", "Cá Kho Tộ", "Lẩu Mắm", "Gỏi Cuốn", "Bột Chiên",
    "Gỏi Ngó Sen Tôm Thịt", "Bánh Bèo Chén", "Xôi Xéo", "Canh Chua Cá Lóc",
    "Canh Khổ Qua Nhồi Thịt", "Canh Cua Rau Đay", "Canh Bí Đỏ Nấu Tôm",
    "Canh Riêu Cua", "Thịt Kho Tàu (Trứng)", "Gà Hấp Lá Chanh",
    "Sườn Xào Chua Ngọt", "Bò Lúc Lắc", "Vịt Om Sấu",
    "Đậu Phụ Sốt Cà Chua", "Nấm Kho Tiêu", "Canh Nấm Hạt Sen",
    "Rau Củ Xào Thập Cẩm", "Gỏi Xoài Chay", "Chè Trôi Nước",
    "Chè Hạt Sen Long Nhãn", "Tào Phớ Nước Đường Gừng", "Chè Bưởi",
    "Sữa Chua Nếp Cẩm", "Bánh Cuốn",
    "Cà Tím Om Thịt Ba Chỉ Đậu Phụ", "Ốc Nấu Chuối Đậu", "Bánh Đúc Nóng",
    "Cháo Sườn Sụn", "Bánh Giò", "Bún Đậu Mắm Tôm", "Cơm Cháy Kho Quẹt",
    "Bò Bía", "Bánh Tráng Trộn", "Cháo Lòng",
    "Heo Quay Kho Cải Chua", "Chả Rươi", "Giả Cầy", "Bánh Căn",
    "Chả Tôm Thanh Hóa", "Cá Bống Sông Trà Kho Tiêu",
    "Thịt Luộc Chấm Mắm Nêm", "Gà Đốt Ô Thum", "Bánh Pía Sóc Trăng",
    "Bún Kèn", "Đuông Dừa Tắm Mắm", "Chè Bà Ba", "Gỏi Gà Xé Phay",
    "Cháo Ám", "Rau Muống Xào Tỏi", "Ba Khía", "Chè Lam",
    "Bánh Gai", "Bánh Đa Cua", "Phá Lấu", "Chè Kho", "Bánh Dày Giò",
    "Chả Nem", "Gà Tần Thuốc Bắc", "Nem Nắm Giao Thủy",
    "Bánh Tráng Cuốn Thịt Heo", "Bún Cá Rô Đồng", "Ếch Xào Măng",
    "Xôi Lạc", "Lòng Xào Dưa", "Chè Sắn Nóng", "Bánh Tôm Hồ Tây",
    "Nộm Hoa Chuối", "Cháo Trai", "Vịt Nấu Chao", "Bò Tơ Củ Chi",
    "Bánh Tét", "Khổ Qua Xào Trứng", "Cháo Gà", "Bánh Khọt",
    "Mực Nhồi Thịt Sốt Cà Chua", "Rau Lang Luộc Chấm Kho Quẹt",
    "Chè Thưng", "Cơm Gà Hội An", "Bánh Canh Cua", "Bò Né",
    "Gà Nướng Cơm Lam", "Chè Khúc Bạch", "Nem Chua Rán",
    "Salad Ức Gà Healthy"
]

# ================================
# THƯ MỤC LƯU ẢNH
# ================================
root_dir = "ai-culinary-companion"
os.makedirs(root_dir, exist_ok=True)

csv_path = os.path.join(root_dir, "images.csv")

# ================================
# GHI CSV
# ================================
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["food_name", "image_file"])

    for food in foods:
        clean_name = unidecode(food).replace(" ", "_")
        food_folder = os.path.join(root_dir, clean_name)
        os.makedirs(food_folder, exist_ok=True)

        print(f"Downloading image for: {food}")

        downloader.download(
            query=food,
            limit=1,
            output_dir=food_folder,
            adult_filter_off=True,
            force_replace=False,
            timeout=60
        )

        downloaded_files = os.listdir(food_folder)
        if downloaded_files:
            image_file = downloaded_files[0]
            writer.writerow([food, f"{clean_name}/{image_file}"])

        time.sleep(1)
