import csv
import os
import unicodedata

root_dir = r"ai-culinary-companion/all_images"

foods = [
"Phở Bò Hà Nội",
"Bún Chả Hà Nội",
"Chả Cá Lã Vọng",
"Bún Thang",
"Nem Rán (Chả Giò)",
"Bún Bò Huế",
"Mì Quảng",
"Cao Lầu Hội An",
"Nem Lụi",
"Bánh Khoái",
"Cơm Tấm Sườn Bì Chả",
"Hủ Tiếu Nam Vang",
"Bánh Xèo Miền Tây",
"Cá Kho Tộ",
"Lẩu Mắm",
"Gỏi Cuốn",
"Bột Chiên",
"Gỏi Ngó Sen Tôm Thịt",
"Bánh Bèo Chén",
"Xôi Xéo",
"Canh Chua Cá Lóc",
"Canh Khổ Qua Nhồi Thịt",
"Canh Cua Rau Đay",
"Canh Bí Đỏ Nấu Tôm",
"Canh Riêu Cua",
"Thịt Kho Tàu (Trứng)",
"Gà Hấp Lá Chanh",
"Sườn Xào Chua Ngọt",
"Bò Lúc Lắc",
"Vịt Om Sấu",
"Đậu Phụ Sốt Cà Chua",
"Nấm Kho Tiêu",
"Canh Nấm Hạt Sen",
"Rau Củ Xào Thập Cẩm",
"Gỏi Xoài Chay",
"Chè Trôi Nước",
"Chè Hạt Sen Long Nhãn",
"Tào Phớ Nước Đường Gừng",
"Chè Bưởi",
"Sữa Chua Nếp Cẩm",
"Bánh Cuốn",
"Cà Tím Om Thịt Ba Chỉ Đậu Phụ",
"Ốc Nấu Chuối Đậu",
"Bánh Đúc Nóng",
"Cháo Sườn Sụn",
"Bánh Giò",
"Bún Đậu Mắm Tôm",
"Cơm Cháy Kho Quẹt",
"Bò Bía",
"Bánh Tráng Trộn",
"Cháo Lòng",
"Heo Quay Kho Cải Chua",
"Chả Rươi",
"Giả Cầy",
"Bánh Căn",
"Chả Tôm Thanh Hóa",
"Cá Bống Sông Trà Kho Tiêu",
"Thịt Luộc Chấm Mắm Nêm",
"Gà Đốt Ô Thum",
"Bánh Pía Sóc Trăng",
"Bún Kèn",
"Đuông Dừa Tắm Mắm",
"Chè Bà Ba",
"Gỏi Gà Xé Phay",
"Cháo Ám",
"Rau Muống Xào Tỏi",
"Ba Khía",
"Chè Lam",
"Bánh Gai",
"Bánh Đa Cua",
"Phá Lấu",
"Chè Kho",
"Bánh Dày Giò",
"Chả Nem",
"Gà Tần Thuốc Bắc",
"Nem Nắm Giao Thủy",
"Bánh Tráng Cuốn Thịt Heo",
"Bún Cá Rô Đồng",
"Ếch Xào Măng",
"Xôi Lạc",
"Lòng Xào Dưa",
"Chè Sắn Nóng",
"Bánh Tôm Hồ Tây",
"Nộm Hoa Chuối",
"Cháo Trai",
"Vịt Nấu Chao",
"Bò Tơ Củ Chi",
"Bánh Tét",
"Khổ Qua Xào Trứng",
"Cháo Gà",
"Bánh Khọt",
"Mực Nhồi Thịt Sốt Cà Chua",
"Rau Lang Luộc Chấm Kho Quẹt",
"Chè Thưng",
"Cơm Gà Hội An",
"Bánh Canh Cua",
"Bò Né",
"Gà Nướng Cơm Lam",
"Chè Khúc Bạch",
"Nem Chua Rán",
"Salad Ức Gà Healthy"
]


def normalize_vn(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.replace(" ", "_")
    s = s.replace("(", "").replace(")", "")
    s = s.replace("-", "_")
    while "__" in s:
        s = s.replace("__", "_")
    return s


# Tạo mapping tên món ăn → tên folder
folder_map = {}
all_folders = os.listdir(root_dir)

normalized_to_real = {normalize_vn(f): f for f in all_folders}

rows = []

for name in foods:
    norm = normalize_vn(name)
    folder_real = normalized_to_real.get(norm, "")

    img_path = ""
    if folder_real:
        img_path = os.path.join(folder_real, "Image_1.png")

    rows.append([name, img_path])

# Xuất CSV
with open("foods.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(["Food_Name", "Image_Path"])
    writer.writerows(rows)

print("✅ CSV created: foods.csv")
