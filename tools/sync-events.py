# Add newly uploaded event photos to the end of photos/events.json.
# Usage: python3 tools/sync-events.py photos/events/a.jpg photos/events/b.jpg ...
# Only the paths given (photos added in a push) are added, so photos removed from the list stay removed.
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
f = root / "photos" / "events.json"
data = json.loads(f.read_text())
photos = data.setdefault("photos", [])
listed = {p.rsplit("/", 1)[-1] for p in photos}
added = 0
for a in sys.argv[1:]:
    p = pathlib.Path(a)
    if p.parent.as_posix() != "photos/events" or p.suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp"}:
        continue
    if p.name in listed or not (root / p).exists():
        continue
    photos.append("/photos/events/" + p.name)
    listed.add(p.name)
    added += 1
    print("listed", p.name)
f.write_text(json.dumps(data, indent=2) + "\n")
print(added, "photos added to photos/events.json")
