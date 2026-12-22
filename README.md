# 浙江理工大学 · 下沙校区

[**下载 Blender 工程**](#下载与打开)　·　[版本与校验](https://github.com/wangmiao520/ZSTU-Xiasha-Campus/releases/tag/v1.0.0)　·　[29 个摄影机位](GALLERY.md)　·　[素材来源](CREDITS.md)

![中轴视角，图书馆弧形立面与世纪广场红石圆台、三角铺装](library.jpg)

**Zhejiang Sci-Tech University, Xiasha Campus · Hangzhou**  
一座可以直接打开、拆看和修改的三维校园。沿南门中轴去图书馆，穿过二号楼的庭院，或从蓝色跑道上方看东看台的六个大字。工程保留四季航线，也可以单独选择一处建筑出图。

## 下载与打开

**Windows**　[下载源码 ZIP](https://github.com/wangmiao520/ZSTU-Xiasha-Campus/archive/refs/tags/v1.0.0.zip)，解压到可写文件夹后双击 [Download.cmd](Download.cmd)。工具优先调用默认安装位置的 Blender 4.4 自带 Python，也支持已安装的 Python 3.9+ 和 `py` 启动器。

**macOS、Linux 或已安装 Python 的 Windows**　只需[下载 download.py](https://github.com/wangmiao520/ZSTU-Xiasha-Campus/releases/download/v1.0.0/download.py)。在保存脚本的文件夹中运行 `python3 download.py`，Windows 可用 `py -3 download.py`。脚本只用 Python 标准库。

工具会从本项目的 GitHub Release 下载 19 个分卷，逐卷检查 SHA-256，写成一个 **ZSTU-Xiasha.blend**（约 453 MiB）。中断后重跑即可复用已通过校验的部分。它会保留已有的同名工程。源码包里有脚本、重建数据和预览图，完整场景需要另行下载。

<details>
<summary>已手动下载分卷，或希望自行合并</summary>

将 [Release 附件](https://github.com/wangmiao520/ZSTU-Xiasha-Campus/releases/tag/v1.0.0) 中的 `ZSTU.blend.001` 至 `ZSTU.blend.019` 放在同一空目录，保留原文件名。这些分卷是按编号切开的原始字节，不能单独用 Blender 打开。

- 将 `download.py` 放入同一目录，运行 `python3 download.py --offline`，Windows 使用 `py -3 download.py --offline`。可用 `--parts 目录` 指定分卷位置，`--output 目录` 指定工程保存位置。
- 也可以用支持二进制拼接的工具按 001 至 019 的顺序合并，合并前确认当前目录没有同名工程。最终大小应为 **474,580,433 字节**。整包及各卷的 SHA-256 见 [SHA256SUMS](SHA256SUMS)。

</details>

1. 用 **Blender 4.4** 打开生成的 `ZSTU-Xiasha.blend`。113 张贴图已打包，工程没有音轨，无需启用自动执行或安装插件。在 Blender 的文本编辑器里可以找到《使用说明》和《01_单帧机位索引》。
2. 主相机使用 **88 秒、60 帧/秒** 的四季动画，默认停在第 1908 帧。按小键盘 **0** 查看当前镜头。视口简化了部分植被与石块，渲染请用 Cycles。
3. 要看局部，展开 **57 · 建筑摄影机位**，选中如 **定帧 12 · 万人体育场东看台 F1695**，将鼠标放回 3D 视图，按 **Ctrl + 小键盘 0**，跳到第 **1695** 帧，按 **F12**。切回航线时对 **环校航拍 · 四季 88 秒** 作同样的相机切换。

> 独立制作的非官方模型。部分尺度、内景、座位排布、风雨球场用途、屋面设备和周边环境按可见资料推定。二号楼门厅楼梯略向一侧调整，为原航线留出空间。在建项目表现参考影像中的施工阶段，不代表实时进度。请勿用于测量、导航或工程设计。

## 从广场到运动区

| 世纪广场 · 中轴铺装 | 国旗前的红石圆台 · 校标 |
| --- | --- |
| [![南侧三角形与北侧圆台的位置](plaza.jpg)](plaza.jpg) | [![红石中嵌入深色校标，面向图书馆台阶](emblem.jpg)](emblem.jpg) |
| **二号楼 · 西门厅与教学楼** | **二号楼 · 弧形夹层和内廊** |
| [![二号楼西入口外观](building2.jpg)](building2.jpg) | [![门厅内景](lobby.jpg)](lobby.jpg) |
| **尚＋产教融合大楼 · 主楼与裙房** | **东西风雨球场 · 北田径场** |
| [![尚＋大楼](shang.jpg)](shang.jpg) | [![风雨球场和北田径场](courts.jpg)](courts.jpg) |

东看台在模型中分为三组，共 17 排、2,448 把座椅。校名由 990 把蓝椅组成。放大后可以看到每个笔画由哪些座位构成。看台前的万人体育场用蓝色跑道，北田径场用红色跑道。

[![蓝色座椅拼出浙江理工大学](stands.jpg)](stadium.jpg)

| 风雨球场 · 桁架下方 | 图书馆 · 雪后广场 |
| --- | --- |
| [![钢架与球场划线](trusses.jpg)](trusses.jpg) | [![冬季中轴](snow.jpg)](snow.jpg) |

## 如何修改

**直接编辑**　建议先将下载的工程另存一份。新增建筑按场地分在集合 50 至 56。要恢复科研实验楼地块原有的运动场，在大纲视图中关闭 **56 · 科研实验楼工地**，开启 **56 · 旧球场**，同时切换视口和渲染的可见性。

**在命令行出图**　将源码解压，把下载的 `.blend` 放在 `views.py` 同一目录，在这个目录执行下列命令。若 `blender` 不在 PATH，请换成本机 Blender 可执行文件的路径。

```sh
blender --background --factory-startup --disable-autoexec ZSTU-Xiasha.blend --python-exit-code 2 --python views.py -- --preview library,stands --target stills --width 2560 --samples 144 --final
```

输出到 `stills` 下的两张 PNG。同名文件已存在时会停止，请用新的输出目录。把 `library,stands` 换成[机位标识](GALLERY.md)、`frame1237`（主航线指定帧）或 `all`（全部 29 个定帧机位）。测试构图时可去掉 `--final`，使用 `--width 960 --samples 8`。

**用代码重建建筑更新部分**　从一份未经修改的 **v1.0.0** 工程开始。脚本先在内存中还原会受影响的基础网格，再应用各分区的建模代码。原有地形、材质、植被、场景动画等从下载的工程读取。脚本无法从空场景独立生成整个校园。输出路径必须是新文件，手工修改请保存在另一份工程中。

```sh
blender --background --factory-startup --disable-autoexec ZSTU-Xiasha.blend --python-exit-code 2 --python build.py -- --out Xiasha-edited.blend --audit
```

| 从哪里开始 | 文件 |
| --- | --- |
| 图书馆、广场、睡莲池、南门 | [plaza.py](plaza.py) |
| 二号楼内外、尚＋大楼 | [east.py](east.py) · [shang.py](shang.py) |
| 体育场、风雨球场、蓝椅校名 | [sports.py](sports.py) · [seats.json](seats.json)（`#` 蓝、`.` 浅色） |
| 其他教学楼、生活区、泳馆和建设地块 | [details.py](details.py) · [sites.py](sites.py) |
| 几何、植被与材质工具 | [campus_core.py](campus_core.py) · [lettering.json](lettering.json) |
| 重建顺序、网格还原与检查 | [build.py](build.py) · [baseline.py](baseline.py) · [baseline.npz](baseline.npz) · [checks.py](checks.py) |
| 摄影机坐标、镜头和帧号 | [views.py](views.py) |

## 使用与署名

原创场景和预览图按 [CC BY 4.0](MODEL-LICENSE.md) 开放，代码按 [MIT](LICENSE) 开放。地图数据 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，采用 ODbL 1.0。Poly Haven 与 ambientCG 资产为 CC0，部分字形轮廓来自 Noto Sans CJK SC。校名、标志及其他第三方权益归各自权利人。完整署名与参考链接见 [CREDITS.md](CREDITS.md)。

工程与分卷的 SHA-256 见 [SHA256SUMS](SHA256SUMS)。
