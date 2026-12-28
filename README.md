# 浙江理工大学 · 下沙校区

[**下载 v1.2.0**](#下载与打开)　·　[已有 v1.1.0](#从旧版升级)　·　[水岸与建筑对照](WATERSIDE.md)　·　[55 个摄影机位](GALLERY.md)　·　[素材来源](CREDITS.md)

[![睡莲池的折桥，从南岸看弧形台阶与涌泉](bridge.jpg)](bridge.jpg)

**Zhejiang Sci-Tech University · Xiasha Campus, Hangzhou**

沿着石桥走过睡莲池，向东到中轴长渠，再绕到图书馆北庭。这个可编辑的 Blender 校园保留了 88 秒四季航线。v1.2.0 重点更新了池岸、广场花槽、健盛体育馆西入口和教学区园路，另加 16 个独立摄影机位。

部分几何经许可改编自《浙理下沙漫游》1.4.0。改造前后的同机位渲染见[水岸与建筑更新记录](WATERSIDE.md)。旧版的实拍校订过程见 [FIELD-NOTES.md](FIELD-NOTES.md)。

## 下载与打开

首次使用请先建一个空目录。新旧版完整工程都叫 `ZSTU-Xiasha.blend`，请分目录保存。**源码 ZIP 只含脚本、建模数据、说明和预览图。** 完整工程由下载工具从 [v1.2.0 发行页](https://github.com/wangmiao520/ZSTU-Xiasha-Campus/releases/tag/v1.2.0) 获取。

- **Windows**　[下载 v1.2.0 源码 ZIP](https://github.com/wangmiao520/ZSTU-Xiasha-Campus/archive/refs/tags/v1.2.0.zip)，解压后双击 [Download.cmd](Download.cmd)。默认优先使用标准安装路径下 Blender 4.4 自带的 Python，也可使用 `py -3` 启动器。
- **已安装 Python 3.9+**　只需下载 [download.py](https://github.com/wangmiao520/ZSTU-Xiasha-Campus/releases/download/v1.2.0/download.py)。在脚本所在目录执行 `python3 download.py`，Windows 可用 `py -3 download.py`。

下载工具会逐卷校验，再合成约 **467 MiB** 的工程。中断后在原目录重跑即可复用已通过校验的部分。遇到不匹配的同名文件时，工具会停止并保留原文件。

<details>
<summary>手动下载、离线合并与校验</summary>

将同一发行页里的 `download.py` 和 `ZSTU-Xiasha-v1.2.0.blend.001` 至 `ZSTU-Xiasha-v1.2.0.blend.020` 共 20 个分卷放在一起，保留原名。运行 `python3 download.py --offline`，Windows 可用 `py -3 download.py --offline`。也可以用 `--parts` 指定分卷目录，用 `--output` 指定输出目录。

单卷无法直接用 Blender 打开。请勿把不同版本的分卷或下载脚本混用。完整发行文件应为 **489,252,535 字节**，各卷和整包的 SHA-256 见 [SHA256SUMS](SHA256SUMS)。

</details>

用 **Blender 4.4** 打开 `ZSTU-Xiasha.blend`。113 张贴图已打包，打开和编辑可离线完成，无需安装插件或启用自动执行。手工修改前建议另存一份。

1. 按小键盘 **0** 查看主相机。四季航线共 5,280 帧，每秒 60 帧。
2. 要看上图，在 **57 · 建筑摄影机位** 中选中 **定帧 51 · 折桥近景 F1086**。回到 3D 视图，按 **Ctrl + 小键盘 0**，跳到第 **1086** 帧，按 **F12** 渲染。
3. 回到航线时，选中 **环校航拍 · 四季 88 秒**，再次按 **Ctrl + 小键盘 0**。工程内《使用说明》和《01_单帧机位索引》可离线查阅。

## 沿水岸进校园

| 睡莲池与五级亲水台阶 | 中轴水面与低矮绿篱 |
| --- | --- |
| [![喷泉、落水口和石阶](lilies.jpg)](lilies.jpg) | [![沿长渠望向图书馆](ferns.jpg)](ferns.jpg) |
| **世纪广场** | **健盛体育馆西立面** |
| [![环池和花槽](terraces.jpg)](terraces.jpg) | [![陶砖墙、铝包柱和玻璃步廊](courtside.jpg)](courtside.jpg) |
| **图书馆弧窗** | **雪后折桥** |
| [![窗后书架与灯光，室内为示意](study.jpg)](study.jpg) | [![第 2498 帧的睡莲池与折桥](winterpond.jpg)](winterpond.jpg) |

从大纲视图进入集合 **62** 查看睡莲池与曲桥，**63** 查看中轴与世纪广场，**64** 查看健盛体育馆，**65** 查看园路与北庭。集合 **66** 只放弧窗后的示意陈设，可单独关闭。其他区域的位置和推荐帧见[完整摄影机位索引](GALLERY.md)。

## 从旧版升级

已有未经编辑、也没有重新保存过的 [v1.1.0 完整工程](https://github.com/wangmiao520/ZSTU-Xiasha-Campus/releases/tag/v1.1.0)，可以只下载 [v1.2.0 源码 ZIP](https://github.com/wangmiao520/ZSTU-Xiasha-Campus/archive/refs/tags/v1.2.0.zip)，免去重新下载工程的时间。将旧版 `ZSTU-Xiasha.blend` 的副本放到解压目录下的 `waterside.py` 旁。保留同目录其他文件，用 Blender 4.4 执行下列命令。若 `blender` 未加入 PATH，请改用本机 Blender 可执行文件的完整路径。

```sh
blender -b --factory-startup --disable-autoexec ZSTU-Xiasha.blend --python-exit-code 2 -P waterside.py -- --out ZSTU-Xiasha-v1.2.blend
```

脚本核对输入和增量网格的 SHA-256，只写入新的文件名。已下载 v1.2.0 工程的用户可以直接打开。若旧版保存过自己的修改，请保留原件，另下载新版。v1.0.0 用户请直接下载完整新工程。本地另存文件的压缩字节可能与发行包不同。

## 单帧渲染与建模脚本

在 v1.2.0 源码目录里，使用下载的完整工程运行下例。如果使用上一步构建的工程，将输入名改为 `ZSTU-Xiasha-v1.2.blend`。

```sh
blender -b --factory-startup --disable-autoexec ZSTU-Xiasha.blend --python-exit-code 2 -P reshoot.py -- --preview bridge,ferns,courtside,study --width 1280 --samples 16 --target stills
```

结果写入 `stills` 文件夹。已存在同名 PNG 时脚本会停止。要复现本次高清图，使用 `--width 2560 --samples 128 --final`。支持按[机位标识](GALLERY.md)混选，`--preview all` 仅渲染本次新增的 16 个机位。

| 修改目标 | 对应文件 |
| --- | --- |
| 睡莲池、中轴、广场和体育馆等本次改动 | [waterside.py](waterside.py) · [waterside.npz](waterside.npz) |
| 机位 40 至 55、跨版本取景 | [reshoot.py](reshoot.py) |
| 图书馆南立面、众创空间和北庭 | [xs_library.py](xs_library.py) · [xs_north.py](xs_north.py) |
| 二、三号楼与二十五号楼 | [xs_faculty.py](xs_faculty.py) · [xs_tower.py](xs_tower.py) |
| 景石、草地、街景和屋顶细部 | [xs_garden.py](xs_garden.py) · [xs_finish.py](xs_finish.py) |
| 共用几何与材质、字牌轮廓 | [campus_core.py](campus_core.py) · [xs_detail.py](xs_detail.py) · [lettering.json](lettering.json) · [makers.json](makers.json) · [reliefs.json](reliefs.json) |
| 机位和更新流程 | [views.py](views.py) · [revise_live.py](revise_live.py) |

## 使用与署名

这是独立制作的非官方模型。建筑尺寸、植物分布、室内陈设、设备与在建项目含推定，不能作为测绘、导航或施工依据。参考影像和漫游程序均未随模型发布。

场景和预览图的原创部分按 [CC BY 4.0](MODEL-LICENSE.md) 开放。请署名 [wangmiao520](https://github.com/wangmiao520/ZSTU-Xiasha-Campus)，使用本版改编网格时也请署名《浙理下沙漫游》1.4.0，注明所作修改。代码按 [MIT](LICENSE) 开放。地图数据 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，采用 ODbL 1.0。字体、扫描素材、校徽和题字的权利边界见 [CREDITS.md](CREDITS.md)。
