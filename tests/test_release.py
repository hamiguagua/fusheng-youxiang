"""Offline integrity tests. Run python -m unittest discover -s tests from the repository root."""
import csv
import gzip
import hashlib
from io import BytesIO
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import download as dl
from render_shot import episode, frame_at

VIDEOS = dl.read("videos.json")
EPISODES = [item for item in VIDEOS if "key" in item]
PACKAGES = dl.read("assets.json")


def spec(data):
    return {"size": len(data), "sha256": hashlib.sha256(data).hexdigest()}


class ReleaseTests(unittest.TestCase):
    def test_catalogue(self):
        self.assertEqual(len(EPISODES), 216)
        expected = {f"S{s:02}E{e:02}-{c}" for s in range(1, 9)
                    for e in range(1, 10) for c in "ABC"}
        self.assertEqual({item["id"] for item in EPISODES}, expected)
        self.assertEqual({item["id"] for item in VIDEOS} - expected,
                         {"compare-six", "compare-turn", "trailer"})
        self.assertEqual(len({v["local"] for v in VIDEOS}), 219)
        self.assertEqual(len({v["cover"] for v in EPISODES}), 216)
        self.assertEqual(sum(v["frames"] for v in EPISODES), 736500)
        for item in EPISODES:
            a, label, b = item["cue"]
            self.assertTrue(0 <= a < b <= item["frames"] / 60)
            self.assertTrue(label and item["note"])
            self.assertEqual(item["series"], dl.CHAPTERS[item["chapter"]])
            self.assertEqual(item["key"], ((item["season"]-1)*9+item["episode"])*10
                             + "ABC".index(item["chapter"]))
        self.assertEqual(episode("310"), episode("s04e04-a"))
        self.assertEqual(episode("310")["title"], "光")
        self.assertEqual(frame_at(21), 1260)
        self.assertEqual(frame_at(26) - frame_at(21), 300)
        for bad in (-1, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                frame_at(bad)

    def test_checksums(self):
        rows = VIDEOS + PACKAGES
        self.assertEqual(len(rows), 228)
        lines = (dl.DATA / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(lines), len(rows))
        self.assertEqual(len({item["asset"].casefold() for item in rows}), len(rows))
        self.assertEqual(set(lines), {r["sha256"]+"  "+r["asset"] for r in rows})
        for item in rows:
            self.assertRegex(item["sha256"], r"^[0-9a-f]{64}$")
            self.assertEqual(item["url"], dl.URL + item["asset"])
            self.assertTrue(0 < item["size"] < 2**31)

    def test_episodes_and_thumbnails(self):
        covers = dl.read("manifest/covers.entries.json")
        viewer = dl.read("manifest/viewer.entries.json")
        self.assertEqual(len(covers), 225)
        self.assertEqual(len(viewer), 227)
        self.assertEqual(len(covers.keys() & viewer.keys()), 9)
        for k in covers.keys() & viewer.keys():
            self.assertEqual(viewer[k], covers[k])
        with (dl.DATA / "episodes.csv").open(encoding="utf-8-sig", newline="") as f:
            csv_rows = {r["视频"]: r for r in csv.DictReader(f)}
        self.assertEqual(len(csv_rows), 216)
        for v in EPISODES:
            row = csv_rows[v["local"]]
            self.assertEqual(v["title"], row["片名"])
            self.assertEqual(v["cover"], row["封面"])
            self.assertIn(v["cover"], covers)
            self.assertIn(f"图录/{v['key']}.jpg", viewer)
            self.assertEqual(v["frames"], int(row["时长（秒）"]) * 60)

    def test_archives_and_sources(self):
        for pkg in PACKAGES:
            if not pkg["asset"].endswith(".zip"):
                continue
            entries = dl.archive_entries(pkg)
            for path, entry in entries.items():
                dest = dl.safe_path(dl.ROOT, path)
                if pkg["id"] in ("artwork", "book-art"):
                    self.assertTrue(dl.match(dest, entry), path)
        art = dl.read("manifest/artwork.entries.json")
        tracks = [name for name in art if name.endswith(".json.gz")]
        self.assertEqual(len(tracks), 215)
        keys = set()
        for name in tracks:
            with gzip.open(dl.ROOT / name, "rt", encoding="utf-8") as track:
                motion = json.load(track)
            self.assertEqual(Path(name).name, f"{motion['k']}.json.gz")
            self.assertGreater(motion["fps"], 0)
            self.assertTrue(motion["rows"])
            keys.add(motion["k"])
        self.assertEqual(keys, {r["key"] for r in EPISODES} - {310})

    def test_sources_compile(self):
        for p in (dl.ROOT / "production").rglob("*.py"):
            compile(p.read_text(encoding="utf-8-sig"), str(p), "exec")

    def test_story_pages(self):
        for season in range(1, 9):
            page = (dl.ROOT / "docs" / "seasons" / f"{season:02}.md").read_text(encoding="utf-8")
            for v in EPISODES:
                if v["season"] == season:
                    self.assertIn(v["note"], page)
                    self.assertIn(v["title"], page)
                    if dl.URL in page:
                        self.assertIn(v["url"], page)


class LocalFilesTests(unittest.TestCase):
    def test_unsafe_paths(self):
        with tempfile.TemporaryDirectory() as d:
            for bad in ("../clip", "/foo.mp4", "a/../b", r"a\b", "x:y", "COM1",
                        "clock/NUL.txt", "s1//shot", "path./file", "z/..", "a\tb"):
                with self.assertRaises(ValueError, msg=bad):
                    dl.safe_path(Path(d), bad)
            self.assertEqual(dl.safe_path(Path(d), "放映/光.mp4"), Path(d).resolve() / "放映/光.mp4")

    def test_local_restore_and_verify(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "screenings" / "sample.txt"
            sample = b"sample"
            dl.install(BytesIO(sample), p, spec(sample))
            self.assertFalse(dl.need(p, spec(sample), verify=True))
            with self.assertRaises(FileExistsError):
                dl.install(BytesIO(b"new"), p, spec(b"new"))
            with self.assertRaises(ValueError):
                dl.install(BytesIO(b"changed"), p, spec(sample))
            self.assertEqual(p.read_bytes(), sample)
            self.assertFalse(list(p.parent.glob("*.tmp")))

    def test_unexpected_archive_member(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            src = root / "untrusted.zip"
            with zipfile.ZipFile(src, "w") as z:
                z.writestr("planned.mp4", b"test")
                z.writestr("../surprise.mp4", b"bad")
            record = {"asset": src.name, "extract": "screenings", **spec(src.read_bytes())}
            args = type("Args", (), {"verify": False, "from_dir": root})()
            with patch.object(dl, "archive_entries", return_value={"planned.mp4": spec(b"test")}):
                with self.assertRaises(ValueError):
                    dl.unpack(record, root / "out", args)
            self.assertFalse((root / "surprise.mp4").exists())
            self.assertFalse((root / "out/planned.mp4").exists())

    def test_http_resume(self):
        data = "首次下载及续传".encode()
        item = {"asset": "sample.mp4", "url": dl.URL + "sample.mp4", **spec(data)}
        for accepts in [True, False]:
            with tempfile.TemporaryDirectory() as d:
                dest = Path(d) / "clip.mp4"
                part = dest.parent / (".clip.mp4." + item["sha256"][:12] + ".part")
                part.write_bytes(data[:4])

                def respond(request, **kwargs):
                    self.assertEqual(request.get_header("Range"), "bytes=4-")
                    resp = BytesIO(data[4:] if accepts else data)
                    resp.status = 206 if accepts else 200
                    resp.geturl = lambda: item["url"]
                    resp.headers = {"Content-Range": f"bytes 4-{len(data)-1}/{len(data)}"}
                    return resp

                with patch("urllib.request.urlopen", side_effect=respond):
                    dl.request_file(item, dest)
                self.assertEqual(dest.read_bytes(), data)
                self.assertFalse(part.exists())


if __name__ == "__main__":
    unittest.main()
