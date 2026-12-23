# Make small preview copies of event photos for the Events grid (run by .github/workflows/resize-photos.yml).
# photos/events/a.jpg -> photos/thumbs/events/a.jpg (at most 800px, lower quality). Clicking a photo loads the full one.
# Run from the site folder:  python3 tools/make-thumbs.py
import pathlib
from PIL import Image, ImageOps
SIZE = 800
root = pathlib.Path(__file__).resolve().parent.parent / "photos"
src, dst = root / "events", root / "thumbs" / "events"
dst.mkdir(parents=True, exist_ok=True)
names = set()
made = 0
for p in sorted(src.iterdir()):
    if p.suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp"}:
        continue
    names.add(p.name)
    t = dst / p.name
    with Image.open(p) as im:
        icc = im.info.get("icc_profile")
        im = ImageOps.exif_transpose(im).convert("RGB")
        im.thumbnail((SIZE, SIZE), Image.LANCZOS)
        extra = {"icc_profile": icc} if icc else {}
        if p.suffix.lower() == ".webp":
            im.save(t, "WEBP", quality=72, **extra)
        else:  # .png previews are saved as JPEG data too; browsers read them by content
            im.save(t, "JPEG", quality=72, optimize=True, progressive=True, **extra)
    made += 1
for t in dst.iterdir():
    if t.name not in names:
        t.unlink()
        print("removed", t.name)
print(made, "previews made")
