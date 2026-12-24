# 下沙校区 1.1 · 实拍校订

本次按 2024 年 10 月的校园航拍校订建筑外观和景观。项目保留原有环校主相机、5280 帧时间线和材质季节控制。新增 10 个独立机位，查看它们不会改动主相机的运动曲线。下列命令只生成模型或单帧。

## 打开工程

使用 Blender 4.4 打开更新后的完整工程即可编辑。贴图已内嵌，无需原始航拍、字体安装、插件或联网。打开文本编辑器中的“01_单帧机位索引”，在集合“57 · 建筑摄影机位”中选中定帧相机，按 Ctrl + 小键盘 0，输入推荐帧，再按 F12。回到原航线时将“环校航拍 · 四季 88 秒”设为活动相机。

| 集合 | 校订对象 | 可检查的细节 |
| --- | --- | --- |
| 58 | 图书馆南面 | 改弧檐和馆名，补双塔外窗、铝包柱、檐口透空石框、窗帘与天窗 |
| 59 | 二、三号楼及二十五号楼 | 分开处理陶砖和杏色饰面，补玻璃梯塔、楼梯平台、门厅、理学院字牌、窗间墙和屋顶设备 |
| 60 | 南门至世纪广场 | 调整景石、步道、花池与路灯。按草坪分区调整表面粗糙度与叶色，近景和三号楼前庭增加 54,207 簇三维草叶实例 |
| 61 | 图书馆北侧 | 增加浙理众创空间曲面门厅、玻璃雨篷、圆形设备院、消防楼梯、菱形地坪与水岸 |

航拍用于判断外形、位置和色调。建筑尺度和细节由透视关系估算，设备、背面、窗帘与绿植的分布含推定。不能据此推定现状或将尺寸当作测量成果。没有采集室内数据。

## 从 1.0 完整工程更新

已有完整 1.1 工程时可以跳过。若只下载更新脚本，请将同目录的 Python 文件、三个建模用 JSON 文件（`lettering.json`、`makers.json`、`reliefs.json`）与许可文件放在一起。脚本使用 Blender 自带的 Python、NumPy 和 bpy，已在 Blender 4.4.0 测试。输入为 1.0 发行版的完整原始文件，SHA-256 应为 `97857f71225eda8e2e0b62bac603f5dc41f895b6bc35507eefdf8471193e34ea`。已另行编辑或重新保存的文件不通过指纹检查。可在命令行将文件名替换为实际路径。

```shell
blender -b --disable-autoexec ZSTU-Xiasha.blend --python-exit-code 2 -P revise_live.py -- --out ZSTU-Xiasha-v1.1.blend
```

新工程写入未占用的路径。脚本不会覆盖输入或已有输出。重建场景与发布版采用相同参数，压缩方式和内部编号会影响生成文件的字节与校验值。旧版建模入口没有本次校订，更新时请用 [revise_live.py](revise_live.py)。

## 单帧复验

```shell
blender -b --disable-autoexec ZSTU-Xiasha-v1.1.blend --python-exit-code 2 -P revise_live.py -- --preview golden,lawn,math,twin,maker,lab --width 2560 --samples 160 --final --target stills
```

`--preview` 后可以只写一个机位代号，多个代号以英文逗号相连。`all` 选取本版新增的十处机位。输出为 RGB PNG，重跑同一机位请换一个输出目录。低配置设备可以去掉 `--final`，以 `--width 1280 --samples 16` 检查构图。脚本优先选择可用的 Cycles GPU，找不到时使用 CPU。

| 机位代号 | 推荐帧 | 观察重点 |
| --- | ---: | --- |
| golden | 1754 | 图书馆斜照和广场 |
| lawn | 1064 | 南门草地、景石、步道与图书馆中轴 |
| math | 1192 | 三号楼、理学院东门 |
| twin | 1771 | 二号楼与玻璃梯间 |
| maker | 1265 | 浙理众创空间和图书馆北庭 |
| lab | 1129 | 二十五号楼的西南立面 |
| terrace | 1039 | 图书馆南立面与弧形挑檐 |
| shelves | 991 | 馆名字牌、阅览室外窗与窗帘 |
| avenue | 1044 | 中轴与馆前园景 |
| ground | 505 | 主景石和草茎的近地观察 |

## 来源与许可

- 作者可授予的原创建模、材质与预览图按 [CC BY 4.0](MODEL-LICENSE.md) 开放，Python 脚本按 [MIT](LICENSE) 开放。
- 沿用 [来源与署名](CREDITS.md) 列明的地图、纹理和标识。地图数据 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)。草地节点复用 Poly Haven 的 [grass_ground](https://polyhaven.com/a/grass_ground) 与 [leafy_grass](https://polyhaven.com/a/leafy_grass)。本次没有引入额外扫描贴图。
- [makers.json](makers.json) 中的常规文字和 [lettering.json](lettering.json) 的字形轮廓均取自 [Noto Sans CJK SC Bold 2.004](https://github.com/notofonts/noto-cjk)，© 2014–2021 Adobe，见 [SIL Open Font License 1.1](NotoSans-OFL.txt)。
- 校标中心图形沿用原模型的[校徽](https://www.zstu.edu.cn/info/1052/1084.htm)轮廓。馆名和理学院字牌按实景外轮廓重建，见 [reliefs.json](reliefs.json)。学校标识、题字、原建筑设计等第三方权利不属于上述开放授权。模型与脚本均未收录原始航拍、截图或音频。
