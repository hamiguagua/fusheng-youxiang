# 制作目录与复核

## 角色与分镜

[三篇故事](../production/总纲源稿/分季故事.txt) 中每个篇章都有相同的九个时间位置。拿第一季第一个位置举例，余照的故事叫《第一声》，梁衡的故事叫《报喜》，两人在另一条人生里的故事叫《小名》。三支片子在 [分集清单](../data/videos.json) 中各有自己的文件名、时长和回看动作。

制作程序先从季、集和篇章算出内部编号。将八季的集序连续编号为 1 至 72，乘以 10，再依次为 A、B、C 加 0、1、2。例如第四季第四集 A 的编号为 310。编号末位与 [动作数据](../production/output/绢影动作精修制作/motion.py) 中的角色和场景对应。

| 位置 | 文件与用途 |
|---|---|
| `production/总纲源稿/` | 分季故事、分集母题、声音设计及总纲排版 |
| `production/output/第一季/制作/` | 前五组共 15 集的独立画面、分镜和拟音程序 |
| `production/output/先导片/制作/` | 共用作画、背景和拟音模块 |
| `production/output/丹青长卷制作/` | 分集表、场景调度与其余各集的角色、服饰及物件 |
| `production/output/绢影全八季制作/` | 各年龄段角色、原画、画面合成、步态和片尾 |
| `production/output/光·绢影试片/` | 《光》沿用的制作目录名，包含正式转脸镜头 |
| `production/output/绢影动作精修制作/` | 角色轨迹、动作衔接、手势与运动检查、剧场页面和发布记录 |
| `production/output/音乐/浮生有相/制作文件/` | 主题曲混音、同步歌词及封装程序 |
| `tools/` | 下载、校验、单镜头渲染和选片页生成 |
| `web/` | 单文件选片页的 HTML、CSS 和 JavaScript |

## 本地检查

使用 Python 3.11 或更新版本的标准库，在仓库根目录执行。测试无需联网，也不会下载影片。

```console
python -m unittest discover -s tests -v
python tools/download.py --artwork --package book-art --verify
```

测试覆盖分季与篇章编号、216 个回看区间、封面映射、原画与动作轨迹的完整性、发行清单、源文件语法、断点续传、同名文件保护和解压路径。已修改的素材会与发行版校验值不同。

## 重建仓库首页的无声预览

三幅 WebP 分别截取《光》《第一名》《此生圆满》的回看段。时间点与 [分集索引](../data/episodes.csv) 对齐。脚本按每秒 60 帧读取原件，按原有顺序编码为循环预览，分别为 336、222 和 168 帧。

```console
python tools/download.py -e S04E04-A -e S02E01-B -e S08E09-C
python tools/build_previews.py
```

输出在 `build/previews/`。需要改用其他放映目录时添加 `--screenings 目录`。只制作其中一段时可指定 `--episode S04E04-A`。

## 重建选片页

使用仓库的 Python 环境，并安装 [requirements.txt](../requirements.txt) 里的 Pillow。下载放映厅资料获取经过校验的 216 张缩略图，然后执行下面两行。

```console
python tools/download.py --package viewer
python tools/build_catalog.py
```

输出为 `build/浮生有相·选片下载.html`，样式、筛选程序、封面和剧情简介都保存在同一文件里。需要自定义图录目录时，在生成命令末尾加放映目录，例如 `python tools/build_catalog.py D:/放映`。浏览器只会在点击外部链接或下载按钮时访问网络。本地影片由用户选入，页面关闭后不会保留读取权限。

## 重新排版创作总纲

[总纲](../production/总纲源稿/排版.py) 是系列制作初期保留的第一版。排版使用 ReportLab 4.4.9、Pillow，以及 Windows 上原有的华文宋体、华文楷体、华文行楷、微软雅黑与 Georgia 字体。字体请自行取得授权。下列命令将输出 52 页 PDF 至 `production/output/pdf/`。

```console
python -m pip install reportlab==4.4.9 Pillow
python production/总纲源稿/排版.py
```

印刷版用到的四张海报位于 `production/电影海报_首轮/`，十张分镜在 `production/tmp/pdfs/`。这些是总纲输入，随仓库保留。正式影片海报和分集封面见 `covers.zip`。

## 影片与资料校验

[发行清单](../data/SHA256SUMS.txt) 用英文文件名列出每个原件的 SHA-256。恢复工具同时校验 ZIP 内每一项。安装后的资料和视频可再次执行以下命令核对。

```console
python tools/download.py --demo --verify
python tools/download.py --all --verify
python tools/download.py --complete --verify
```

三个命令分别适用于已安装的四支示例、整套影片及放映厅、全部影片与制作资料。只安装了某一集时，用 `python tools/download.py -e S04E04-A --verify` 并替换集号。

[项目首页](../README.md) · [下载说明](download.md) · [画一帧与渲染视频](render.md) · [许可范围](../ASSETS.md)
