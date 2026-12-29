# 下载与离线放映

首次使用时，先从仓库首页进入 v1.0.0 发行页。想看几集可以直接下载对应的 MP4。下面的恢复工具适用于希望按季整理、使用放映厅或核对文件的观众。

## 不用命令行

1. 下载 `catalog.zip`，解压后在浏览器中打开 **浮生有相·选片下载.html**。整份目录约 3 MB，封面和梗概都在其中。
2. 从篇章、季号和搜索框里选片。试试搜索“转脸”“回头找父亲”或“借钱”。点封面查看梗概和回看时间，点“下载原片”即可保存独立的 MP4。
3. 可以直接用播放器打开下载的文件。也可以回到选片页，点“打开本地影片”选入多个原文件，随后按动作回看、半速或循环。保留原英文文件名或完整中文文件名。选片页只读取这次选入的本地影片，关闭后需要重新选入。

文件名中的 S 是季，E 是这一篇的集序。每季有三个篇章，每个篇章各九集。以 `S04E04-A.mp4` 为例，它对应第四季《纸上身》第四集《光》。A、B、C 分别代表《纸上身》《一身轻重》《恰逢春》。

## 批量下载

以下命令在源码仓库根目录执行。下载器只依赖 Python 3.11 或更新版本的标准库。先加上 `--list` 可查看会下载多少文件、需要多少流量，不会开始传输。

| 想要的内容 | 命令 |
|---|---|
| 《光》 | `python tools/download.py -e S04E04-A` |
| 《光》、先导片和两支原速对照 | `python tools/download.py --demo` |
| 第一季全 27 集 | `python tools/download.py --season 1` |
| 第二季《一身轻重》九集 | `python tools/download.py -s 2 -c B` |
| 完整《纸上身》72 集 | `python tools/download.py --chapter A` |
| 任选两集 | `python tools/download.py -e S04E04-A -e S02E01-B` |
| 只取选片页 | `python tools/download.py --package catalog` |
| 只取图录及播放器模板 | `python tools/download.py --package viewer` |
| 选片页、离线放映厅和封面 | `python tools/download.py --viewer` |
| 219 个视频及两种选片页、封面 | `python tools/download.py --all` |
| 九个资料文件 | `python tools/download.py --extras` |
| 影片和资料全部恢复 | `python tools/download.py --complete` |

- 默认将视频和放映页按中文目录放进 `screenings/`。可用 `--out D:/放映` 改位置，制作素材仍放在 `production/`。压缩包缓存及总纲 PDF 位于 `downloads/`。
- `--all` 清单合计约 40.47 GB，`--complete` 约 41.16 GB。已经校验通过的素材和视频会跳过。完整恢复时还需要压缩包缓存、解压和临时文件空间，建议预留 45 GB。
- 全套恢复后，打开 **screenings/浮生有相·打开分集.html**。这个版本按相对路径直接播放，支持键盘左右切换、逗号和句号逐帧查看、半速、循环、动作搜索和保存封面。只下载部分视频时，建议用选片页的“仅看本地”筛选，完整放映厅会列出所有 216 集。
- 下载中断后可再次执行同一条命令。下载器会尝试断点续传。若服务器从头返回文件，就重新下载本项。已有文件与清单不同会停止，保留本地版本。

## 已经手工下载了一部分

将从发行页取得的英文文件名原件放在同一目录。加上 `--from-dir` 会从该目录读取，整个过程不联网。例如手头已有 `S04E04-A.mp4` 和 `catalog.zip`。

```console
python tools/download.py -e S04E04-A --package catalog --from-dir D:/已下载
python tools/download.py -e S04E04-A --package catalog --verify
```

`--verify` 核对已安装的文件，既不联网也不改文件。要核对解压前的原件，使用 [SHA256SUMS.txt](../data/SHA256SUMS.txt)。校验表覆盖 219 个视频和 9 个资料文件，每个压缩包还另附内部清单，例如 [放映厅内部清单](../data/manifest/viewer.entries.json)。

## 制作资料

| 文件 | 内容 |
|---|---|
| `catalog.zip` | 单文件选片、搜索、下载与本地回看 |
| `viewer.zip` | 完整放映厅、CSV 索引、216 张缩略图、8 张主海报和 1 张先导片封面 |
| `covers.zip` | 216 张正片封面、8 张主海报和 1 张先导片封面 |
| `artwork.zip` | 60 张作画素材和 215 份动作轨迹。仓库已包含同一套文件 |
| `light-study.zip` | 《光》21 至 26 秒的上下对照、7 秒回看段与手机预览 |
| `score.zip` | 总主题曲、同步歌词、配乐素材和《光》声场 |
| `mixes.zip` | 第一季前五组共 15 支正片的原始混音 |
| `series-guide.pdf` | 52 页系列创作总纲第一版，保留创作阶段的设定与音乐规划 |
| `book-art.zip` | 总纲用到的 4 张插画海报与 10 幅分镜。仓库已包含同一套文件 |

还可以用 `python tools/download.py --package score --package mixes` 组合获取资料。每张海报和分集封面均保留项目原名。旧版试片、未定稿选角、内部暂存文件和重复母版未列入发行清单。

[项目首页](../README.md) · [尝试渲染](render.md) · [使用范围](../ASSETS.md)
