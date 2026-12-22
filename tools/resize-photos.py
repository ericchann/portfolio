# Shrink photos in photos/ to at most 2000px on the long edge (run by .github/workflows/resize-photos.yml).
# Run from the site folder:  python3 tools/resize-photos.py
import pathlib
from PIL import Image, ImageOps
MAX = 2000
root = pathlib.Path(__file__).resolve().parent.parent / "photos"
n = 0
for p in sorted(root.rglob("*")):
    if p.suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp"}:
        continue
    with Image.open(p) as im:
        if max(im.size) <= MAX:
            continue
        icc = im.info.get("icc_profile")
        im = ImageOps.exif_transpose(im)
        im.thumbnail((MAX, MAX), Image.LANCZOS)
        extra = {"icc_profile": icc} if icc else {}
        if p.suffix.lower() in {".jpg", ".jpeg"}:
            im.convert("RGB").save(p, "JPEG", quality=85, optimize=True, progressive=True, **extra)
        else:
            im.save(p, **extra)
    n += 1
    print("resized", p.relative_to(root.parent))
print(n, "photos resized")
