import os

root_dir = "ai-culinary-companion"

for dirpath, dirnames, filenames in os.walk(root_dir):
    for dirname in dirnames:
        print(dirname)