import os
from PIL import Image

def lazy_load_images(folder_path):
    """Yield images one by one from a folder."""
    for filename in os.listdir(folder_path):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
            yield Image.open(os.path.join(folder_path, filename))

# Example usage
folder = "images"  # folder containing .jpg/.png images

for img in lazy_load_images(folder):
    img.show()
    input("Press Enter to view next image...")
