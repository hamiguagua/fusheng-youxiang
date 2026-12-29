# 浮生有相

**阿照与阿衡**　·　八季 216 集　·　竖屏动画　·　1080 × 1920　·　60 帧 / 秒

产房里传来第一声啼哭。门外的人手里，各攥着一张写好了愿望的纸。

| 纸上身 · 光 | 一身轻重 · 第一名 | 恰逢春 · 此生圆满 |
|:---:|:---:|:---:|
| ![戏院里，观众依次回头](docs/images/S04E04-A.webp) | ![阿衡回头找父亲](docs/images/S02E01-B.webp) | ![两个孩子在路上挥手](docs/images/S08E09-C.webp) |
| 观众回头 · 5.6 秒 | 回头找父亲 · 3.7 秒 | 童年的路 · 2.8 秒 |

三个片段按正片原速无声循环。各集的声音和完整画面保留在独立 MP4 里。

《纸上身》跟着余照长大。她先学会把字写进格子，后来学会把话咽回去。《一身轻重》里，梁衡每多接下一句“我来”，手指上就多一道木纹。《恰逢春》把同一段人生再过一次，看看他们可以做出哪些不同的选择。

**[先看 60 秒先导片](https://github.com/hamiguagua/fusheng-youxiang/releases/download/v1.0.0/trailer.mp4)**　·　**[下载选片页，约 3 MB](https://github.com/hamiguagua/fusheng-youxiang/releases/download/v1.0.0/catalog.zip)**　·　**[完整发行页](https://github.com/hamiguagua/fusheng-youxiang/releases/tag/v1.0.0)**

想从一个镜头开始，可以看 [第四季《光》](https://github.com/hamiguagua/fusheng-youxiang/releases/download/v1.0.0/S04E04-A.mp4)。21 秒左右，雨衣女孩推门，观众陆续转过头。另有 [转脸与衔接原速对照](https://github.com/hamiguagua/fusheng-youxiang/releases/download/v1.0.0/compare-turn.mp4) 和 [六个动作镜头对照](https://github.com/hamiguagua/fusheng-youxiang/releases/download/v1.0.0/compare-six.mp4)。

选片页解压后直接打开。它可以按剧情、片名或动作查找单集，也能选入下载好的原片，跳到指定镜头循环播放。点击下方季名也能逐集下载。

## 分季目录

| 季 | 纸上身 · 余照 | 一身轻重 · 梁衡 | 恰逢春 · 另一种可能 |
|:---:|---|---|---|
| [第一季](docs/seasons/01.md) | 初见人间 | 男子汉 | 生而有光 |
| [第二季](docs/seasons/02.md) | 方圆之间 | 输不起 | 万物生长 |
| [第三季](docs/seasons/03.md) | 镜中人 | 少年心事 | 少年如风 |
| [第四季](docs/seasons/04.md) | 灯火人间 | 出人头地 | 山海可赴 |
| [第五季](docs/seasons/05.md) | 大喜之日 | 顶梁柱 | 良辰美景 |
| [第六季](docs/seasons/06.md) | 众生相 | 称重 | 人间值得 |
| [第七季](docs/seasons/07.md) | 来日方长 | 无用之人 | 岁月有声 |
| [第八季](docs/seasons/08.md) | 归去 | 慢慢走 | 此生圆满 |

每季包括三个篇章，每篇九集。正片总时长 3 小时 24 分 35 秒。每个片名对应一支独立短片。

## 取得影片与制作资料

- 想直接看成片，请用上面的选片页或分季目录。每支 MP4 保持独立，支持按集下载。
- [全套封面与海报](https://github.com/hamiguagua/fusheng-youxiang/releases/download/v1.0.0/covers.zip) · [离线放映厅](https://github.com/hamiguagua/fusheng-youxiang/releases/download/v1.0.0/viewer.zip) · [《光》转脸研究包](https://github.com/hamiguagua/fusheng-youxiang/releases/download/v1.0.0/light-study.zip)
- [52 页创作总纲](https://github.com/hamiguagua/fusheng-youxiang/releases/download/v1.0.0/series-guide.pdf) · [主题曲、歌词与配乐](https://github.com/hamiguagua/fusheng-youxiang/releases/download/v1.0.0/score.zip) · [15 集混音](https://github.com/hamiguagua/fusheng-youxiang/releases/download/v1.0.0/mixes.zip)
- [全部资料与下载说明](docs/download.md) · [文件校验表](https://github.com/hamiguagua/fusheng-youxiang/releases/download/v1.0.0/SHA256SUMS.txt) · [逐集检查](docs/verification.md) · [分集校验记录](production/output/绢影动作精修制作/记录/全季逐集复核表.csv)

仓库的源码包包含脚本、绘图素材、动作轨迹与总纲插图。影片和声音文件存放在 GitHub Releases。要按季下载和恢复中文目录，可在仓库根目录使用 Python 3.11 或更新版本。

```console
python tools/download.py --demo
python tools/download.py --season 1 --chapter B
python tools/download.py --all --list
```

以上三行分别下载四支示例、下载第一季《一身轻重》九集、预览完整放映清单。确认空间充足后运行 `python tools/download.py --all`，然后打开 `screenings/浮生有相·打开分集.html`。影片和放映资料共约 40.47 GB。

## 画出《光》的第 21 秒

![由公开工程重绘的《光》转脸连续动作](docs/images/turn-sequence.jpg)

上下两排是相邻的两个机位。每个人有各自的起身时间和停住时的朝向。下载源码后即可使用仓库中的场景和人物数据。先按 [渲染说明](docs/render.md) 配置 Python 3.12、OpenGL 和中文字体。生成一张图无需下载任何视频。

```console
python -m pip install -r requirements.txt
python tools/render_shot.py S04E04-A --at 21.8 --out build/turn.png
```

[转脸曲面与动作时间](production/output/光·绢影试片/转脸修订/制作/turn.py) · [头颈与肩部运动](production/output/绢影动作精修制作/motion.py) · [制作目录与复核](docs/production.md)

## 创作手记

<p>
  <img src="docs/images/10.jpg" width="23%" alt="第一声，襁褓里的孩子">
  <img src="docs/images/101.jpg" width="23%" alt="第一名，小红旗旁的阿衡">
  <img src="docs/images/310.jpg" width="23%" alt="光，戏院里的观众">
  <img src="docs/images/722.jpg" width="23%" alt="此生圆满，晚年的阿照与阿衡">
</p>

- [分季故事](production/总纲源稿/分季故事.txt) · [分集母题](production/总纲源稿/分集母题.txt) · [声音设计](production/总纲源稿/声音设计.txt)
- [机器可读的片单](data/videos.json) 包含片名、镜头时间、文件大小和 SHA-256。文件名末尾的 A、B、C 分别对应《纸上身》《一身轻重》《恰逢春》。

## 许可

程序及技术文档采用 [MIT 许可](LICENSE)。剧本、影片、角色、美术和配乐的使用范围见 [作品与程序的使用范围](ASSETS.md)。
