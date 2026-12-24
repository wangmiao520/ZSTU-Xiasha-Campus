# 浙江理工大学 · 下沙校区

[**下载 v1.1.0**](#下载与打开)　·　[已有 v1.0.0](#从旧版升级)　·　[39 个摄影机位](GALLERY.md)　·　[实拍校订记录](FIELD-NOTES.md)　·　[素材来源](CREDITS.md)

[![图书馆与世纪广场，斜照下的弧形挑檐、双塔和中轴铺装](golden.jpg)](golden.jpg)

**Zhejiang Sci-Tech University · Xiasha Campus, Hangzhou**

沿南门中轴穿过草坪和世纪广场，绕到图书馆北侧看浙理众创空间。你可以在 Blender 里自由编辑这座校园，也可以沿 88 秒的航线看四季变化。v1.1.0 参照 2024 年 10 月的航拍，重做了图书馆南北两侧、二号楼、三号楼、二十五号楼和中轴园景，新增 10 个定帧机位。

## 下载与打开

首次使用请先建一个空目录。新旧版完整工程都叫 `ZSTU-Xiasha.blend`，请分目录保存。**源码 ZIP 只含脚本、建模数据、说明和预览图。** 完整工程由下载工具从 [v1.1.0 发行页](https://github.com/wangmiao520/ZSTU-Xiasha-Campus/releases/tag/v1.1.0) 获取。

- **Windows**　[下载 v1.1.0 源码 ZIP](https://github.com/wangmiao520/ZSTU-Xiasha-Campus/archive/refs/tags/v1.1.0.zip)，解压后双击 [Download.cmd](Download.cmd)。默认优先使用标准安装路径下 Blender 4.4 自带的 Python，也可使用 `py -3` 启动器。
- **已安装 Python 3.9+**　只需下载 [download.py](https://github.com/wangmiao520/ZSTU-Xiasha-Campus/releases/download/v1.1.0/download.py)。在脚本所在目录执行 `python3 download.py`，Windows 可用 `py -3 download.py`。

下载工具会逐卷校验，再合成约 **458 MiB** 的工程。中断后在原目录重跑即可复用已通过校验的部分。遇到不匹配的同名文件时，工具会停止并保留原文件。

<details>
<summary>手动下载、离线合并与校验</summary>

将同一发行页里的 `download.py` 和 `ZSTU-Xiasha-v1.1.0.blend.001` 至 `ZSTU-Xiasha-v1.1.0.blend.020` 共 20 个分卷放在一起，保留原名。运行 `python3 download.py --offline`，Windows 可用 `py -3 download.py --offline`。也可以用 `--parts` 指定分卷目录，用 `--output` 指定输出目录。

单卷无法直接用 Blender 打开。请勿把不同版本的分卷或下载脚本混用。完整发行文件应为 **480,536,378 字节**，各卷和整包的 SHA-256 见 [SHA256SUMS](SHA256SUMS)。

</details>

用 **Blender 4.4** 打开 `ZSTU-Xiasha.blend`。113 张贴图已打包，打开和编辑可离线完成，无需安装插件或启用自动执行。手工修改前建议另存一份。

1. 按小键盘 **0** 查看主相机。四季航线共 5,280 帧，60 帧/秒。
2. 要看上图，在 **57 · 建筑摄影机位** 里选中 **定帧 33 · 图书馆斜照 F1754**，回到 3D 视图按 **Ctrl + 小键盘 0**，跳到第 **1754** 帧，按 **F12** 渲染。
3. 回到航线时，选中 **环校航拍 · 四季 88 秒**，再次按 **Ctrl + 小键盘 0**。文本编辑器里的《使用说明》和《01_单帧机位索引》可离线查阅。

## 从南门到图书馆北庭

| 南门草坪与中轴 | 浙理众创空间与北庭 |
| --- | --- |
| [![南门景石、草坪和通往图书馆的步道](lawn.jpg)](lawn.jpg) | [![图书馆北面的曲面门厅和玻璃雨篷](maker.jpg)](maker.jpg) |
| **三号楼 · 理学院东门** | **二号楼 · 玻璃梯间** |
| [![三号楼东入口和前庭](math.jpg)](math.jpg) | [![二号楼外立面与玻璃梯间](twin.jpg)](twin.jpg) |

[![二十五号楼西南立面与北教学区](lab.jpg)](lab.jpg)

在大纲视图中，集合 **58** 收录图书馆南立面和馆名，**59** 收录教学与实验楼，**60** 收录中轴园景，**61** 收录众创空间与图书馆北立面。其他区域可从[摄影机位索引](GALLERY.md)进入，包括蓝色跑道的万人体育场、红色跑道的北田径场、宝铎楼和丝绸博物馆。

## 从旧版升级

已有未经修改的 [v1.0.0 发行工程](https://github.com/wangmiao520/ZSTU-Xiasha-Campus/releases/tag/v1.0.0)，可以只下载 [v1.1.0 源码 ZIP](https://github.com/wangmiao520/ZSTU-Xiasha-Campus/archive/refs/tags/v1.1.0.zip)，省去整包下载。把旧版 `ZSTU-Xiasha.blend` 的副本放到解压后的 `revise_live.py` 旁，保留同目录中的脚本和 JSON 文件，在该目录运行以下命令。如果 `blender` 不在 PATH 中，请换用本机 Blender 可执行文件的路径。

```sh
blender -b --factory-startup --disable-autoexec ZSTU-Xiasha.blend --python-exit-code 2 -P revise_live.py -- --out ZSTU-Xiasha-v1.1.blend
```

脚本会核验旧版原件的 SHA-256，另存为新文件。已经编辑过或仅重新保存过的旧版无法直接套用。请保留自己的修改，另行下载新版。**已下载 v1.1.0 的用户可跳过升级。** 本地生成文件的压缩结果可能与发行文件不同，发行页摘要仅供核对下载件。

[build.py](build.py) 和 [baseline.npz](baseline.npz) 用于重建旧版局部建筑，请只配合原版工程及 [v1.0.0 说明](https://github.com/wangmiao520/ZSTU-Xiasha-Campus/blob/v1.0.0/README.md) 使用。两版脚本都依赖完整校园工程，无法从空场景还原全校。

## 单帧渲染与建模脚本

把下载好的新版工程放到解压后的 v1.1.0 源码目录，在该目录运行以下示例。若使用上一步生成的工程，将输入名改为 `ZSTU-Xiasha-v1.1.blend`。

```sh
blender -b --factory-startup --disable-autoexec ZSTU-Xiasha.blend --python-exit-code 2 -P revise_live.py -- --preview golden,maker --width 1280 --samples 16 --target stills
```

图片写到 `stills` 目录，已有同名 PNG 时会停止。正式出图可将参数换成 `--width 2560 --samples 160 --final`。可按[机位标识](GALLERY.md)混选新旧机位，运行 `revise_live.py` 时传入 `--preview all` 会渲染本次新增的 10 个机位。

| 修改目标 | 对应文件 |
| --- | --- |
| 图书馆南立面、众创空间和北庭 | [xs_library.py](xs_library.py) · [xs_north.py](xs_north.py) |
| 二、三号楼与二十五号楼 | [xs_faculty.py](xs_faculty.py) · [xs_tower.py](xs_tower.py) |
| 景石、草地、街景和屋顶细部 | [xs_garden.py](xs_garden.py) · [xs_finish.py](xs_finish.py) |
| 共用几何与材质、字牌轮廓 | [campus_core.py](campus_core.py) · [xs_detail.py](xs_detail.py) · [lettering.json](lettering.json) · [makers.json](makers.json) · [reliefs.json](reliefs.json) |
| 机位和更新流程 | [views.py](views.py) · [revise_live.py](revise_live.py) |

## 使用与署名

这是独立制作的非官方模型。尺度、室内、设备和周边环境含推定，在建项目反映参考影像中的阶段，不能作为测绘、导航或工程设计依据。参考航拍未随模型发布。

作者可授权的原创场景与预览图按 [CC BY 4.0](MODEL-LICENSE.md) 开放，可署名使用、改作和商用。代码按 [MIT](LICENSE) 开放。地图数据 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，采用 ODbL 1.0。字体、素材、校徽和题字等权利边界见 [CREDITS.md](CREDITS.md)。
