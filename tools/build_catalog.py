"""Build the single-file, offline-first catalogue from this release's thumbnails."""
from base64 import b64encode
from io import BytesIO
import json
from pathlib import Path
import sys

from PIL import Image

from download import ROOT, match, read


def thumbnail(path, width):
    with Image.open(path) as photo, BytesIO() as buffer:
        photo.thumbnail((width, width * 16 // 9), Image.Resampling.LANCZOS)
        photo.convert("RGB").save(buffer, format="WEBP", quality=78, method=5)
        return "data:image/webp;base64," + b64encode(buffer.getvalue()).decode("ascii")


def main():
    screening = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "screenings"
    target = ROOT / "build" / "浮生有相·选片下载.html"
    source = ROOT / "web"
    videos = read("videos.json")
    verified = read("manifest/viewer.entries.json")
    for row in videos:
        if "key" not in row:
            continue
        rel = f"图录/{row['key']}.jpg"
        if not match(screening / rel, verified[rel]):
            sys.exit(f"请先用 python tools/download.py --package viewer 恢复图录。缺少或损坏 {rel}")
        row["poster"] = thumbnail(screening / rel, 360 if row["key"] in (10, 101, 310, 722) else 216)
    raw = json.dumps(videos, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    page = (source / "catalog.html").read_text("utf-8-sig")
    page = page.replace("/* CATALOG_STYLE */", (source / "catalog.css").read_text("utf-8-sig"))
    page = page.replace("/* CATALOG_CODE */", (source / "catalog.js").read_text("utf-8-sig"))
    page = page.replace("/* CATALOG_DATA */ []", raw)
    target.parent.mkdir(exist_ok=True, parents=True)
    target.write_text(page, encoding="utf-8", newline="\n")
    print(target, target.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
