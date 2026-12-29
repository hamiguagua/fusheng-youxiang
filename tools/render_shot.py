"""从分镜和动作数据生成单帧或 60 帧/秒视频。示例见 docs/render.md。"""
from __future__ import annotations

import argparse
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from download import ROOT, read

SOURCE = ROOT / "production" / "output"
FRAME_RATE = 60
LIGHT = 310
FONTS = ("STKAITI.TTF", "STXINGKA.TTF", "STSONG.TTF")


def check_resources():
    entries = read("manifest/artwork.entries.json")
    missing = [name for name in entries if not (ROOT / name).is_file()]
    if missing:
        raise ValueError(f"缺少 {len(missing)} 份作画素材。请先运行 python tools/download.py --artwork")
    fallback = os.environ.get("FUSHENG_FONT")
    if fallback:
        font = Path(fallback).expanduser().resolve()
        if not font.is_file():
            raise FileNotFoundError(f"未找到字体 {font}")
        os.environ["FUSHENG_FONT"] = str(font)
    else:
        fonts = Path(os.environ.get("FUSHENG_FONTS", "C:/Windows/Fonts")).expanduser().resolve()
        absent = [name for name in FONTS if not (fonts / name).is_file()]
        if absent:
            raise FileNotFoundError("缺少 " + "、".join(absent)
                                    + "。请用 FUSHENG_FONT 指向可用的中文字体文件。")
        os.environ["FUSHENG_FONTS"] = str(fonts)


def camera(row, width):
    """Load one edition in its own interpreter. Some production modules share names."""
    key = row["key"]
    old = Path.cwd()
    sys.dont_write_bytecode = True
    try:
        if key == LIGHT:
            sys.path.insert(0, str(SOURCE / "光·绢影试片" / "转脸修订" / "制作"))
            import studio
            return studio.camera(width, "new")
        sys.path.insert(0, str(SOURCE / "绢影动作精修制作"))
        from engine import Feature, SHOW
        film = Feature(width)
        film.bind(SHOW[key])
        if film.len * FRAME_RATE != row["frames"]:
            raise ValueError("分镜时长与发行清单不一致")
        return film
    finally:
        os.chdir(old)


def episode(value):
    for row in read("videos.json"):
        if "key" in row and value.upper() in (row["id"], str(row["key"])):
            return row
    raise ValueError("请给出正片编号，例如 S04E04-A 或 310。")


def frame_at(second):
    if not math.isfinite(second) or second < 0:
        raise ValueError("时间必须是非负的有限数值")
    return math.floor(second * FRAME_RATE + 0.5)


def bounds(row, args):
    if args.full:
        if args.at is not None:
            raise ValueError("--at 与 --full 不能同时使用")
        return 0, row["frames"]
    if args.cue:
        if args.at is not None:
            raise ValueError("--at 与 --cue 不能同时使用")
        start, _, end = row["cue"]
        first = frame_at(start)
        count = frame_at(end) - first
    else:
        first = frame_at(args.at or 0)
        count = frame_at(args.seconds) if args.seconds is not None else None
    if count is not None and count < 1:
        raise ValueError("视频时长至少为一帧")
    if first + (count or 1) > row["frames"]:
        raise ValueError(f"片段超出正片时长 {row['frames'] / FRAME_RATE:g} 秒")
    return first, count


def encode(film, row, dest, first, count, width, encoder, audio, ffmpeg):
    height = width * 16 // 9
    cmd = [ffmpeg, "-nostdin", "-loglevel", "error", "-y",
           "-f", "rawvideo", "-pixel_format", "nv12", "-video_size", f"{width}x{height}",
           "-framerate", str(FRAME_RATE), "-i", "pipe:0"]
    if audio:
        cmd += ["-ss", f"{first / FRAME_RATE:.9f}", "-t", f"{count / FRAME_RATE:.9f}",
                "-i", str(audio), "-map", "0:v:0", "-map", "1:a:0",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]
    else:
        cmd += ["-an"]
    cmd += ["-c:v", encoder]
    if encoder == "libx264":
        cmd += ["-preset", "medium", "-crf", "16"]
    else:
        cmd += ["-preset", "p3", "-rc", "vbr", "-b:v", "14M", "-cq", "20",
                "-maxrate", "29M", "-bufsize", "38M"]
    cmd += ["-g", "120", "-bf", "3", "-profile:v", "high", "-pix_fmt", "yuv420p",
            "-colorspace", "bt709", "-color_trc", "bt709", "-color_primaries", "bt709",
            "-movflags", "+faststart", "-metadata", f"title={row['title']} · {row['id']}",
            str(dest)]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as proc:
        try:
            for index in range(count):
                buf = film.draw((first + index) / FRAME_RATE, True)
                if len(buf) != width * height * 3 // 2:
                    raise ValueError("渲染器返回了错误的 NV12 帧尺寸")
                proc.stdin.write(buf)
                if (index + 1) % 300 == 0 or index + 1 == count:
                    print(f"已绘制 {index+1}/{count} 帧", flush=True)
            proc.stdin.close()
            if proc.wait():
                raise RuntimeError("FFmpeg 未成功编码")
        except BaseException:
            if proc.poll() is None:
                proc.terminate()
            raise


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("episode", help="例如 S04E04-A 或 310")
    ap.add_argument("--width", type=int, default=540, help="画宽，建议 288、360、540、720 或 1080")
    ap.add_argument("--at", type=float, help="起点秒数，省略时从 0 开始")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--seconds", type=float, help="视频秒数，省略时生成一张 PNG")
    mode.add_argument("--cue", action="store_true", help="渲染分集索引标注的回看片段")
    mode.add_argument("--full", action="store_true", help="渲染本集全片")
    ap.add_argument("--sound", action="store_true", help="从本地已下载的本集正片取同一段声音")
    ap.add_argument("--screenings", type=Path, default=ROOT / "screenings", help="已下载的正片目录")
    ap.add_argument("--encoder", choices=("libx264", "h264_nvenc"), default="libx264")
    ap.add_argument("--out", type=Path, help="输出路径，默认存到 build 目录")
    args = ap.parse_args()
    if args.width % 36 or not 144 <= args.width <= 2160:
        ap.error("画宽须为 144 至 2160 之间的 36 的倍数，以满足 9∶16 和 NV12 对齐要求。")
    row = episode(args.episode)
    first, count = bounds(row, args)
    ext = ".mp4" if count else ".png"
    dest = (args.out or ROOT / "build" / f"{row['id']}-{first}-{count or 1}-{args.width}{ext}").resolve()
    if dest.suffix.lower() != ext:
        ap.error("此模式的输出文件名应以 " + ext + " 结尾。")
    if dest.exists():
        raise FileExistsError(f"已保留现有文件 {dest}，请用 --out 另选文件名。")
    if args.sound and not count:
        ap.error("--sound 仅用于视频。")
    audio = (args.screenings / row["local"]).resolve() if args.sound else None
    if audio and not audio.is_file():
        raise FileNotFoundError(f"请先运行 python tools/download.py -e {row['id']} 或去掉 --sound")
    ffmpeg = shutil.which(os.environ.get("FFMPEG", "ffmpeg")) if count else None
    if count and not ffmpeg:
        raise FileNotFoundError("请安装 FFmpeg 或用 FFMPEG 指向其可执行文件。")
    check_resources()
    print(f"{row['id']} 《{row['title']}》 · 从第 {first} 帧开始 · {args.width} × {args.width*16//9}", flush=True)
    film = camera(row, args.width)
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        target = Path(tmp) / ("shot" + ext)
        if count:
            encode(film, row, target, first, count, args.width, args.encoder, audio, ffmpeg)
        else:
            film.draw(first / FRAME_RATE).save(target, format="PNG")
        if dest.exists():
            raise FileExistsError(dest)
        target.replace(dest)
    print(dest)


if __name__ == "__main__":
    try:
        main()
    except ModuleNotFoundError as error:
        sys.exit(f"缺少 {error.name}，请先运行 python -m pip install -r requirements.txt")
    except (RuntimeError, OSError, ValueError) as error:
        sys.exit(f"无法生成画面 · {error}")
