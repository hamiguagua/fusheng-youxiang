"""Produce silent 60 fps WebP excerpts from the released masters without interpolating frames."""
from __future__ import annotations

import argparse
from pathlib import Path

import av
from PIL import Image, features

from download import ROOT, match, read

RATE = 60
SELECTED = ("S04E04-A", "S02E01-B", "S08E09-C")


def extract(source, first, count, width):
    height = width * 16 // 9
    out = []
    with av.open(str(source)) as movie:
        stream = movie.streams.video[0]
        if stream.average_rate != RATE:
            raise ValueError("需要 60 帧每秒的正片")
        movie.seek(round(first / RATE / stream.time_base), stream=stream, backward=True)
        for frame in movie.decode(stream):
            k = round(frame.pts * frame.time_base * RATE)
            if k < first:
                continue
            if k != first + len(out):
                raise ValueError(f"帧序列不连续，读到 {k}")
            img = frame.reformat(width=width, height=height, format="rgb24", interpolation="LANCZOS").to_image()
            out.append(img)
            if len(out) == count:
                break
    if len(out) != count:
        raise ValueError("未读到完整片段")
    return out


def write_preview(items, target, quality):
    ticks = [round(n * 1000 / RATE) for n in range(len(items) + 1)]
    spans = [end - start for start, end in zip(ticks, ticks[1:])]
    target.parent.mkdir(parents=True, exist_ok=True)
    items[0].save(target, "WEBP", save_all=True, append_images=items[1:],
                  quality=quality, method=4, loop=0, duration=spans, minimize_size=False)
    with Image.open(target) as check:
        duration = 0
        for i in range(check.n_frames):
            check.seek(i)
            check.load()
            duration += check.info["duration"]
        if duration != ticks[-1] or check.size != items[0].size:
            raise ValueError("预览时长或尺寸校验失败")
        print(target.name, len(items), "帧", duration, "毫秒", target.stat().st_size, "字节", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--screenings", type=Path, default=ROOT / "screenings")
    ap.add_argument("--out", type=Path, default=ROOT / "build" / "previews")
    ap.add_argument("--width", type=int, default=216)
    ap.add_argument("--quality", type=int, default=69)
    ap.add_argument("--episode", choices=SELECTED, action="append")
    args = ap.parse_args()
    if args.width < 90 or args.width % 18 or args.width > 540:
        ap.error("请使用 90 至 540 之间的 18 的倍数。")
    if not 1 <= args.quality <= 100 or not features.check("webp"):
        ap.error("需要有效的画质参数和 WebP 支持。")
    rows = {row["id"]: row for row in read("videos.json")}
    for ident in args.episode or SELECTED:
        row = rows[ident]
        source = args.screenings / row["local"]
        if not match(source, row):
            ap.error(f"请先运行 python tools/download.py -e {ident} 下载对应的原片。")
        start, _, end = row["cue"]
        first = round(start * RATE)
        count = round(end * RATE) - first
        frames = extract(source, first, count, args.width)
        target = args.out / (ident + ".webp")
        write_preview(frames, target, args.quality)


if __name__ == "__main__":
    main()
