# 场景来源与署名

## v1.2.0 水岸与建筑

《浙江理工大学下沙校区》以 [wangmiao520 的 v1.1.0 工程](https://github.com/wangmiao520/ZSTU-Xiasha-Campus/releases/tag/v1.1.0) 为基础。部分新增建筑及景观网格改编自 **《浙理下沙漫游》1.4.0**，由原作者授权以包名署名，按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可使用。

本版从获授权的场景选取了睡莲池与折桥、长渠和弧形花槽、体育馆西入口及其周边、园路和北庭石台等几何，整理拓扑与分区，适配 Blender 材质、植被和四季控制。另按先前影像参考和建模判断增加亲水石阶、出水水帘、植物、扶手和窗内陈设。具体范围见 [WATERSIDE.md](WATERSIDE.md)。

[waterside.npz](waterside.npz) 属于三维模型数据，随 [模型许可](MODEL-LICENSE.md) 发布。它只存放选取的顶点、面、材质编号、变换和旧版替换索引。未收录漫游程序、其运行时着色器、原始贴图、照片、视频或音频。渲染继续使用下列已注明来源的原工程素材。本版脚本按 [MIT](LICENSE) 开放。

初始工程由 wangmiao520 独立制作。校方地图、新闻和影像用于判断地点、尺度与构造，建筑轮廓、表面、座椅和局部建筑细节在 Blender 中重建。未经现场测量，室内空间与施工进度均为示意。

## v1.1.0 实拍校订

本次参考 2024 年 10 月的下沙校园航拍，按多个视角比对图书馆南北立面、浙理众创空间、教学楼、实验塔楼和中轴景观。建筑尺寸、屋面设备、窗帘和绿植分布含推定。参考影像仅用于观察，仓库未收录航拍、音频或视频截图。新增的六张预览均从三维场景渲染，机位与帧号见 [GALLERY.md](GALLERY.md)。

草地材质复用本页列出的 Poly Haven [grass_ground](https://polyhaven.com/a/grass_ground) 与 [leafy_grass](https://polyhaven.com/a/leafy_grass)，并配合程序生成的草叶实例。沿用原有环境光与扫描素材。本次修改的范围和重建方法见 [FIELD-NOTES.md](FIELD-NOTES.md)。

原创场景、材质节点和预览图按 [CC BY 4.0](MODEL-LICENSE.md) 开放，脚本按 [MIT](LICENSE) 开放。下列地图、字形和第三方素材各自适用原许可。

## 地图

地图依据 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，含[校区边界](https://www.openstreetmap.org/relation/9347234)。[Xiasha-OSM.geojson](Xiasha-OSM.geojson) 按 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 提供。工程中派生的地图数据沿用此许可。请在使用相关影像和数据时保留地图署名。

文件覆盖校区、生活区和部分周边区域。裁剪后修整了道路、水体并补绘路径，坐标由场景局部坐标近似回算为 WGS 84，经度在前、纬度在后。site 表示校区用地，footprint_reference 表示建筑轮廓参考，water_reference 表示水面，street_model 表示调整后的道路中心线，width_model_m 为模型道路宽度（米）。场景在此基础上另行制作了建筑立面、庭院和城市背景。

## 字形与标志

- [lettering.json](lettering.json) 和 [makers.json](makers.json) 中的常规字形轮廓取自 [Noto Sans CJK SC Bold 2.004](https://github.com/notofonts/noto-cjk)，© 2014–2021 Adobe。[SIL Open Font License 1.1](NotoSans-OFL.txt)。
- [reliefs.json](reliefs.json) 中的图书馆馆名和理学院字牌按实景外轮廓重建。题字及标识的权利归各自权利人所有。
- 看台校名采用独立绘制的座位点阵，见 [seats.json](seats.json)。南门题字、丝绸博物馆馆徽等参考校方照片重建。博物馆采用简体楷书表现，保留款识位置。
- 世纪广场国旗前的红石圆台采用[浙江理工大学校徽](https://www.zstu.edu.cn/info/1052/1084.htm)中心图案。弧线和翼纹按石材嵌花重建。校徽等标志不在本项目的开放许可范围内。
- 学校名称、校徽、题字及其他第三方标志仅用于呈现地点。本项目与浙江理工大学及参考影像制作者无隶属关系。

## 贴图、环境和扫描模型

[Poly Haven 资产许可](https://polyhaven.com/license)为 CC0。日景和晚霞使用通用环境光，另取石块、植物和建筑表面作为场景素材。下列名称链接至各项素材的原始页面。

**天空**

[kloofendal_48d_partly_cloudy_puresky](https://polyhaven.com/a/kloofendal_48d_partly_cloudy_puresky) · [qwantani_sunset_puresky](https://polyhaven.com/a/qwantani_sunset_puresky)

**石块与植被**

[boulder_01](https://polyhaven.com/a/boulder_01) · [namaqualand_boulder_02](https://polyhaven.com/a/namaqualand_boulder_02) · [namaqualand_boulder_04](https://polyhaven.com/a/namaqualand_boulder_04) · [rock_07](https://polyhaven.com/a/rock_07) · [rock_moss_set_02](https://polyhaven.com/a/rock_moss_set_02) · [shrub_02](https://polyhaven.com/a/shrub_02) · [shrub_03](https://polyhaven.com/a/shrub_03) · [fern_02](https://polyhaven.com/a/fern_02) · [flower_gazania](https://polyhaven.com/a/flower_gazania)

**地面、建筑表面与四季场景**

[aerial_asphalt_01](https://polyhaven.com/a/aerial_asphalt_01) · [asphalt_02](https://polyhaven.com/a/asphalt_02) · [bark_brown_01](https://polyhaven.com/a/bark_brown_01) · [brick_wall_003](https://polyhaven.com/a/brick_wall_003) · [brown_mud_leaves_01](https://polyhaven.com/a/brown_mud_leaves_01) · [brushed_concrete](https://polyhaven.com/a/brushed_concrete) · [chinese_cedar_bark](https://polyhaven.com/a/chinese_cedar_bark) · [concrete_floor_02](https://polyhaven.com/a/concrete_floor_02) · [concrete_pavement_02](https://polyhaven.com/a/concrete_pavement_02) · [concrete_pavers_03](https://polyhaven.com/a/concrete_pavers_03) · [concrete_slab_wall_02](https://polyhaven.com/a/concrete_slab_wall_02) · [concrete_tiles_02](https://polyhaven.com/a/concrete_tiles_02) · [concrete_wall_004](https://polyhaven.com/a/concrete_wall_004) · [granite_tile_03](https://polyhaven.com/a/granite_tile_03) · [granite_tile_04](https://polyhaven.com/a/granite_tile_04) · [japanese_camphor_bark](https://polyhaven.com/a/japanese_camphor_bark) · [large_red_bricks](https://polyhaven.com/a/large_red_bricks) · [leafy_grass](https://polyhaven.com/a/leafy_grass) · [plastered_wall](https://polyhaven.com/a/plastered_wall) · [rock_boulder_cracked](https://polyhaven.com/a/rock_boulder_cracked) · [rock_face_03](https://polyhaven.com/a/rock_face_03) · [rocky_terrain_02](https://polyhaven.com/a/rocky_terrain_02) · [sandstone_blocks_08](https://polyhaven.com/a/sandstone_blocks_08) · [terrazzo_tiles](https://polyhaven.com/a/terrazzo_tiles) · [asphalt_track](https://polyhaven.com/a/asphalt_track) · [worn_asphalt](https://polyhaven.com/a/worn_asphalt) · [grass_ground](https://polyhaven.com/a/grass_ground) · [trident_maple_bark](https://polyhaven.com/a/trident_maple_bark) · [tree_small_02](https://polyhaven.com/a/tree_small_02)

[ambientCG 许可](https://docs.ambientcg.com/license/)为 CC0。使用了 [Granite001B](https://ambientcg.com/view?id=Granite001B)、[Granite002B](https://ambientcg.com/view?id=Granite002B) 与 [Granite005A](https://ambientcg.com/view?id=Granite005A) 的花岗岩颜色、高度及粗糙度图，并根据场景调色及调整尺度。

## 建筑与校园影像参考

- [尚＋产教融合大楼的层数、光伏与绿色建筑设计](https://news.zstu.edu.cn/info/1003/50476.htm)
- [主楼与裙房的高度、外墙用材](https://www.zstu.edu.cn/info/1059/10891.htm)
- [二号楼和新建风雨球场](https://news.zstu.edu.cn/info/1033/52356.htm)
- [科研实验楼及生活一区五号楼项目](https://news.zstu.edu.cn/info/1033/51980.htm)
- [校园影像参考 · Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Zhejiang_Sci-Tech_University_27.JPG)
- [校园地图](https://www.zstu.edu.cn/info/1001/10059.htm)
- [学校风光](https://www.zstu.edu.cn/xxgk/xyfg/xsxq.htm)
- [本科招生网](https://zs.zstu.edu.cn/info/1059/2141.htm)
- [校友网影集](https://alumni.zstu.edu.cn/jmxc/xyfg_xsxq_.htm)
- [补充照片](https://alumni.zstu.edu.cn/jmxc/xyfg_xsxq_/13.htm)
- [图书馆正面](https://alumni.zstu.edu.cn/info/1099/2150.htm)
- [喷泉与棕榈](https://alumni.zstu.edu.cn/info/1099/2151.htm)
- [图书馆夜景](https://alumni.zstu.edu.cn/info/1099/2152.htm)
- [世纪广场](https://alumni.zstu.edu.cn/info/1099/2144.htm)
- [体育场结构](https://alumni.zstu.edu.cn/info/1099/2146.htm)
- [万人体育场](https://news.zstu.edu.cn/info/1033/47426.htm)
- [补充照片](https://news.zstu.edu.cn/info/1033/49698.htm)
- [补充照片](https://news.zstu.edu.cn/info/1033/47102.htm)
- [补充照片](https://tidenews.com.cn/tmh_news.html?id=68fb78fda48ba90001f3d280)
- [北田径场](https://jiangong.zstu.edu.cn/info/1116/5006.htm)
- [体育馆立面](https://alumni.zstu.edu.cn/info/1099/2147.htm)
- [宝铎楼正面](https://alumni.zstu.edu.cn/info/1099/2165.htm)
- [钟盘与侧面](https://alumni.zstu.edu.cn/info/1099/2166.htm)
- [宝铎楼与连廊](https://alumni.zstu.edu.cn/info/1099/2167.htm)
- [落成报道](https://news.zstu.edu.cn/info/1033/19840.htm)
- [丝绸博物馆](https://news.zstu.edu.cn/info/1033/25052.htm)
- [补充照片](https://alumni.zstu.edu.cn/__local/9/59/EE/84C4597A93367D72170D8FD8ADD_41EC9975_1C724.jpg)
- [补充照片](https://admission.zstu.edu.cn/upload/20220225/4cfed428-4056-4acf-b073-e7536c3543ca.jpeg)
- [校园精神](https://www.zstu.edu.cn/info/1052/1084.htm)
- [新建项目信息](https://dwgk.zstu.edu.cn/info/1069/2074.htm)
