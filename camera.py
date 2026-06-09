import subprocess
from PIL import Image, ImageEnhance, ImageFilter


def capture_photo(path="board.jpg"):
    subprocess.run(["imagesnap", "-w", "1", path], check=True)
    return path


def enhance(path):
    img = Image.open(path).convert("RGB")
    img = ImageEnhance.Contrast(img).enhance(2.0)
    img = img.filter(ImageFilter.SHARPEN)
    img = ImageEnhance.Sharpness(img).enhance(2.0)
    base = path.rsplit(".", 1)[0]
    enhanced = f"{base}_enhanced.jpg"
    img.save(enhanced, "JPEG")
    return enhanced
