"""Data integrity checks, Blender text and a portable public scene."""

import bpy
import numpy as np
from campus_core import D, S

VERSION = "校园建筑 1.0"
TITLE = "浙江理工大学下沙校区 · 校园建筑 1.0"
SITE = "https://github.com/wangmiao520/ZSTU-Xiasha-Campus"
CREDIT = "© OpenStreetMap contributors · https://www.openstreetmap.org/copyright"
INTRO = """浙江理工大学下沙校区 · 校园建筑 1.0
本项目为独立制作的三维校园，外观参考校方公开资料、校园影像和地图。
局部尺寸、门厅与设备布局、树木、座椅和周边道路含推测，不能用于测量或施工。

主摄像机保留原有四季航线。查看相机按小键盘 0，F12 渲染单帧。
原航线时间索引见《00_四季环校_制作说明》。建筑摄影相机和推荐帧详见《01_单帧机位索引》。
在大纲视图搜索对象名称，小键盘句点可聚焦所选对象。
新增集合 50 至 56 分管图书馆和湖区、外立面和看台、场馆、尚＋、二号楼、沿途绿化及在建场地。
若要看原来的运动场地，可在大纲视图关闭“56 · 科研实验楼工地”，打开“56 · 旧球场”，同时切换显示器和相机图标。
东看台的蓝色座椅从面向看台的观众左边起排成“浙江理工大学”。
万人体育场的跑道是蓝色，北田径场的跑道是砖红色。"""
PUBLIC_NOTE = (
    """
公开版内嵌贴图，无音轨。可直接编辑和渲染，无需运行脚本。
原创场景按 CC BY 4.0 许可，署名 wangmiao520，转载或改编请链接原项目、注明修改。
https://creativecommons.org/licenses/by/4.0/
地图依据 © OpenStreetMap contributors，ODbL 1.0
https://www.openstreetmap.org/copyright
https://opendatacommons.org/licenses/odbl/1-0/
环境及部分扫描素材来自 Poly Haven 和 ambientCG，CC0。
字形轮廓部分源自 Noto Sans CJK SC（SIL OFL 1.1）。
学校名称、标志和第三方权利不在原创内容授权范围内。详见仓库 CREDITS.md。
"""
    + SITE
)


def label():
    S["校园版本"] = VERSION
    S["版本说明"] = "已更新院落、看台、球馆、屋面和建筑外立面。原有四季运镜保留。"
    S["地图数据"] = CREDIT
    text = D.texts.get("使用说明") or D.texts.new("使用说明")
    text.from_string(INTRO + ("\n\n本机版已内嵌贴图与配乐。" if len(D.sounds) else PUBLIC_NOTE))
    text.use_fake_user = True
    text.cursor_set(0)
    S.render.filepath = "//renders/campus_"
    # Keep the local audio packed. Use a relative fallback for the strip path.
    if S.sequence_editor:
        for strip in S.sequence_editor.strips:
            if strip.type == "SOUND" and strip.sound:
                try:
                    strip.filepath = strip.sound.filepath
                except AttributeError:
                    pass


def check(public=False):
    assert S.frame_start == 1 and S.frame_end == 5280 and S.render.fps == 60
    assert S.camera and S.camera.animation_data
    assert not D.libraries
    packed = [im for im in D.images if im.packed_file]
    assert len(packed) == 113 and all(im.packed_file.size for im in packed)
    assert not [im.name for im in D.images if im.source == "FILE" and not im.packed_file]
    assert all(a.packed_file for a in D.sounds)
    for prefix, key in (
        ("万人体育场", "万人体育场 · 蓝色弹性面层"),
        ("北田径场", "北田径场 · 砖红色弹性面层"),
    ):
        obj = D.objects[prefix + " | 八道塑胶跑道与草坪"]
        assert obj.material_slots[0].name == key
        r, g, b, a = D.materials[key].diffuse_color
        assert b > r if prefix[0] == "万" else r > b
    for word in ("浙江", "理工", "大学"):
        assert any(word in o.name and "蓝白单椅" in o.name for o in S.objects)
    assert "尚＋ | 129 块光伏组件及支架" in S.objects
    assert len([o for o in S.objects if "四跨膜顶" in o.name]) == 2
    assert (
        len([o for o in S.objects if o.type == "MESH" and o.data.name == "生活一区 · 白墙开窗与赭色坡檐"])
        == 6
    )
    mesh_count = verts = faces = lights = 0
    for obj in S.objects:
        if obj.get("版本") != VERSION:
            continue
        if obj.type == "LIGHT":
            lights += 1
            continue
        mesh_count += 1
        m = obj.data
        assert len(m.vertices) > 0 and not m.validate(verbose=False), obj.name
        x = np.empty(len(m.vertices) * 3, "f")
        m.vertices.foreach_get("co", x)
        assert np.isfinite(x).all(), obj.name
        if m.polygons:
            mi = np.empty(len(m.polygons), "i")
            m.polygons.foreach_get("material_index", mi)
            assert min(mi) >= 0 and max(mi) < len(m.materials) and all(m.materials), obj.name
        else:
            assert obj.modifiers and obj.modifiers[0].node_group, obj.name
        verts += len(m.vertices)
        faces += len(m.polygons)
    assert lights == 6
    assert len(D.collections["57 · 建筑摄影机位"].objects) >= 1
    assert D.collections["56 · 旧球场"].hide_render and not D.collections["56 · 科研实验楼工地"].hide_render
    paths = bpy.utils.blend_paths(absolute=False, packed=True, local=False)
    external = [p for p in paths if p and not p.startswith("//")]
    if public:
        assert not D.sounds and not S.sequence_editor and not D.movieclips
        assert not external, external
        assert all(not t.use_module for t in D.texts)
    print(
        "AUDIT",
        dict(
            added_meshes=mesh_count,
            vertices=verts,
            faces=faces,
            added_lights=lights,
            objects=len(S.objects),
            packed=len(packed),
            sounds=len(D.sounds),
            start=S.frame_current,
            absolute_paths=len(external),
            materials=len(D.materials),
        ),
        flush=True,
    )


def sanitize():
    if S.sequence_editor:
        S.sequence_editor_clear()
    for item in list(D.sounds):
        D.sounds.remove(item, do_unlink=True)
    for key in ("配乐", "原镜头索引"):
        if key in S:
            del S[key]
    S.render.use_sequencer = False
    S.render.ffmpeg.audio_codec = "NONE"
    label()
    S["原创场景许可"] = "CC BY 4.0 · wangmiao520 · " + SITE
    note = D.texts.get("00_四季环校_制作说明")
    if note:
        note.from_string(
            note.as_string().split("脚本外的影片处理")[0].rstrip()
            + "\n\n许可和素材出处见《使用说明》和仓库 CREDITS.md。"
        )
        note.cursor_set(0)
    check(True)
