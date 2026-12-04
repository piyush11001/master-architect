"""Run: blender -b --factory-startup --python tests/test_blender_helpers.py -- <out_dir>
Builds a small archviz scene with every helper and renders a low-sample Cycles still.
Exit code 0 = all checks passed."""
import os
import sys
import math
import datetime
import importlib.util
import traceback
import tempfile

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = os.path.abspath(argv[0]) if argv else tempfile.mkdtemp(prefix='mp_blender_test_')
os.makedirs(OUT, exist_ok=True)

spec = importlib.util.spec_from_file_location('mp_helpers', os.path.join(HERE, '..', 'scripts', 'blender', 'mp_helpers.py'))
mp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mp)

fails = []


def check(name, cond, info=''):
    print(('PASS ' if cond else 'FAIL ') + name + (f'  [{info}]' if info else ''))
    if not cond:
        fails.append(name)


def make_test_maps(folder):
    """Fake Poly Haven-style texture set (tiny images) to exercise the PBR loader."""
    os.makedirs(folder, exist_ok=True)
    spec_ = {'brick_diff_1k.png': (0.55, 0.25, 0.18), 'brick_rough_1k.png': (0.7, 0.7, 0.7),
             'brick_nor_gl_1k.png': (0.5, 0.5, 1.0), 'brick_disp_1k.png': (0.5, 0.5, 0.5),
             'brick_ao_1k.png': (0.9, 0.9, 0.9), 'brick_nor_dx_1k.png': (0.5, 0.5, 1.0)}
    for fn, c in spec_.items():
        img = bpy.data.images.new(fn, 8, 8)
        img.pixels = [c[0], c[1], c[2], 1.0] * 64
        img.filepath_raw = os.path.join(folder, fn)
        img.file_format = 'PNG'
        img.save()
    return folder


try:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    mp.set_units_metric()
    check('units metric', bpy.context.scene.unit_settings.system == 'METRIC')

    col = mp.collection('MP_TEST')
    sub = mp.collection('MP_TEST_TREES', col)
    check('collections', 'MP_TEST_TREES' in [c.name for c in col.children])

    eng = mp.set_engine('EEVEE')
    check('eevee engine id', 'EEVEE' in eng, eng)
    cy = mp.cycles_quality(samples=8, denoise=False, use_gpu=False)
    check('cycles set', bpy.context.scene.render.engine == 'CYCLES')
    view = mp.color_management('AgX', exposure=-0.5)
    check('colour management', view in ('AgX', 'Filmic', 'Standard'), view)

    conc = mp.procedural_concrete()
    check('procedural concrete has principled', mp.principled(conc) is not None)
    g = mp.glass('GLASS_clear', 'clear')
    tw = mp.sock(mp.principled(g), 'Transmission Weight', 'Transmission')
    check('glass transmission', tw is not None and abs(tw.default_value - 1.0) < 1e-6)

    maps = mp.find_maps(make_test_maps(os.path.join(OUT, 'tex_brick')))
    check('find_maps roles', set(maps) >= {'color', 'rough', 'normal', 'disp', 'ao'}, str(sorted(maps)))
    check('find_maps prefers GL normal', 'nor_gl' in os.path.basename(maps.get('normal', '')))
    brick = mp.pbr_material('BRICK_red', maps, size_m=(1.2, 1.2))
    imgs = [n for n in brick.node_tree.nodes if n.type == 'TEX_IMAGE']
    cs = {os.path.basename(n.image.filepath): n.image.colorspace_settings.name for n in imgs}
    check('pbr colour map sRGB', any('diff' in k and v == 'sRGB' for k, v in cs.items()), str(cs))
    check('pbr data maps Non-Color', all(v == 'Non-Color' for k, v in cs.items() if 'diff' not in k))
    mapping = next(n for n in brick.node_tree.nodes if n.type == 'MAPPING')
    check('pbr real-world scale', abs(mapping.inputs['Scale'].default_value[0] - 1 / 1.2) < 1e-6)
    brick_uv = mp.pbr_material('BRICK_uv', maps, size_m=(1.2, 1.2), projection='FLAT', coords='UV')
    check('pbr UV variant has normal map node', any(n.type == 'NORMAL_MAP' for n in brick_uv.node_tree.nodes))

    ground = mp.box('Ground', -30, -30, -0.2, 30, 30, 0.0, col, mp.material('GRASS', (0.12, 0.25, 0.06), 0.9))
    bldg = mp.prism('Block_A', [(0, 0), (20, 0), (20, 12), (0, 12)], 0.0, 9.0, col, conc)
    check('prism dims', abs(bldg.dimensions.z - 9.0) < 1e-4 and abs(bldg.dimensions.x - 20) < 1e-4, str(tuple(bldg.dimensions)))
    me = bldg.data
    me.update()
    up = [p for p in me.polygons if p.normal.z > 0.9]
    check('prism normals outward (top face up)', len(up) == 1 and up[0].center.z > 8.9)
    win = mp.box('Cut_win', 4, -1, 1.0, 8, 1, 2.4, col)
    mp.boolean_cut(bldg, win)
    mp.bevel(bldg, 0.01, 2)
    check('bevel + boolean modifiers', {'MP_Bevel'} <= {m.name for m in bldg.modifiers} and any(m.type == 'BOOLEAN' for m in bldg.modifiers))
    mp.box('Wall_brick', 22, 0, 0, 22.3, 12, 3.0, col, brick)
    mp.box('Glass_pane', 4, 0.05, 1.0, 8, 0.07, 2.4, col, g)

    tree = mp.prism('Tree_proto', [(-0.4, -0.4), (0.4, -0.4), (0.4, 0.4), (-0.4, 0.4)], 0, 6, sub, mp.material('FOLIAGE', (0.08, 0.2, 0.05), 0.7))
    inst = mp.scatter(tree, [(-8, -6, 0), (-8, 4, 0), (26, -6, 0)], sub)
    check('scatter shares mesh', all(o.data == tree.data for o in inst))

    sky = mp.sun_and_sky(15.49, 73.83, datetime.datetime(2026, 12, 21, 12, 15), 5.5)
    check('solar noon elevation Goa Dec ~51deg', 45 < sky['elevation'] < 56, f"{sky['elevation']:.1f}")
    check('sky type chosen', bool(sky['sky_type']), sky['sky_type'])
    el, az = mp.solar_position(15.49, 73.83, datetime.datetime(2026, 6, 21, 9, 0), 5.5)
    check('June morning sun in east (az 60-110)', 60 < az < 110, f'{az:.1f}')

    cam = mp.camera('CAM_Hero', (35, -30, 1.65), (10, 6, 6), lens=24)
    check('two-point camera level', abs(cam.rotation_euler.x - math.radians(90)) < 1e-6)
    check('camera shift within range', -0.5 <= cam.data.shift_y <= 0.5, f'{cam.data.shift_y:.3f}')

    ng = bpy.data.node_groups.new('MP_TestGN', 'GeometryNodeTree')
    mp.gn_socket(ng, 'Geometry', 'NodeSocketGeometry')
    mp.gn_socket(ng, 'Geometry', 'NodeSocketGeometry', 'OUTPUT')
    mp.gn_socket(ng, 'Spacing')
    gi, go = ng.nodes.new('NodeGroupInput'), ng.nodes.new('NodeGroupOutput')
    ng.links.new(gi.outputs[0], go.inputs[0])
    gmod = ground.modifiers.new('MP_GN', 'NODES')
    gmod.node_group = ng
    mp.gn_set(gmod, 'Spacing', 1.35)
    check('gn_set/gn_get round trip', abs(mp.gn_get(gmod, 'Spacing') - 1.35) < 1e-6)

    cutter = mp.section_cut([bldg], (10, 6, 0), (0, 1, 0))
    check('section cutter hidden in render', cutter.hide_render)
    mp.level_staff([('GL', 0.0), ('L1', 4.35), ('ROOF', 9.0)])
    rep = mp.report_scene()
    check('no mesh without material (except cutters/proto)',
          all(n.startswith(('Cut_', 'MP_Section', 'Wall_')) or n in ('Block_A',) for n in rep['no_material']), str(rep['no_material']))

    out_png = os.path.join(OUT, 'mp_helpers_test.png')
    bpy.context.scene.cycles.samples = 4
    mp.render_still(out_png, cam, res=(320, 200))
    check('render written', os.path.exists(out_png) and os.path.getsize(out_png) > 1000, out_png)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, 'mp_helpers_test.blend'), copy=True)
    print('REPORT', rep)
except Exception:
    traceback.print_exc()
    fails.append('exception')

print('RESULT', 'OK' if not fails else 'FAILED: ' + ', '.join(fails))
sys.stdout.flush()
os._exit(0 if not fails else 1)
