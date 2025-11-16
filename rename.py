import os
from PIL import Image

root_dir = "ai-culinary-companion/all_images"  # đổi thành thư mục gốc

def convert_to_jpg(img_path):
    base, ext = os.path.splitext(img_path)
    new_path = base + ".jpg"

    # Nếu đã là jpg thì bỏ qua
    if ext.lower() == ".jpg":
        return

    try:
        img = Image.open(img_path).convert("RGB")
        img.save(new_path, "JPEG", quality=95)
        os.remove(img_path)  # xóa file cũ
        print(f"Converted: {img_path} -> {new_path}")
    except Exception as e:
        print(f"Error converting {img_path}: {e}")

# Duyệt tất cả thư mục con
for root, dirs, files in os.walk(root_dir):
    for file in files:
        img_path = os.path.join(root, file)
        convert_to_jpg(img_path)

print("Done converting all images to JPG!")
