"""下载或恢复《浮生有相》的发行文件。仅使用 Python 3.11+ 标准库。"""
from __future__ import annotations

import argparse
import hashlib
import http.client
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import sys
import tempfile
import time
import urllib.error
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
URL = "https://github.com/hamiguagua/fusheng-youxiang/releases/download/v1.0.0/"
BUFFER = 1024 * 1024
CHAPTERS = dict(A="纸上身", B="一身轻重", C="恰逢春")


def read(name):
    return json.loads((DATA / name).read_text(encoding="utf-8-sig"))


def sha256(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def safe_path(base, rel):
    """Only allow files beneath the selected root. Reject drive letters and links."""
    parts = rel.split("/")
    if any(p in ("", ".", "..") or p.endswith((" ", "."))
           or re.search(r'[:\\\x00-\x1f<>|?*"]', p)
           or re.fullmatch(r"(?i)(?:CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(?:\..*)?", p)
           for p in parts):
        raise ValueError(f"不安全的相对路径 {rel!r}")
    base = base.resolve()
    dest = base
    for part in parts:
        dest = dest / part
        if dest.is_symlink() or getattr(dest, "is_junction", lambda: False)():
            raise ValueError(f"目标路径包含链接 {dest}")
    if not dest.resolve().is_relative_to(base):
        raise ValueError(f"文件超出目标目录 {dest}")
    return dest


def match(path, entry):
    return (path.is_file() and path.stat().st_size == entry["size"]
            and sha256(path) == entry["sha256"])


def need(path, entry, verify=False):
    if match(path, entry):
        return False
    if verify:
        raise ValueError(f"文件缺失或校验失败 {path}")
    if path.exists():
        raise FileExistsError(f"已有不同文件，已保留 {path}。请先检查并另存。")
    return True


def install(source, dest, entry):
    """Stream into a sibling temp file. Keep an existing different file intact."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=dest.parent, suffix=".tmp", delete=False) as f:
        temp = Path(f.name)
        try:
            with source as src:
                shutil.copyfileobj(src, f, BUFFER)
        except BaseException:
            f.close()
            temp.unlink(missing_ok=True)
            raise
    try:
        if not match(temp, entry):
            raise ValueError(f"大小或 SHA-256 不符 {dest.name}")
        if need(dest, entry):
            temp.replace(dest)
    finally:
        temp.unlink(missing_ok=True)


def request_file(entry, dest):
    """Resume an interrupted GitHub download only if the server honors its range."""
    name = entry["asset"]
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", name) or entry["url"] != URL + name:
        raise ValueError(f"下载地址和清单不一致 {name!r}")
    part = safe_path(dest.parent, "." + dest.name + "." + entry["sha256"][:12] + ".part")
    size = entry["size"]
    dest.parent.mkdir(parents=True, exist_ok=True)
    for attempt in range(1, 6):
        offset = part.stat().st_size if part.is_file() else 0
        if offset == size and match(part, entry):
            if need(dest, entry):
                part.replace(dest)
            return
        if offset >= size:
            offset = 0
        headers = {"User-Agent": "Fusheng-Youxiang/1.0", "Accept-Encoding": "identity"}
        if offset:
            headers["Range"] = f"bytes={offset}-"
        req = urllib.request.Request(entry["url"], headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=120) as response:
                if not response.geturl().startswith("https://"):
                    raise ValueError("只接受 HTTPS 下载")
                if response.status == 206:
                    if not response.headers.get("Content-Range", "").startswith(f"bytes {offset}-"):
                        raise OSError("服务器断点与本地不匹配")
                elif response.status == 200:
                    offset = 0
                else:
                    raise OSError(f"HTTP {response.status}")
                count = offset
                with part.open("ab" if offset else "wb") as out:
                    while chunk := response.read(BUFFER):
                        count += len(chunk)
                        if count > size:
                            raise ValueError(f"响应超过清单大小 {name}")
                        out.write(chunk)
            if not match(part, entry):
                raise OSError(f"下载不完整或校验失败 {name}")
            if need(dest, entry):
                part.replace(dest)
            return
        except (OSError, http.client.HTTPException) as error:
            if isinstance(error, (PermissionError, FileExistsError)) or getattr(error, "code", 0) in (401, 403, 404):
                raise
            if attempt == 5:
                raise
            print(f"  重试 {attempt}/4 · {name} · {type(error).__name__}", file=sys.stderr)
            time.sleep(2 ** attempt)


def obtain(item, target, args):
    if not need(target, item, args.verify):
        return
    if args.from_dir:
        local = safe_path(args.from_dir, item["asset"])
        if not match(local, item):
            raise ValueError(f"本地发行文件缺失或损坏 {local}")
        install(local.open("rb"), target, item)
    else:
        request_file(item, target)


def archive_entries(item):
    name = item["id"]
    if not re.fullmatch("[a-z-]+", name):
        raise ValueError(name)
    entries = read(f"manifest/{name}.entries.json")
    if (len(entries) != item["files"]
            or sum(e["size"] for e in entries.values()) != item["unpacked"]):
        raise ValueError(f"压缩清单不一致 {name}")
    return entries


def unpack(item, base, args):
    entries = archive_entries(item)
    targets = {}
    for rel in entries:
        parts = PurePosixPath(rel).parts
        if item["extract"] == "project" and (not parts or parts[0] != "production"):
            raise ValueError(f"素材位置不合法 {rel}")
        targets[rel] = safe_path(base, rel)
    missing = [rel for rel, p in targets.items() if need(p, entries[rel], args.verify)]
    if not missing:
        return
    if args.from_dir:
        src = safe_path(args.from_dir, item["asset"])
        if not match(src, item):
            raise ValueError(f"本地压缩包缺失或损坏 {src}")
    else:
        src = safe_path(ROOT, "downloads/" + item["asset"])
        obtain(item, src, args)
    with zipfile.ZipFile(src) as z:
        if len(z.infolist()) != len(entries) or set(z.namelist()) != set(entries):
            raise ValueError(f"压缩包目录与清单不一致 {src.name}")
        for info in z.infolist():
            if stat.S_ISLNK(info.external_attr >> 16) or info.file_size != entries[info.filename]["size"]:
                raise ValueError(f"条目属性异常 {info.filename}")
        for rel in missing:
            install(z.open(rel), targets[rel], entries[rel])


def choose(args, videos, packages):
    by_id = {v["id"]: v for v in videos}
    chosen = set(args.episode)
    unknown = chosen - {k for k, v in by_id.items() if "season" in v}
    if unknown:
        raise ValueError(f"找不到分集 {', '.join(sorted(unknown))}，例如 S04E04-A")
    if args.all or args.complete:
        chosen.update(by_id)
    if args.season or args.chapter:
        chosen.update(v["id"] for v in videos if "season" in v
                      and (not args.season or v["season"] in args.season)
                      and (not args.chapter or v["chapter"] in args.chapter))
    if args.demo:
        chosen.update(("trailer", "compare-turn", "compare-six", "S04E04-A"))
    if args.trailer:
        chosen.add("trailer")
    if args.comparisons:
        chosen.update(("compare-turn", "compare-six"))
    extras = set(args.package)
    if args.artwork:
        extras.add("artwork")
    if args.viewer or args.all or args.complete:
        extras.update(("viewer", "covers", "catalog"))
    if args.extras or args.complete:
        extras.update(p["id"] for p in packages)
    return ([p for p in packages if p["id"] in extras]
            + [v for v in videos if v["id"] in chosen])


def main():
    videos, packages = read("videos.json"), read("assets.json")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--episode", "-e", type=str.upper, action="append", default=[], help="单集，如 S04E04-A，可重复")
    ap.add_argument("--season", "-s", type=int, choices=range(1, 9), action="append", default=[], help="按季选择，可重复")
    ap.add_argument("--chapter", "-c", type=str.upper, choices=CHAPTERS, action="append", default=[], help="按篇章选择，可与季号组合")
    ap.add_argument("--all", action="store_true", help="全部 219 个视频、放映厅与封面")
    ap.add_argument("--demo", action="store_true", help="《光》、先导片、两组原速对照")
    ap.add_argument("--trailer", action="store_true", help="60 秒先导片")
    ap.add_argument("--comparisons", action="store_true", help="两组原速对照")
    ap.add_argument("--viewer", action="store_true", help="选片页、离线放映厅及所有封面")
    ap.add_argument("--artwork", action="store_true", help="渲染所需的原画和动作轨迹")
    ap.add_argument("--package", action="append", default=[], choices=[p["id"] for p in packages], help="指定资料包，可重复")
    ap.add_argument("--extras", action="store_true", help="全部 9 个资料文件")
    ap.add_argument("--complete", action="store_true", help="全部正片、附片和资料")
    ap.add_argument("--from-dir", type=Path, help="使用已下载的英文文件名原件，不联网")
    ap.add_argument("--out", type=Path, default=ROOT / "screenings", help="影片及离线放映厅目录")
    ap.add_argument("--verify", action="store_true", help="只校验已安装文件，不联网、不写入")
    ap.add_argument("--list", action="store_true", help="只显示本次清单和容量，不写入")
    args = ap.parse_args()
    items = choose(args, videos, packages)
    if not items and args.list:
        items = videos + packages
    if not items:
        ap.print_help()
        return 0
    if args.from_dir:
        args.from_dir = args.from_dir.resolve()
    screen = args.out.resolve()
    total = sum(it["size"] for it in items)
    print(f"选中 {len(items)} 个发行文件，原始下载量 {total / 1e9:.3f} GB")
    for i, item in enumerate(items, 1):
        print(f"[{i}/{len(items)}] {item['asset']}  {item['title']}  {item['size']/1e6:.1f} MB", flush=True)
        if args.list:
            continue
        if item["asset"].endswith(".zip"):
            unpack(item, ROOT if item["extract"] == "project" else screen, args)
        else:
            dest = (safe_path(ROOT, "downloads/" + item["asset"]) if item.get("extract") == "documents"
                    else safe_path(screen, item["local"]))
            obtain(item, dest, args)
    if not args.list:
        print("已校验所选文件的大小和 SHA-256。")
        if any("local" in v or v.get("extract") == "screenings" for v in items):
            print(f"放映目录 {screen}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, http.client.HTTPException, zipfile.BadZipFile) as exc:
        sys.exit(f"未完成 · {exc}")
