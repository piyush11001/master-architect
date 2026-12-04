"""master-architect Blender helpers (version-safe for Blender 4.2 - 5.x).

Load inside Blender (MCP execute code or `blender -b --python`):
    import importlib.util, sys
    spec = importlib.util.spec_from_file_location("mp_helpers", r"<skill>/scripts/blender/mp_helpers.py")
    mp = importlib.util.module_from_spec(spec); spec.loader.exec_module(mp)
or paste the file into a Text datablock "mp_helpers.py" and `exec(bpy.data.texts["mp_helpers.py"].as_string())`.

Rules followed (see references/blender/*): nodes found by TYPE not name, enums read from RNA,
engine set inside try/except, colours on shader inputs (not material.diffuse_color only),
real-world texture scale via Mapping = 1 / tile size in metres.
"""
import math
import os
import datetime as _dt

import bpy
import bmesh
from mathutils import Vector, Euler

VERSION = bpy.app.version  # e.g. (5, 2, 0)


# ------------------------------------------------------------------ scene / units / collections
def set_units_metric(scale=1.0):
    us = bpy.context.scene.unit_settings
    us.system = 'METRIC'
    us.scale_length = scale
    us.length_unit = 'METERS'
    return us


def collection(name, parent=None):
    """Get or create a collection linked under parent (default: scene root)."""
    col = bpy.data.collections.get(name)
    if col is None:
        col = bpy.data.collections.new(name)
    parent = parent or bpy.context.scene.collection
    if col.name not in [c.name for c in parent.children]:
        try:
            parent.children.link(col)
        except RuntimeError:
            pass
    return col


def link_to(obj, col):
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col.objects.link(obj)
    return obj


def enum_items(rna_struct, prop):
    """Valid identifiers of an enum property, read from RNA (never hard-code)."""
    return [i.identifier for i in rna_struct.bl_rna.properties[prop].enum_items]


# ------------------------------------------------------------------ render engine / colour management
def eevee_id():
    return 'BLENDER_EEVEE_NEXT' if (4, 2, 0) <= VERSION < (5, 0, 0) else 'BLENDER_EEVEE'


def set_engine(name='CYCLES'):
    """name: 'CYCLES' or 'EEVEE'. Returns the identifier actually set."""
    sc = bpy.context.scene
    ident = eevee_id() if name.upper().startswith('EEVEE') else name
    try:
        sc.render.engine = ident
    except TypeError:
        # message lists valid engines; fall back to the first EEVEE-like or Cycles
        for alt in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT', 'CYCLES'):
            try:
                sc.render.engine = alt
                ident = alt
                break
            except TypeError:
                continue
    return sc.render.engine


def cycles_quality(samples=256, denoise=True, adaptive_threshold=0.01, max_bounces=12, use_gpu=True):
    sc = bpy.context.scene
    set_engine('CYCLES')
    cy = sc.cycles
    cy.samples = samples
    cy.use_adaptive_sampling = True
    cy.adaptive_threshold = adaptive_threshold
    cy.use_denoising = denoise
    cy.max_bounces = max_bounces
    for attr, v in (('glossy_bounces', 6), ('transmission_bounces', 12), ('transparent_max_bounces', 16)):
        if hasattr(cy, attr):
            setattr(cy, attr, v)
    if hasattr(cy, 'caustics_reflective'):
        cy.caustics_reflective = False
        cy.caustics_refractive = False
    if use_gpu:
        try:
            prefs = bpy.context.preferences.addons['cycles'].preferences
            for dev_type in ('OPTIX', 'CUDA', 'HIP', 'ONEAPI', 'METAL'):
                try:
                    prefs.compute_device_type = dev_type
                    prefs.get_devices()
                    if any(d.type == dev_type for d in prefs.devices):
                        for d in prefs.devices:
                            d.use = True
                        cy.device = 'GPU'
                        break
                except TypeError:
                    continue
        except Exception:
            pass
    return cy


def color_management(view='AgX', look=None, exposure=0.0, gamma=1.0):
    vs = bpy.context.scene.view_settings
    for v in (view, 'AgX', 'Filmic', 'Standard'):
        try:
            vs.view_transform = v
            break
        except TypeError:
            continue
    if look:
        try:
            vs.look = look
        except TypeError:
            pass
    vs.exposure = exposure
    vs.gamma = gamma
    return vs.view_transform


# ------------------------------------------------------------------ shader node helpers
def node_by_type(nt, type_name):
    return next((n for n in nt.nodes if n.type == type_name), None)


def principled(mat):
    if not mat.use_nodes:
        try:
            mat.use_nodes = True  # deprecated in 5.x (always on), harmless
        except Exception:
            pass
    return node_by_type(mat.node_tree, 'BSDF_PRINCIPLED')


def sock(node, *names, kind=None, out=False):
    """First socket matching any of names (and socket type kind, e.g. 'RGBA')."""
    socks = node.outputs if out else node.inputs
    for n in names:
        for s in socks:
            if s.name == n and (kind is None or s.type == kind) and getattr(s, 'enabled', True):
                return s
    for n in names:
        for s in socks:
            if s.name == n and (kind is None or s.type == kind):
                return s
    return None


def set_in(node, value, *names):
    s = sock(node, *names)
    if s is not None:
        s.default_value = value
    return s


def mix_rgb(nt, blend='MIX', fac=0.5):
    """Version-safe colour mix node -> (node, fac_in, a_in, b_in, out)."""
    n = nt.nodes.new('ShaderNodeMix')
    n.data_type = 'RGBA'
    try:
        n.blend_type = blend
    except TypeError:
        pass
    f = sock(n, 'Factor', kind='VALUE')
    f.default_value = fac
    return n, f, sock(n, 'A', kind='RGBA'), sock(n, 'B', kind='RGBA'), sock(n, 'Result', kind='RGBA', out=True)


def material(name, color=(0.5, 0.5, 0.5), roughness=0.5, metallic=0.0, transmission=0.0,
             ior=1.45, emission=None, emission_strength=0.0, alpha=1.0):
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    p = principled(mat)
    c4 = tuple(color) + (1.0,) if len(color) == 3 else tuple(color)
    set_in(p, c4, 'Base Color')
    set_in(p, roughness, 'Roughness')
    set_in(p, metallic, 'Metallic')
    set_in(p, transmission, 'Transmission Weight', 'Transmission')
    set_in(p, ior, 'IOR')
    set_in(p, alpha, 'Alpha')
    if emission is not None:
        set_in(p, tuple(emission) + (1.0,), 'Emission Color', 'Emission')
        set_in(p, emission_strength, 'Emission Strength')
    mat.diffuse_color = c4  # viewport colour only
    return mat


GLASS_PRESETS = {
    'clear': dict(color=(0.92, 0.95, 0.95), roughness=0.0, transmission=1.0, ior=1.52),
    'tinted': dict(color=(0.55, 0.65, 0.68), roughness=0.02, transmission=1.0, ior=1.52),
    'frosted': dict(color=(0.9, 0.92, 0.92), roughness=0.35, transmission=1.0, ior=1.52),
}


def glass(name='GLASS_clear', kind='clear'):
    return material(name, **GLASS_PRESETS[kind])


# ------------------------------------------------------------------ photoreal PBR (real-world scale, colour spaces, variation)
MAP_KEYS = {
    'color': ('diff', 'albedo', 'basecolor', 'base_color', 'color', 'col'),
    'rough': ('rough', 'roughness'),
    'normal': ('nor_gl', 'normal_gl', 'normal', 'nor', 'nrm'),
    'disp': ('disp', 'displacement', 'height'),
    'ao': ('ao', 'ambientocclusion'),
    'metal': ('metal', 'metallic', 'metalness'),
}


def find_maps(folder):
    """Map role -> file path from a texture folder (Poly Haven / ambientCG naming)."""
    found = {}
    files = [f for f in os.listdir(folder) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.exr', '.tif', '.tiff'))]
    for role, keys in MAP_KEYS.items():
        for f in sorted(files):
            low = f.lower()
            if role == 'normal' and ('_dx' in low or 'nor_dx' in low):
                continue  # DirectX normals: green flipped; prefer GL
            if any(k in low for k in keys):
                found.setdefault(role, os.path.join(folder, f))
    return found


def _img(nt, path, non_color, projection='BOX', blend=0.25):
    n = nt.nodes.new('ShaderNodeTexImage')
    n.image = bpy.data.images.load(path, check_existing=True)
    n.image.colorspace_settings.name = 'Non-Color' if non_color else 'sRGB'
    n.projection = projection
    if projection == 'BOX':
        n.projection_blend = blend
    return n


def pbr_material(name, maps, size_m=(1.0, 1.0), projection='BOX', coords='Object',
                 bump_strength=0.15, color_variation=0.08, rough_variation=0.15, noise_scale=0.8):
    """Photoreal PBR material.
    maps: dict role->path (use find_maps) ; size_m: real tile size (w,h) in metres.
    projection BOX + Object coords = no UVs needed for walls/slabs (triplanar-like);
    use projection='FLAT', coords='UV' when the mesh is UV-unwrapped at real scale (B044).
    Adds macro colour + roughness variation (kills repetition) and bump from height.
    """
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    p = principled(mat)
    nt = mat.node_tree
    tc = nt.nodes.new('ShaderNodeTexCoord')
    mp_ = nt.nodes.new('ShaderNodeMapping')
    mp_.inputs['Scale'].default_value = (1.0 / size_m[0], 1.0 / size_m[1], 1.0 / size_m[0])
    nt.links.new(sock(tc, coords, out=True), mp_.inputs['Vector'])
    vec = sock(mp_, 'Vector', out=True)

    # large-scale noise used for variation (object space, independent of tiling)
    noise = nt.nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = noise_scale
    nt.links.new(sock(tc, 'Object', out=True), noise.inputs['Vector'])
    nfac = sock(noise, 'Factor', 'Fac', out=True)

    if 'color' in maps:
        ci = _img(nt, maps['color'], False, projection)
        nt.links.new(vec, ci.inputs['Vector'])
        col_out = sock(ci, 'Color', out=True)
        if 'ao' in maps:
            ao = _img(nt, maps['ao'], True, projection)
            nt.links.new(vec, ao.inputs['Vector'])
            m, f, a, b, o = mix_rgb(nt, 'MULTIPLY', 0.6)
            nt.links.new(col_out, a); nt.links.new(sock(ao, 'Color', out=True), b)
            col_out = o
        if color_variation > 0:
            hsv = nt.nodes.new('ShaderNodeHueSaturation')
            m2 = nt.nodes.new('ShaderNodeMapRange')
            m2.inputs['To Min'].default_value = 1.0 - color_variation
            m2.inputs['To Max'].default_value = 1.0 + color_variation
            nt.links.new(nfac, m2.inputs['Value'])
            nt.links.new(sock(m2, 'Result', out=True), hsv.inputs['Value'])
            nt.links.new(col_out, hsv.inputs['Color'])
            col_out = sock(hsv, 'Color', out=True)
        nt.links.new(col_out, sock(p, 'Base Color'))

    if 'rough' in maps:
        ri = _img(nt, maps['rough'], True, projection)
        nt.links.new(vec, ri.inputs['Vector'])
        r_out = sock(ri, 'Color', out=True)
        if rough_variation > 0:
            m, f, a, b, o = mix_rgb(nt, 'OVERLAY', rough_variation)
            nt.links.new(r_out, a); nt.links.new(sock(noise, 'Color', out=True), b)
            r_out = o
        nt.links.new(r_out, sock(p, 'Roughness'))
    if 'metal' in maps:
        mi = _img(nt, maps['metal'], True, projection)
        nt.links.new(vec, mi.inputs['Vector'])
        nt.links.new(sock(mi, 'Color', out=True), sock(p, 'Metallic'))

    normal_out = None
    if 'normal' in maps:
        ni = _img(nt, maps['normal'], True, projection)
        nt.links.new(vec, ni.inputs['Vector'])
        nm = nt.nodes.new('ShaderNodeNormalMap')
        if coords != 'UV':
            # tangent-space normal maps need UVs; with box/object projection fall back to bump from height
            nm.space = 'OBJECT'
        nt.links.new(sock(ni, 'Color', out=True), nm.inputs['Color'])
        normal_out = sock(nm, 'Normal', out=True) if coords == 'UV' else None
    if 'disp' in maps:
        di = _img(nt, maps['disp'], True, projection)
        nt.links.new(vec, di.inputs['Vector'])
        bump = nt.nodes.new('ShaderNodeBump')
        bump.inputs['Strength'].default_value = bump_strength
        bump.inputs['Distance'].default_value = 0.01
        nt.links.new(sock(di, 'Color', out=True), bump.inputs['Height'])
        if normal_out is not None:
            nt.links.new(normal_out, bump.inputs['Normal'])
        normal_out = sock(bump, 'Normal', out=True)
    if normal_out is not None:
        nt.links.new(normal_out, sock(p, 'Normal'))
    return mat


def procedural_concrete(name='CONC_board', base=(0.46, 0.45, 0.43), board_h=0.15, rough=(0.55, 0.85)):
    """Board-formed concrete without image files (mid-grey, horizontal board lines, stains)."""
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    p = principled(mat)
    nt = mat.node_tree
    tc = nt.nodes.new('ShaderNodeTexCoord')
    obj = sock(tc, 'Object', out=True)
    wave = nt.nodes.new('ShaderNodeTexWave')
    wave.wave_type = 'BANDS'
    try:
        wave.bands_direction = 'Z'
    except TypeError:
        pass
    wave.inputs['Scale'].default_value = 1.0 / board_h / 6.28
    wave.inputs['Distortion'].default_value = 1.5
    nt.links.new(obj, wave.inputs['Vector'])
    noise = nt.nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = 3.0
    noise.inputs['Detail'].default_value = 12.0
    nt.links.new(obj, noise.inputs['Vector'])
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = (base[0] * 0.75, base[1] * 0.75, base[2] * 0.75, 1)
    ramp.color_ramp.elements[1].color = tuple(base) + (1,)
    m, f, a, b, o = mix_rgb(nt, 'MULTIPLY', 0.15)
    nt.links.new(sock(noise, 'Factor', 'Fac', out=True), sock(ramp, 'Factor', 'Fac'))
    nt.links.new(sock(ramp, 'Color', out=True), a)
    nt.links.new(sock(wave, 'Color', out=True), b)
    nt.links.new(o, sock(p, 'Base Color'))
    rr = nt.nodes.new('ShaderNodeMapRange')
    rr.inputs['To Min'].default_value, rr.inputs['To Max'].default_value = rough
    nt.links.new(sock(noise, 'Factor', 'Fac', out=True), rr.inputs['Value'])
    nt.links.new(sock(rr, 'Result', out=True), sock(p, 'Roughness'))
    bump = nt.nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = 0.25
    nt.links.new(sock(wave, 'Factor', 'Fac', out=True), bump.inputs['Height'])
    nt.links.new(sock(bump, 'Normal', out=True), sock(p, 'Normal'))
    return mat


def assign(obj, mat, slot=0):
    if obj.data is None:
        return obj
    if len(obj.data.materials) <= slot:
        obj.data.materials.append(mat)
    else:
        obj.data.materials[slot] = mat
    return obj


# ------------------------------------------------------------------ geometry
def prism(name, pts, z0, height, col=None, mat=None):
    """Extrude a closed plan polygon (list of (x,y) metres) from z0 by height."""
    bm = bmesh.new()
    verts = [bm.verts.new((x, y, z0)) for x, y in pts]
    face = bm.faces.new(verts)
    bmesh.ops.recalc_face_normals(bm, faces=[face])
    if face.normal.z > 0:
        face.normal_flip()
    ext = bmesh.ops.extrude_face_region(bm, geom=[face])
    top = [v for v in ext['geom'] if isinstance(v, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, verts=top, vec=(0, 0, height))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    (col or bpy.context.scene.collection).objects.link(ob)
    if mat:
        assign(ob, mat)
    return ob


def box(name, x0, y0, z0, x1, y1, z1, col=None, mat=None):
    return prism(name, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z0, z1 - z0, col, mat)


def bevel(obj, width=0.008, segments=2, harden=True):
    """Small bevel so edges catch light (the #1 realism fix)."""
    m = obj.modifiers.get('MP_Bevel') or obj.modifiers.new('MP_Bevel', 'BEVEL')
    m.width = width
    m.segments = segments
    m.limit_method = 'ANGLE'
    m.angle_limit = math.radians(30)
    if hasattr(m, 'harden_normals'):
        m.harden_normals = harden
    return m


def boolean_cut(target, cutter, apply=False):
    m = target.modifiers.new('MP_Cut_' + cutter.name, 'BOOLEAN')
    m.operation = 'DIFFERENCE'
    m.object = cutter
    try:
        m.solver = 'EXACT'
    except TypeError:
        pass
    cutter.hide_render = True
    cutter.display_type = 'WIRE'
    if apply:
        bpy.context.view_layer.objects.active = target
        bpy.ops.object.modifier_apply(modifier=m.name)
    return m


def scatter(proto, points, col, scale_range=(0.85, 1.15), seed=1):
    """Linked duplicates (instances share mesh) with random scale/rotation."""
    import random
    rnd = random.Random(seed)
    out = []
    for i, (x, y, z) in enumerate(points):
        ob = bpy.data.objects.new(f"{proto.name}_{i:03d}", proto.data)
        ob.location = (x, y, z)
        s = rnd.uniform(*scale_range)
        ob.scale = (s, s, s)
        ob.rotation_euler = (0, 0, rnd.uniform(0, 2 * math.pi))
        col.objects.link(ob)
        out.append(ob)
    return out


# ------------------------------------------------------------------ sun + sky at the site
def solar_position(lat, lon, when, tz_hours):
    """Approximate solar (elevation, azimuth from north clockwise) in degrees (NOAA simplified)."""
    doy = when.timetuple().tm_yday
    hour = when.hour + when.minute / 60.0
    g = 2 * math.pi / 365.0 * (doy - 1 + (hour - 12) / 24.0)
    eqt = 229.18 * (0.000075 + 0.001868 * math.cos(g) - 0.032077 * math.sin(g)
                    - 0.014615 * math.cos(2 * g) - 0.040849 * math.sin(2 * g))
    decl = (0.006918 - 0.399912 * math.cos(g) + 0.070257 * math.sin(g) - 0.006758 * math.cos(2 * g)
            + 0.000907 * math.sin(2 * g) - 0.002697 * math.cos(3 * g) + 0.00148 * math.sin(3 * g))
    tst = hour * 60 + eqt + 4 * lon - 60 * tz_hours
    ha = math.radians(tst / 4.0 - 180.0)
    la = math.radians(lat)
    cos_z = math.sin(la) * math.sin(decl) + math.cos(la) * math.cos(decl) * math.cos(ha)
    zen = math.acos(max(-1, min(1, cos_z)))
    el = 90 - math.degrees(zen)
    az = math.degrees(math.atan2(math.sin(ha), math.cos(ha) * math.sin(la) - math.tan(decl) * math.cos(la))) + 180
    return el, az % 360


def sun_and_sky(lat, lon, when=None, tz_hours=5.5, north_deg=0.0, strength=4.0, sky_strength=1.0):
    """Sun lamp + physical sky for the site. north_deg = angle of plan north from +Y (counter-clockwise)."""
    when = when or _dt.datetime(2026, 3, 21, 10, 30)
    el, az = solar_position(lat, lon, when, tz_hours)
    sc = bpy.context.scene
    sun = bpy.data.objects.get('MP_Sun')
    if sun is None:
        sun = bpy.data.objects.new('MP_Sun', bpy.data.lights.new('MP_Sun', 'SUN'))
        sc.collection.objects.link(sun)
    sun.data.energy = strength
    sun.data.angle = math.radians(0.53)
    # direction: light travels FROM the sun; Blender sun points along -Z of its rotation
    rot_z = math.radians(-az + north_deg + 180)
    sun.rotation_euler = Euler((math.radians(90 - el), 0, rot_z), 'XYZ')

    world = sc.world or bpy.data.worlds.new('MP_World')
    sc.world = world
    try:
        world.use_nodes = True
    except Exception:
        pass
    nt = world.node_tree
    sky = node_by_type(nt, 'TEX_SKY') or nt.nodes.new('ShaderNodeTexSky')
    bg = node_by_type(nt, 'BACKGROUND')
    items = enum_items(sky, 'sky_type')
    for pref in ('MULTIPLE_SCATTERING', 'SINGLE_SCATTERING', 'NISHITA', 'HOSEK_WILKIE', 'PREETHAM'):
        if pref in items:
            sky.sky_type = pref
            break
    if hasattr(sky, 'sun_elevation'):
        sky.sun_elevation = math.radians(max(el, 0.5))
        sky.sun_rotation = rot_z
    elif hasattr(sky, 'sun_direction'):
        d = Vector((0, 0, 1))
        d.rotate(sun.rotation_euler)
        sky.sun_direction = d
    if hasattr(sky, 'sun_disc'):
        sky.sun_disc = False  # the lamp already gives the sun
    nt.links.new(sock(sky, 'Color', out=True), bg.inputs['Color'])
    bg.inputs['Strength'].default_value = sky_strength
    return dict(elevation=el, azimuth=az, sky_type=sky.sky_type)


def hdri(path, strength=1.0, rotation_deg=0.0):
    world = bpy.context.scene.world or bpy.data.worlds.new('MP_World')
    bpy.context.scene.world = world
    nt = world.node_tree
    env = node_by_type(nt, 'TEX_ENVIRONMENT') or nt.nodes.new('ShaderNodeTexEnvironment')
    env.image = bpy.data.images.load(path, check_existing=True)
    tc = nt.nodes.new('ShaderNodeTexCoord')
    mp_ = nt.nodes.new('ShaderNodeMapping')
    mp_.inputs['Rotation'].default_value[2] = math.radians(rotation_deg)
    nt.links.new(sock(tc, 'Generated', out=True), mp_.inputs['Vector'])
    nt.links.new(sock(mp_, 'Vector', out=True), env.inputs['Vector'])
    bg = node_by_type(nt, 'BACKGROUND')
    nt.links.new(sock(env, 'Color', out=True), bg.inputs['Color'])
    bg.inputs['Strength'].default_value = strength
    return env


# ------------------------------------------------------------------ cameras
def camera(name, loc, target, lens=24.0, two_point=True, sensor=36.0):
    """Archviz camera. two_point=True keeps verticals vertical (level camera + lens shift)."""
    cam = bpy.data.objects.get(name)
    if cam is None:
        cam = bpy.data.objects.new(name, bpy.data.cameras.new(name))
        bpy.context.scene.collection.objects.link(cam)
    cam.location = loc
    cam.data.lens = lens
    cam.data.sensor_width = sensor
    d = Vector(target) - Vector(loc)
    yaw = math.atan2(d.y, d.x) - math.pi / 2
    if two_point:
        cam.rotation_euler = Euler((math.radians(90), 0, yaw), 'XYZ')
        horiz = math.hypot(d.x, d.y)
        # shift so the target height is framed without tilting: shift = (dz / dist) * lens / sensor
        cam.data.shift_y = max(-0.5, min(0.5, (d.z / max(horiz, 0.01)) * lens / sensor))
    else:
        pitch = math.atan2(d.z, math.hypot(d.x, d.y))
        cam.rotation_euler = Euler((math.radians(90) + pitch, 0, yaw), 'XYZ')
    cam.data.clip_end = 5000
    return cam


def render_still(path, camera_obj=None, res=(2400, 1600), pct=100, fmt='PNG'):
    sc = bpy.context.scene
    if camera_obj:
        sc.camera = camera_obj
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = pct
    if fmt in enum_items(sc.render.image_settings, 'file_format'):
        sc.render.image_settings.file_format = fmt
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
    return path


# ------------------------------------------------------------------ section box (sectional perspective)
def section_cut(objects, plane_point, plane_normal, depth=500.0, name='MP_SectionCutter'):
    """Boolean-cut objects with a big box on the +normal side of the plane (non-destructive)."""
    n = Vector(plane_normal).normalized()
    p = Vector(plane_point)
    cutter = bpy.data.objects.get(name)
    if cutter is None:
        me = bpy.data.meshes.new(name)
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0)
        bm.to_mesh(me)
        bm.free()
        cutter = bpy.data.objects.new(name, me)
        bpy.context.scene.collection.objects.link(cutter)
    cutter.scale = (depth, depth, depth)
    cutter.location = p + n * (depth / 2.0)
    cutter.rotation_euler = n.to_track_quat('Z', 'Y').to_euler()
    for ob in objects:
        if ob.type == 'MESH' and ob is not cutter:
            boolean_cut(ob, cutter)
    return cutter


def level_staff(levels, x=0.0, y=0.0, col=None):
    """Viewport-only level markers: levels = [(name, z), ...]."""
    col = col or collection('MP_Levels')
    out = []
    for nm, z in levels:
        e = bpy.data.objects.new(f"LVL {nm} {z:+.2f}", None)
        e.empty_display_type = 'SINGLE_ARROW'
        e.location = (x, y, z)
        e.hide_render = True
        col.objects.link(e)
        out.append(e)
    return out


def gn_socket(node_group, name, socket_type='NodeSocketFloat', in_out='INPUT'):
    """Add a group interface socket (4.0+ API)."""
    return node_group.interface.new_socket(name, in_out=in_out, socket_type=socket_type)


def gn_set(mod, name, value):
    """Set a Geometry Nodes modifier input by its interface NAME.
    5.2+: mod.properties.inputs.<Socket_N>.value ; older: mod['Socket_N'] = value."""
    ident = None
    for item in mod.node_group.interface.items_tree:
        if getattr(item, 'in_out', None) == 'INPUT' and item.name == name:
            ident = item.identifier
            break
    if ident is None:
        raise KeyError(name)
    props = getattr(mod, 'properties', None)
    if props is not None and hasattr(props, 'inputs') and hasattr(props.inputs, ident):
        getattr(props.inputs, ident).value = value
    else:
        mod[ident] = value
    return ident


def gn_get(mod, name):
    for item in mod.node_group.interface.items_tree:
        if getattr(item, 'in_out', None) == 'INPUT' and item.name == name:
            props = getattr(mod, 'properties', None)
            if props is not None and hasattr(props, 'inputs') and hasattr(props.inputs, item.identifier):
                return getattr(props.inputs, item.identifier).value
            return mod[item.identifier]
    raise KeyError(name)


def report_scene():
    """Short text report used by `look` / QA steps."""
    sc = bpy.context.scene
    meshes = [o for o in sc.objects if o.type == 'MESH']
    no_mat = [o.name for o in meshes if not o.data.materials]
    return dict(blender=bpy.app.version_string, engine=sc.render.engine,
                view=sc.view_settings.view_transform, meshes=len(meshes),
                no_material=no_mat[:20], cameras=[o.name for o in sc.objects if o.type == 'CAMERA'])
