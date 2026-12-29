# 从一帧开始

主仓库包含全部 216 集的绘图代码、60 张作画素材、215 份动作轨迹和分集索引。第四季《光》在自己的镜头程序中控制转身、颈肩和视线，所以不需要第 216 份轨迹。只画图时，无需下载正片和配乐。

![《光》戏院中两组观众从背向镜头到回头的连续动作](images/turn-sequence.jpg)

上、下两排来自相邻的两个机位。上排先看右侧观众转动视线，再看左边戴花的观众跟上。下排可留意帽檐与肩膀之间的时间差。示例截取自公开工程在 1080 × 1920 下重绘的第 21 至 26 秒，按时间从左到右排列。

## 准备环境

下列命令在仓库根目录执行。实测环境为 Windows x64、Python 3.12、支持 OpenGL 3.3 的显卡和驱动。Skia 使用 GPU 绘制路径，ModernGL 执行合成。无图形上下文的服务器可能无法运行。Linux 和 macOS 尚未验证。

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe tools/download.py --artwork --verify
.\.venv\Scripts\python.exe tools/render_shot.py S04E04-A --at 21.8 --out build/turn.png
```

以下命令中的 `python` 代表安装好上述依赖的解释器。单帧保存为 PNG。输出已存在时，程序会保留原文件，请另选一个文件名。

原片的题字使用华文楷体、华文宋体与华文行楷。它们不随仓库分发。已有这三种字体时，用 `FUSHENG_FONTS` 指向含有 `STKAITI.TTF`、`STSONG.TTF`、`STXINGKA.TTF` 的目录。也可用 `FUSHENG_FONT` 指定自己有权使用的一份中文字体，题字字形和间距会随之改变。

```powershell
$env:FUSHENG_FONT = "C:\Windows\Fonts\msyh.ttc"
```

若只保留了部分源码，可用 `python tools/download.py --artwork` 补齐缺失的素材。修改过原画后，校验工具会提示文件与发行版不同，并保留本地修改。

## 画一段动作

生成 MP4 需要提供带 libx264 的 FFmpeg，可加入 PATH 或通过环境变量 `FFMPEG` 指定可执行文件。以下命令依次生成《光》的 6 秒转脸镜头、《第一名》标记的回看段、以及《此生圆满》全片。

```console
python tools/render_shot.py S04E04-A --at 20.5 --seconds 6 --out build/turn.mp4
python tools/render_shot.py S02E01-B --cue --width 360 --out build/run.mp4
python tools/render_shot.py S08E09-C --full --width 1080 --out build/end.mp4
```

默认生成无声画面。需要原声时，先将对应正片下载到本地，再附加 `--sound`。程序只从本地正片读取相应时间段的声音并编码为 AAC。自定义下载目录时，同时给渲染器传入 `--screenings 目录`。

```console
python tools/download.py -e S04E04-A
python tools/render_shot.py S04E04-A --cue --sound --out build/turn-with-audio.mp4
```

- 支持片单中的集号和内部编号，如 `S04E04-A` 与 `310`。A 指《纸上身》，B 指《一身轻重》，C 指《恰逢春》。
- `--at` 和 `--seconds` 以秒为单位，四舍五入到最近的 1/60 秒。单帧直接取样，视频按镜头决定曝光子样本。两个景别不会跨切点混合。
- 默认宽度 540。画面为 9∶16，宽度须是 36 的倍数。可用 288、360、540、720、1080。
- 默认用 libx264 编码。具备相应显卡及 FFmpeg 编码器时，可选 `--encoder h264_nvenc`。程序仍需要 OpenGL 环境来绘制画面。
- 公开入口从分镜重新绘制指定帧。正式发行版保留了部分早期母版的镜头与原始音频包。重新绘制、字体替换和重新编码都可能使像素与码流变化。要取得原文件，请使用发行版并核对 [SHA-256](../data/SHA256SUMS.txt)。

## 读源码

| 想了解什么 | 入口 |
|---|---|
| 21 秒附近如何回头 | [《光》的席位、时间曲线与头部曲面](../production/output/光·绢影试片/转脸修订/制作/turn.py) · [摄影机](../production/output/光·绢影试片/转脸修订/制作/studio.py) |
| 视线、头部、肩膀的时差 | [轨迹与惯性](../production/output/绢影动作精修制作/motion.py) · [脸部](../production/output/绢影动作精修制作/face.py) |
| 握持、取放与脚步 | [手势](../production/output/绢影动作精修制作/gesture.py) · [行走](../production/output/绢影动作精修制作/walk.py) |
| 处理连续动作和硬切 | [镜头衔接](../production/output/绢影动作精修制作/links.py) · [曝光采样](../production/output/绢影动作精修制作/engine.py) |
| 先导片如何剪成 60 秒 | [剪辑表](../production/output/绢影动作精修制作/记录/先导片分镜.json) · [组接](../production/output/绢影动作精修制作/teaser.py) |
| 成片检查 | [逐集复核表](../production/output/绢影动作精修制作/记录/全季逐集复核表.csv) · [局部分析](../production/output/绢影动作精修制作/passage.py) |

`production` 保留各制作环节的目录关系。同名模块需要分开加载，建议每次用独立进程画一集。部分生产脚本用于旧母版的局部替换、NVENC 编码或检查中间文件，直接运行这些脚本会依赖未随仓库发布的中间母版。日常出图、出片统一使用 [render_shot.py](../tools/render_shot.py)。

[返回项目首页](../README.md)
