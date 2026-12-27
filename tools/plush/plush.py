# Post Beta plush cast maker. Produced by Jack Orville Rose Jr.
# Builds a stuffed-toy animal from a short description, poses it and renders transparent frames in Blender's Cycles.
# Run: venv/bin/python plush.py <spec.json> <out-dir> [anim ...]
import bpy, bmesh, math, json, sys, os, random
from mathutils import Vector, Euler, Matrix

def hexlin(h, k=1.0):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda v: v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
    return (f(c[0]) * k, f(c[1]) * k, f(c[2]) * k, 1)

# ---------------------------------------------------------------- scene
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles
    c.samples = 48; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 4; c.diffuse_bounces = 3; c.glossy_bounces = 2; c.transparent_max_bounces = 4
    c.use_adaptive_sampling = True; c.adaptive_threshold = .03
    s.render.film_transparent = True; s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'
    s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Punchy'
    s.render.threads_mode = 'FIXED'; s.render.threads = os.cpu_count() or 4
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']
    sky = w.node_tree.nodes.new('ShaderNodeTexGradient'); mp = w.node_tree.nodes.new('ShaderNodeMapping'); co = w.node_tree.nodes.new('ShaderNodeTexCoord'); ramp = w.node_tree.nodes.new('ShaderNodeValToRGB')
    mp.inputs['Rotation'].default_value = (0, -math.pi / 2, 0); w.node_tree.links.new(co.outputs['Generated'], mp.inputs['Vector']); w.node_tree.links.new(mp.outputs['Vector'], sky.inputs['Vector'])
    ramp.color_ramp.elements[0].color = (0.32, 0.30, 0.28, 1); ramp.color_ramp.elements[1].color = (0.62, 0.72, 0.86, 1)
    w.node_tree.links.new(sky.outputs['Fac'], ramp.inputs['Fac']); w.node_tree.links.new(ramp.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = .55
    # a warm key from the upper left, a cool fill, a rim from behind, like the game's own pictures
    def lamp(name, kind, e, rot, col, size=1.0):
        d = bpy.data.lights.new(name, kind); d.energy = e; d.color = col
        if kind == 'AREA': d.size = size
        o = bpy.data.objects.new(name, d); o.rotation_euler = rot; s.collection.objects.link(o); return o
    lamp('key', 'SUN', 3.4, (math.radians(52), 0, math.radians(-38)), (1, .93, .82)).data.angle = math.radians(12)
    lamp('fill', 'SUN', .9, (math.radians(70), 0, math.radians(130)), (.75, .85, 1)).data.angle = math.radians(40)
    lamp('rim', 'SUN', 2.2, (math.radians(-60), 0, math.radians(200)), (1, .96, .9)).data.angle = math.radians(8)
    return s

MATS = {}
def fabric(name, col, kind='fur', sheen=None):
    """Plush fabric: soft diffuse, a sheen that catches the light at the edges, and a fine pile in the bump."""
    key = (name, col, kind)
    if key in MATS: return MATS[key]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hexlin(col)
    rough = {'fur': .92, 'felt': .88, 'cloth': .8, 'leather': .55, 'button': .12, 'plastic': .3, 'metal': .32, 'wood': .6, 'thread': .85, 'glass': .05}[kind]
    b.inputs['Roughness'].default_value = rough
    if kind in ('fur', 'felt', 'cloth', 'thread'):
        b.inputs['Sheen Weight'].default_value = sheen if sheen is not None else {'fur': .9, 'felt': .55, 'cloth': .4, 'thread': .3}[kind]
        b.inputs['Sheen Roughness'].default_value = .45
        b.inputs['Sheen Tint'].default_value = tuple(min(1, v * 1.6 + .25) for v in hexlin(col)[:3]) + (1,)
        n1 = nt.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = {'fur': 260, 'felt': 180, 'cloth': 120, 'thread': 400}[kind]; n1.inputs['Detail'].default_value = 4
        n2 = nt.nodes.new('ShaderNodeTexWave'); n2.inputs['Scale'].default_value = 90; n2.wave_type = 'BANDS'
        mix = nt.nodes.new('ShaderNodeMath'); mix.operation = 'ADD'
        bump = nt.nodes.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = {'fur': .38, 'felt': .22, 'cloth': .3, 'thread': .5}[kind]; bump.inputs['Distance'].default_value = .02
        nt.links.new(n1.outputs['Fac'], mix.inputs[0]); nt.links.new(n2.outputs['Fac'], mix.inputs[1]) if kind == 'cloth' else None
        nt.links.new(mix.outputs[0] if kind == 'cloth' else n1.outputs['Fac'], bump.inputs['Height']); nt.links.new(bump.outputs['Normal'], b.inputs['Normal'])
        # pile: darker in the grooves, lighter on the tips
        hsv = nt.nodes.new('ShaderNodeHueSaturation'); hsv.inputs['Color'].default_value = hexlin(col)
        mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = .86; mr.inputs['To Max'].default_value = 1.08
        nt.links.new(n1.outputs['Fac'], mr.inputs['Value']); nt.links.new(mr.outputs['Result'], hsv.inputs['Value']); nt.links.new(hsv.outputs['Color'], b.inputs['Base Color'])
    if kind == 'metal': b.inputs['Metallic'].default_value = 1
    if kind == 'button': b.inputs['Coat Weight'].default_value = 1; b.inputs['Coat Roughness'].default_value = .05
    if kind == 'glass': b.inputs['Transmission Weight'].default_value = .9; b.inputs['IOR'].default_value = 1.45
    MATS[key] = m; return m

# ---------------------------------------------------------------- shapes
COL = None
def link(o, parent=None):
    COL.objects.link(o)
    if parent: o.parent = parent
    return o

def empty(name, parent=None, at=(0, 0, 0)):
    o = bpy.data.objects.new(name, None); o.location = at; return link(o, parent)

def blob(name, mat, size, at=(0, 0, 0), parent=None, rot=(0, 0, 0), sub=3, taper=None, smooth=True, segs=(32, 20), point=None):
    """A stuffed shape: a sphere stretched to size, softened, with an optional taper (pear shape)."""
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=segs[0], v_segments=segs[1], radius=1)
    for v in bm.verts:
        x, y, z = v.co
        if taper:
            k = 1 + taper * (-z)  # wider at the bottom when taper > 0
            x *= k; y *= k
        if point and y < 0:   # narrower towards the front: a pointed snout
            k = 1 - point * (-y) ** 1.5; x *= k; z *= k
        v.co = Vector((x * size[0], y * size[1], z * size[2]))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = smooth
    o = bpy.data.objects.new(name, me); o.location = at; o.rotation_euler = rot; o.data.materials.append(mat)
    return link(o, parent)

def cyl(name, mat, r, h, at=(0, 0, 0), parent=None, rot=(0, 0, 0), r2=None, segs=24, cap=True):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=cap, cap_tris=False, segments=segs, radius1=r, radius2=r if r2 is None else r2, depth=h)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(name, me); o.location = at; o.rotation_euler = rot; o.data.materials.append(mat)
    m = o.modifiers.new('b', 'BEVEL'); m.width = min(r, h) * .25; m.segments = 3
    return link(o, parent)

def torus(name, mat, R, r, at=(0, 0, 0), parent=None, rot=(0, 0, 0), arc=1.0, scale=(1, 1, 1)):
    bm = bmesh.new(); seg, ring = 40, 12
    vs = []
    for i in range(seg + (0 if arc >= 1 else 1)):
        a = 2 * math.pi * arc * i / seg; row = []
        for j in range(ring):
            b = 2 * math.pi * j / ring; row.append(bm.verts.new(((R + r * math.cos(b)) * math.cos(a) * scale[0], (R + r * math.cos(b)) * math.sin(a) * scale[1], r * math.sin(b) * scale[2])))
        vs.append(row)
    n = len(vs)
    for i in range(n if arc >= 1 else n - 1):
        for j in range(ring): bm.faces.new((vs[i][j], vs[(i + 1) % n][j], vs[(i + 1) % n][(j + 1) % ring], vs[i][(j + 1) % ring]))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(name, me); o.location = at; o.rotation_euler = rot; o.data.materials.append(mat); return link(o, parent)

def stitches(name, mat, pts, parent, r=.012, gap=.55):
    """Running stitches along a path of points: little thread dashes, the mark of a sewn toy."""
    out = []
    for i in range(len(pts) - 1):
        a, b = Vector(pts[i]), Vector(pts[i + 1]); d = b - a; L = d.length
        if L < 1e-5: continue
        mid = a + d * .5; o = cyl(name, mat, r, L * gap, at=mid, parent=parent, segs=8)
        o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); o.modifiers.clear(); out.append(o)
    return out

def ring_pts(c, rx, ry, rz, n=28, axis='x', a0=0, a1=2 * math.pi):
    pts = []
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        if axis == 'x': pts.append((c[0], c[1] + ry * math.cos(a), c[2] + rz * math.sin(a)))
        elif axis == 'y': pts.append((c[0] + rx * math.cos(a), c[1], c[2] + rz * math.sin(a)))
        else: pts.append((c[0] + rx * math.cos(a), c[1] + ry * math.sin(a), c[2]))
    return pts

# ---------------------------------------------------------------- the toy
# Axes: the toy faces -Y (towards the camera before turning), Z is up. 1 unit is about one head width.
class Toy:
    def __init__(s, spec):
        s.S = spec; s.parts = {}

    def build(s):
        S = s.S; sp = S['species']; fur = fabric('fur', S['fur'], 'fur'); belly = fabric('belly', S.get('belly', S['fur']), 'fur')
        inner = fabric('inner', S.get('inner', '#f2a7a0'), 'felt'); thread = fabric('thread', S.get('thread', '#2a1c18'), 'thread')
        coat = fabric('coat', S.get('coat', S['fur']), 'cloth'); trim = fabric('trim', S.get('trim', S.get('coat', S['fur'])), 'felt')
        boot = fabric('boot', S.get('boot', '#5a3a2a'), 'leather'); paw = fabric('paw', S.get('paw', S.get('belly', S['fur'])), 'fur')
        s.root = empty('root'); s.hips = empty('hips', s.root, (0, 0, .44)); s.torso = empty('torso', s.hips, (0, 0, 0))
        H = S.get('height', 1.0)
        # body: a soft pear, with the coat as a second, looser skin
        body = blob('body', fur, (.29, .26, .34), (0, 0, .30), s.torso, taper=.12)
        if S.get('coat'):
            ln = S.get('coatlen', .5)  # 0 short jacket, 1 long robe
            blob('coat', coat, (.315, .285, .27 + .12 * ln), (0, 0, .36 - .08 * ln), s.torso, taper=.16 + .12 * ln)
            zb = .36 - .08 * ln - (.27 + .12 * ln) * .82; rb = .315 * (1 + (.16 + .12 * ln) * .82) * .58
            torus('hem', trim, rb, .026, (0, 0, zb), s.torso, scale=(1, .9, 1))
            torus('collar', trim, .17, .04, (0, -.02, .6), s.torso, scale=(1, .9, 1))
            for i in range(S.get('buttons', 3)):
                blob('btn%d' % i, fabric('btn', S.get('btn', '#f6c445'), 'button'), (.034, .02, .034), (0, -.29, .5 - i * .11), s.torso)
            stitches('coatseam', thread, ring_pts((0, 0, .34 - .1 * ln), .0, .0, 0, 30, 'x', -1.2, 1.2) and [(0, -.3, .56 - k * .055) for k in range(8)], s.torso, r=.007)
        else:
            blob('belly', belly, (.25, .2, .27), (0, -.13, .28), s.torso)
        # a seam down the side of the body
        stitches('sideseam', thread, [(.295 * math.cos(a), .0, .3 + .33 * math.sin(a)) for a in [x * .12 - 1.3 for x in range(22)]], s.torso, r=.007)
        if S.get('cape'):
            cp = fabric('cape', S['cape'], 'cloth'); c = blob('cape', cp, (.34, .08, .36), (0, .2, .32), s.torso, taper=.35); c.rotation_euler = (-.12, 0, 0)
            if S.get('capein'): blob('capein', fabric('capein', S['capein'], 'cloth'), (.32, .06, .34), (0, .15, .32), s.torso, taper=.35).rotation_euler = (-.12, 0, 0)
        if S.get('apron'):
            blob('apron', fabric('apron', S['apron'], 'cloth'), (.2, .06, .22), (0, -.27, .22), s.torso, taper=.2)
        if S.get('stripes'):
            stc = fabric('stripes', S['stripes'], 'cloth')
            for k in range(4): torus('strp%d' % k, stc, .3 - k * .012, .03, (0, 0, .12 + k * .12), s.torso, scale=(1.02, .95, 1))
        if S.get('belt'):
            torus('belt', fabric('belt', S['belt'], 'leather'), .3, .03, (0, 0, .24), s.torso, scale=(1.03, .96, 1)); blob('buckle', fabric('buck', '#e8b440', 'metal'), (.05, .02, .04), (0, -.29, .24), s.torso)
        if S.get('scarf'):
            sc = fabric('scarf', S['scarf'], 'cloth'); torus('scarf', sc, .17, .06, (0, -.02, .64), s.torso, scale=(1, .92, .8))
            blob('scarftail', sc, (.055, .035, .12), (.09, -.18, .52), s.torso, rot=(0, .3, 0))
        if S.get('bag'):
            bg = fabric('bag', S['bag'], 'leather'); blob('bag', bg, (.13, .07, .11), (.27, -.12, .2), s.torso, rot=(0, 0, .3))
            torus('strap', bg, .36, .016, (0, 0, .38), s.torso, rot=(0, math.radians(-40), 0), scale=(1, .88, 1))
        # head
        s.neck = empty('neck', s.torso, (0, 0, .62)); s.head = empty('head', s.neck, (0, 0, .38))
        hs = S.get('head', (.5, .45, .43))
        blob('skull', fur, hs, (0, 0, 0), s.head)
        stitches('headseam', thread, [(0, hs[1] * 1.0 * math.cos(a), hs[2] * 1.0 * math.sin(a)) for a in [math.pi * .1 + k * .1 for k in range(26)]], s.head, r=.008)
        sn = S.get('snout', (.17, .14, .12)); sy = -hs[1] * .82; sz = -hs[2] * .28 + S.get('snoutz', 0)
        mz = fabric('muzzle', S.get('muzzle', S.get('belly', S['fur'])), 'fur')
        if sn[1] > 0: blob('snout', mz, sn, (0, sy, sz), s.head, point=S.get('point', 0))
        nose = fabric('nose', S.get('nose', '#2a1c18'), 'button')
        blob('nose', nose, S.get('nosesize', (.055, .04, .04)), (0, sy - sn[1] * .92, sz + sn[2] * .45), s.head)
        s.eyes = []
        ex, ez = S.get('eyex', .17), S.get('eyez', .06)
        eyem = fabric('eye', '#12100f', 'button'); hi = fabric('hi', '#ffffff', 'plastic')
        for side in (-1, 1):
            ey = -math.sqrt(max(.01, 1 - (ex / hs[0]) ** 2 - (ez / hs[2]) ** 2)) * hs[1] * .98
            es = S.get('eyes', 1.0); e = blob('eye%d' % side, eyem, (.075 * es, .032, .088 * es), (side * ex, ey, ez), s.head, rot=(0, 0, side * -.35))
            blob('hi%d' % side, hi, (.024 * es, .012, .024 * es), (side * ex - .025 * es, ey - .03, ez + .035 * es), s.head)
            s.eyes.append(e)
        # stitched lids, used for blinking and laughing
        s.lids = []
        for side in (-1, 1):
            ey = -math.sqrt(max(.01, 1 - (ex / hs[0]) ** 2 - (ez / hs[2]) ** 2)) * hs[1] * 1.0
            pts = [(side * ex + .07 * math.cos(a), ey - .012, ez + .03 * math.sin(a) - .01) for a in [math.pi * (k / 8) for k in range(9)]]
            st = stitches('lid%d' % side, thread, pts, s.head, r=.011, gap=1.0); s.lids.append(st)
        # mouth: a stitched smile, and a felt opening for talking
        my = sy - sn[1] * .55 if sn[1] > 0 else -hs[1] * .96; mzz = sz - sn[2] * .55 if sn[1] > 0 else -hs[2] * .38
        s.smile = stitches('smile', thread, [(.06 * math.cos(a), my - .01, mzz + .025 * math.sin(a)) for a in [math.pi * (1 + k / 8) for k in range(9)]], s.head, r=.009, gap=1.0)
        s.mouth = blob('mouth', fabric('mouthin', '#7a2a2a', 'felt'), (.045, .02, .035), (0, my - .005, mzz - .01), s.head)
        # cheeks
        if S.get('blush', True):
            bl = fabric('blush', S.get('blushc', '#f08a8a'), 'felt')
            for side in (-1, 1): blob('blush%d' % side, bl, (.05, .012, .03), (side * (ex + .08), -hs[1] * .78, ez - .09), s.head, rot=(0, 0, side * -.6))
        if S.get('face'):
            fc = fabric('facec', S['face'], 'fur'); blob('facepatch', fc, (hs[0] * .78, hs[1] * .5, hs[2] * .5), (0, -hs[1] * .55, -hs[2] * .4), s.head)
        s.ears(fur, inner, thread)
        s.extras(fur, belly, thread)
        # arms and legs: short stuffed limbs on pivots
        s.arms = []
        for side in (-1, 1):
            sh = empty('sh%d' % side, s.torso, (side * .27, 0, .5)); a = coat if S.get('coat') and S.get('sleeves', True) else fur
            blob('arm%d' % side, a, (.075, .075, .17), (side * .03, 0, -.13), sh, rot=(0, side * .12, 0))
            blob('paw%d' % side, paw, (.068, .068, .068), (side * .045, -.01, -.29), sh)
            s.arms.append(sh)
        s.legs = []
        for side in (-1, 1):
            hp = empty('hp%d' % side, s.hips, (side * .13, 0, .05)); lg = fabric('trous', S.get('legs', S['fur']), 'cloth' if S.get('legs') else 'fur')
            blob('leg%d' % side, lg, (.1, .1, .13), (0, 0, -.12), hp)
            blob('boot%d' % side, boot, (.115, .155, .085), (0, -.04, -.31), hp)
            s.legs.append(hp)
        s.tail(fur, belly)
        s.hat()
        s.tool()
        if S.get('glasses'):
            gm = fabric('frame', S['glasses'], 'metal')
            for side in (-1, 1):
                ey = -math.sqrt(max(.01, 1 - (ex / hs[0]) ** 2 - (ez / hs[2]) ** 2)) * hs[1] * 1.05
                torus('lens%d' % side, gm, .075, .011, (side * ex, ey - .02, ez), s.head, rot=(math.pi / 2, 0, 0))
            cyl('bridge', gm, .009, .1, (0, -hs[1] * 1.0, ez + .01), s.head, rot=(0, math.pi / 2, 0))
        s.root.scale = (H, H, H)
        return s

    def ears(s, fur, inner, thread):
        S = s.S; t = S.get('ears', 'round'); hs = S.get('head', (.5, .45, .43))
        for side in (-1, 1):
            if t == 'none': break
            up = S.get('hat') and t in ('pointed', 'long', 'tufted'); e = empty('ear%d' % side, s.head, (side * hs[0] * (.8 if up else .72), .06, hs[2] * (.72 if up else .7))); s.parts['ear%d' % side] = e
            if t == 'pointed':   # fox, cat
                h = S.get('earh', .3); o = cyl('earo%d' % side, fur, .14, h, (0, 0, h * .45), e, r2=.012, segs=16); o.scale = (1, .45, 1)
                i = cyl('eari%d' % side, inner, .085, h * .7, (0, -.035, h * .38), e, r2=.01, segs=16); i.scale = (1, .3, 1)
                if S.get('eartip'): cyl('eart%d' % side, fabric('tip', S['eartip'], 'fur'), .045, h * .25, (0, 0, h * .85), e, r2=.008, segs=12).scale = (1, .5, 1)
                e.rotation_euler = (-.15, side * (-.75 if S.get('hat') else -.55), 0)
            elif t == 'round':   # bear, mouse
                r = S.get('earr', .13); blob('earo%d' % side, fur, (r, r * .45, r), (0, 0, r * .6), e); blob('eari%d' % side, inner, (r * .65, r * .2, r * .65), (0, -r * .3, r * .55), e)
                e.rotation_euler = (0, side * -.5, 0)
            elif t in ('long', 'lop'):   # hare, rabbit
                h = S.get('earh', .55); o = blob('earo%d' % side, fur, (.1, .05, h / 2), (0, 0, h / 2), e); blob('eari%d' % side, inner, (.06, .02, h / 2 * .82), (0, -.04, h / 2), e)
                e.rotation_euler = (0, side * -.18, 0) if t == 'long' else (.15, side * -2.75, 0)
                if t == 'lop': e.location = (side * hs[0] * .9, .04, hs[2] * .55)
            elif t == 'floppy':   # dogs
                h = S.get('earh', .34); blob('earo%d' % side, fabric('earf', S.get('earc', S['fur']), 'fur'), (.11, .05, h / 2), (side * .04, 0, -h / 2 + .06), e)
                e.location = (side * hs[0] * .86, .03, hs[2] * .45); e.rotation_euler = (0, side * -.25, 0)
            elif t == 'tiny':   # otter, mole, walrus
                blob('earo%d' % side, fur, (.06, .035, .05), (0, 0, 0), e); e.location = (side * hs[0] * .82, .04, hs[2] * .55)
            elif t == 'side':   # sheep, goat, pig
                o = blob('earo%d' % side, fur, (.12, .05, .06), (side * .08, 0, 0), e, rot=(0, side * -.4, 0)); blob('eari%d' % side, inner, (.08, .02, .035), (side * .08, -.03, 0), e, rot=(0, side * -.4, 0))
                e.location = (side * hs[0] * .9, 0, hs[2] * .45)
            elif t == 'tufted':   # squirrel
                h = .26; cyl('earo%d' % side, fur, .1, h, (0, 0, h * .45), e, r2=.03, segs=16).scale = (1, .5, 1); blob('tuft%d' % side, fabric('tuft', S.get('tuft', S['fur']), 'fur'), (.04, .03, .09), (0, 0, h), e)
                e.rotation_euler = (0, side * -.25, 0)
        if S.get('horns'):
            hm = fabric('horn', S.get('hornc', '#d9c7a0'), 'plastic')
            for side in (-1, 1):
                if S['horns'] == 'curl': torus('horn%d' % side, hm, .1, .05, (side * hs[0] * .8, .02, hs[2] * .4), s.head, rot=(0, math.pi / 2, 0), arc=.8, scale=(1, 1, 1))
                elif S['horns'] == 'nub': cyl('horn%d' % side, hm, .04, .14, (side * hs[0] * .35, 0, hs[2] * .98), s.head, r2=.015, rot=(0, side * .25, 0))
                elif S['horns'] == 'antler':
                    a = cyl('horn%d' % side, hm, .025, .22, (side * hs[0] * .38, 0, hs[2] * 1.02), s.head, r2=.018, rot=(0, side * .35, 0)); cyl('hornb%d' % side, hm, .018, .12, (side * hs[0] * .5, -.02, hs[2] * 1.12), s.head, r2=.01, rot=(0, side * 1.1, 0))

    def extras(s, fur, belly, thread):
        S = s.S; hs = S.get('head', (.5, .45, .43)); sn = S.get('snout', (.17, .14, .12)); sy = -hs[1] * .82; sz = -hs[2] * .28 + S.get('snoutz', 0)
        if S.get('beard'):
            bd = fabric('beard', S['beard'], 'fur'); blob('beard', bd, (.2, .12, .17), (0, sy + .02, sz - .16), s.head, taper=-.4)
        if S.get('moustache'):
            bd = fabric('mous', S['moustache'], 'fur')
            for side in (-1, 1): blob('mous%d' % side, bd, (.1, .05, .04), (side * .07, sy - sn[1] * .8, sz - .01), s.head, rot=(0, side * .35, 0))
        if S.get('tusks'):
            tk = fabric('tusk', '#f4ecd8', 'plastic')
            for side in (-1, 1): cyl('tusk%d' % side, tk, .022, .12, (side * .08, sy - sn[1] * .7, sz - .1), s.head, r2=.008, rot=(0, side * .2, 0))
        if S.get('teeth'):
            tk = fabric('teeth', '#fbf6ea', 'plastic'); blob('teeth', tk, (.045, .015, .035), (0, sy - sn[1] * .85, sz - sn[2] * .75), s.head)
        if S.get('whiskers'):
            wm = fabric('wh', S['whiskers'], 'thread')
            for side in (-1, 1):
                for k in (-1, 0, 1): cyl('wh%d%d' % (side, k), wm, .005, .22, (side * .16, sy - sn[1] * .6, sz + k * .025), s.head, rot=(0, math.pi / 2 + side * k * .15, side * .2)).modifiers.clear()
        if S.get('mask'):
            mk = fabric('mask', S['mask'], 'fur')
            ex, ez = S.get('eyex', .17), S.get('eyez', .06)
            for side in (-1, 1): blob('mask%d' % side, mk, (.11, .05, .08), (side * ex, -hs[1] * .86, ez), s.head, rot=(0, side * .25, side * -.35))
        if S.get('stripe'):
            stc = fabric('stripe', S['stripe'], 'fur'); blob('stripe', stc, (.09, hs[1] * .9, hs[2] * .55), (0, -.04, hs[2] * .5), s.head)
        if S.get('wool'):
            wl = fabric('wool', S['wool'], 'fur'); r = random.Random(4)
            for k in range(14):
                a = k / 14 * 2 * math.pi; blob('wool%d' % k, wl, (.09, .09, .08), (hs[0] * .55 * math.cos(a), hs[1] * .3 * math.sin(a) + .05, hs[2] * .78 + r.uniform(-.03, .04)), s.head)
        if S.get('cheeks'):
            ck = fabric('cheek', S.get('belly', S['fur']), 'fur')
            for side in (-1, 1): blob('cheekp%d' % side, ck, (.13, .1, .1), (side * .22, -hs[1] * .55, -hs[2] * .38), s.head)
        if S.get('hairtuft'):
            hm = fabric('tuftc', S['hairtuft'], 'fur'); blob('htuft', hm, (.12, .1, .08), (0, -hs[1] * .55, hs[2] * .88), s.head, rot=(.5, 0, 0))
        if S.get('bun'):
            hm = fabric('bun', S['bun'], 'fur'); blob('bun', hm, (.15, .15, .13), (0, .1, hs[2] * 1.02), s.head)

    def tail(s, fur, belly):
        S = s.S; t = S.get('tail', 'none'); tc = fabric('tailc', S.get('tailc', S['fur']), 'fur'); tip = fabric('tailtip', S.get('tailtip', S.get('tailc', S['fur'])), 'fur')
        s.tl = empty('tailroot', s.hips, (0, .3, .12))
        if t == 'bushy':
            blob('tail', tc, (.13, .13, .32), (0, .12, .22), s.tl, rot=(-.7, 0, 0), taper=-.3); blob('tailtip', tip, (.1, .1, .1), (0, .28, .45), s.tl)
        elif t == 'big':   # squirrel
            blob('tail', tc, (.16, .16, .42), (0, .16, .38), s.tl, rot=(-.25, 0, 0), taper=-.25)
        elif t == 'pom': blob('tail', tip, (.09, .09, .09), (0, .02, .02), s.tl)
        elif t == 'thin': cyl('tail', fabric('tthin', S.get('tailc', S.get('inner', S['fur'])), 'felt'), .03, .5, (0, .2, .02), s.tl, r2=.01, rot=(-1.2, 0, 0))
        elif t == 'flat': blob('tail', fabric('tflat', S.get('tailc', '#4a3a30'), 'leather'), (.13, .26, .035), (0, .2, -.05), s.tl, rot=(.25, 0, 0))
        elif t == 'thick': blob('tail', tc, (.08, .08, .3), (0, .18, .02), s.tl, rot=(-1.3, 0, 0), taper=.3)
        elif t == 'curly': torus('tail', tc, .05, .02, (0, .04, .04), s.tl, rot=(math.pi / 2, 0, 0), arc=.85)
        elif t == 'ringed':
            for k in range(5): blob('tailr%d' % k, tc if k % 2 else tip, (.1 - k * .006, .1 - k * .006, .07), (0, .08 + k * .07, .1 + k * .085), s.tl, rot=(-.5, 0, 0))

    def hat(s):
        S = s.S; t = S.get('hat'); hs = S.get('head', (.5, .45, .43))
        if not t: return
        hc = fabric('hat', S.get('hatc', '#17595a'), 'felt'); hb = fabric('hatb', S.get('hatband', S.get('hatc', '#17595a')), 'cloth')
        h = empty('hatroot', s.head, (0, .02, hs[2] * .8)); h.rotation_euler = (S.get('hattilt', -.12), 0, 0); s.hatroot = h; hs = (hs[0] * S.get('hatsize', .8), hs[1] * S.get('hatsize', .8), hs[2])
        if t == 'post':   # a peaked post cap with a badge
            cyl('crown', hc, hs[0] * .86, .2, (0, 0, .09), h, r2=hs[0] * .95); torus('band', hb, hs[0] * .87, .03, (0, 0, .0), h)
            b = blob('peak', fabric('peak', S.get('peakc', '#1d3d3d'), 'leather'), (.3, .2, .025), (0, -hs[1] * .78, -.02), h, rot=(-.2, 0, 0))
            blob('badge', fabric('badge', S.get('badge', '#e0553a'), 'button'), (.05, .02, .035), (0, -hs[0] * .9, .1), h)
        elif t == 'top':
            cyl('crown', hc, hs[0] * .55, .42, (0, 0, .22), h, r2=hs[0] * .6); cyl('brim', hc, hs[0] * 1.0, .03, (0, 0, .0), h); cyl('band', hb, hs[0] * .56, .07, (0, 0, .06), h)
        elif t == 'boater':
            cyl('crown', hc, hs[0] * .7, .16, (0, 0, .08), h); cyl('brim', hc, hs[0] * 1.2, .025, (0, 0, .0), h); cyl('band', hb, hs[0] * .71, .055, (0, 0, .05), h)
        elif t == 'helmet':   # a miner's hat with a lamp
            blob('crown', hc, (hs[0] * .95, hs[1] * .98, .3), (0, 0, .02), h); cyl('brim', hc, hs[0] * 1.05, .03, (0, 0, -.05), h)
            l = cyl('lamp', fabric('lampc', '#d8d4c8', 'metal'), .07, .06, (0, -hs[1] * .95, .1), h, rot=(math.pi / 2 - .2, 0, 0)); blob('glow', fabric('glow', '#fff4c8', 'glass'), (.05, .02, .05), (0, -hs[1] * .99, .1), h)
        elif t == 'witch':
            cyl('brim', hc, hs[0] * 1.15, .03, (0, 0, .0), h); c = cyl('cone', hc, hs[0] * .62, .7, (0, .05, .33), h, r2=.02); c.rotation_euler = (.25, 0, 0); cyl('band', hb, hs[0] * .6, .06, (0, 0, .05), h)
        elif t == 'cap':   # a flat cap
            blob('crown', hc, (hs[0] * .9, hs[1] * .95, .14), (0, -.02, .03), h); blob('peak', hc, (.26, .16, .025), (0, -hs[1] * .78, -.03), h, rot=(-.15, 0, 0))
        elif t == 'beret':
            blob('crown', hc, (hs[0] * .98, hs[1] * .9, .1), (.04, 0, .04), h, rot=(0, .15, 0)); blob('stalk', hc, (.02, .02, .04), (.04, 0, .14), h)
        elif t == 'bellhop':
            cyl('crown', hc, hs[0] * .5, .2, (0, 0, .1), h); cyl('band', hb, hs[0] * .51, .04, (0, 0, .02), h)
            h.location = (.06, .01, hs[2] * .78); h.rotation_euler = (-.1, .18, 0)
        elif t == 'wizard':
            cyl('brim', hc, hs[0] * 1.15, .03, (0, 0, .0), h); cyl('cone', hc, hs[0] * .66, .75, (0, 0, .36), h, r2=.02); cyl('band', hb, hs[0] * .64, .07, (0, 0, .06), h)
        elif t == 'captain':
            cyl('crown', hc, hs[0] * .85, .16, (0, 0, .08), h, r2=hs[0] * 1.0); cyl('band', hb, hs[0] * .86, .05, (0, 0, .01), h)
            blob('peak', fabric('peak', '#15211e', 'leather'), (.3, .2, .025), (0, -hs[1] * .78, -.02), h, rot=(-.2, 0, 0)); blob('badge', fabric('badge', '#f6c445', 'metal'), (.06, .02, .04), (0, -hs[0] * .87, .09), h)
        elif t == 'turban':
            blob('crown', hc, (hs[0] * .95, hs[1] * .95, .22), (0, 0, .06), h); torus('wrap', hb, hs[0] * .78, .07, (0, 0, .0), h)
        elif t == 'crown':
            gm = fabric('gold', '#e8b440', 'metal'); cyl('ring', gm, hs[0] * .5, .12, (0, 0, .05), h, cap=False)
            for k in range(6): a = k / 6 * 2 * math.pi; cyl('pt%d' % k, gm, .04, .1, (hs[0] * .5 * math.cos(a), hs[0] * .5 * math.sin(a), .14), h, r2=.005)
        if S.get('feather'):
            cyl('feather', fabric('feath', S['feather'], 'felt'), .025, .32, (.18, .05, .2), h, r2=.005, rot=(0, -.6, 0))

    def tool(s):
        S = s.S; t = S.get('tool'); side = 1
        if not t: s.toolroot = None; return
        hand = empty('hand', s.arms[0], (-.07, -.05, -.29)); hand.rotation_euler = (.25, -.38, 0); s.toolroot = hand
        wd = fabric('wood', S.get('toolc', '#8a5a34'), 'wood'); mt = fabric('steel', '#b8bcc4', 'metal'); g = fabric('gold2', '#e8b440', 'metal')
        if t == 'mallet':   # Posy's stamp mallet
            cyl('shaft', wd, .025, .9, (0, 0, .25), hand); blob('mhead', fabric('mhead', S.get('toolhead', '#e0a83a'), 'wood'), (.12, .09, .09), (0, 0, .72), hand)
        elif t == 'spyglass': cyl('glass', g, .045, .4, (0, -.1, .05), hand, r2=.035, rot=(1.2, 0, 0))
        elif t == 'gavel': cyl('shaft', wd, .02, .4, (0, 0, .12), hand); cyl('ghead', wd, .06, .2, (0, 0, .34), hand, rot=(0, math.pi / 2, 0))
        elif t == 'key': cyl('shaft', mt, .018, .45, (0, 0, .15), hand); torus('bow', mt, .06, .018, (0, 0, -.1), hand, rot=(math.pi / 2, 0, 0)); cyl('bit', mt, .03, .08, (.03, 0, .36), hand, rot=(0, math.pi / 2, 0))
        elif t == 'pick': cyl('shaft', wd, .022, .7, (0, 0, .2), hand); cyl('pick', mt, .035, .45, (0, 0, .54), hand, r2=.012, rot=(0, math.pi / 2, 0))
        elif t == 'bow': torus('bow', wd, .38, .018, (0, -.05, .05), hand, rot=(0, math.pi / 2, 0), arc=.42); cyl('string', fabric('str', '#f0ead8', 'thread'), .004, .7, (0, .1, .05), hand)
        elif t == 'cutlass': cyl('blade', mt, .03, .55, (0, 0, .32), hand, r2=.012).scale = (1, .25, 1); torus('guard', g, .06, .015, (0, 0, .04), hand, rot=(math.pi / 2, 0, 0), arc=.5)
        elif t == 'staff': cyl('shaft', wd, .025, 1.0, (0, 0, .3), hand); blob('gem', fabric('gem', S.get('gem', '#8fe08a'), 'glass'), (.07, .07, .1), (0, 0, .85), hand)
        elif t == 'shears': cyl('b1', mt, .02, .38, (.02, 0, .22), hand, r2=.006, rot=(0, .12, 0)); cyl('b2', mt, .02, .38, (-.02, 0, .22), hand, r2=.006, rot=(0, -.12, 0))
        elif t == 'cane': cyl('shaft', fabric('cane', S.get('toolc', '#2a1c18'), 'wood'), .02, .75, (0, 0, .05), hand); blob('knob', g, (.04, .04, .04), (0, 0, .43), hand)
        elif t == 'rapier': cyl('blade', mt, .012, .7, (0, 0, .4), hand, r2=.004); torus('guard', g, .05, .012, (0, 0, .04), hand, rot=(math.pi / 2, 0, 0))
        elif t == 'lantern': cyl('lan', fabric('lan', '#2a2a2a', 'metal'), .07, .14, (0, 0, -.12), hand); blob('flame', fabric('fl', '#ffd070', 'glass'), (.05, .05, .06), (0, 0, -.12), hand)
        elif t == 'spear': cyl('shaft', wd, .02, 1.0, (0, 0, .3), hand); cyl('tip', mt, .04, .16, (0, 0, .86), hand, r2=.003)
        elif t == 'rope': torus('coil', fabric('rope', '#c8a070', 'thread'), .12, .03, (0, -.05, 0), hand, rot=(math.pi / 2, 0, 0))
        elif t == 'sack': blob('sack', fabric('sackc', '#c8a878', 'cloth'), (.15, .12, .17), (0, .1, .05), hand)
        elif t == 'stamp': cyl('shaft', wd, .03, .25, (0, 0, .1), hand); cyl('base', fabric('stampb', '#c03030', 'plastic'), .08, .06, (0, 0, -.04), hand)
        elif t == 'clockstaff': cyl('shaft', wd, .022, .9, (0, 0, .25), hand); cyl('clock', fabric('clockb', S.get('toolhead', '#c8c0b0'), 'metal'), .12, .04, (0, 0, .78), hand, rot=(math.pi / 2, 0, 0)); cyl('dial', fabric('dial', '#fbf6ea', 'plastic'), .095, .045, (0, -.005, .78), hand, rot=(math.pi / 2, 0, 0))
        elif t == 'can': cyl('can', fabric('canc', S.get('toolc', '#5aa0b8'), 'metal'), .09, .14, (0, -.05, -.08), hand); cyl('spout', fabric('canc', S.get('toolc', '#5aa0b8'), 'metal'), .015, .2, (.1, -.05, -.04), hand, rot=(0, 1.0, 0))
        elif t == 'umbrella': cyl('shaft', fabric('umb', '#2a2a2a', 'wood'), .02, .75, (0, 0, .05), hand); cyl('canopy', fabric('umbc', S.get('toolc', '#5a5a64'), 'cloth'), .07, .5, (0, 0, .15), hand, r2=.02)
        elif t == 'club': cyl('club', wd, .03, .5, (0, 0, .2), hand, r2=.06)
        elif t == 'dagger': cyl('blade', mt, .025, .3, (0, 0, .2), hand, r2=.005).scale = (1, .3, 1); cyl('hilt', wd, .02, .1, (0, 0, .02), hand)
        elif t == 'basket': torus('handle', fabric('wick', '#b8864e', 'wood'), .07, .012, (0, 0, -.06), hand, rot=(0, math.pi / 2, 0), arc=.5); blob('bask', fabric('wick', '#b8864e', 'wood'), (.1, .08, .07), (0, 0, -.13), hand)
        elif t == 'book': blob('book', fabric('bookc', S.get('toolc', '#3a5a9a'), 'leather'), (.1, .035, .13), (0, -.05, -.03), hand)
        elif t == 'wand': cyl('shaft', wd, .015, .45, (0, 0, .18), hand); blob('star', fabric('star', '#ffd45a', 'plastic'), (.06, .02, .06), (0, 0, .43), hand)

# ---------------------------------------------------------------- poses
def ease(x): return x * x * (3 - 2 * x)

def pose(toy, anim, i, n):
    """Sets the toy for frame i of n of an animation. Soft, squashy toy motion: no bones, only stuffed parts that swing and bounce."""
    S = toy.S; ph = i / max(1, n); w = 2 * math.pi * ph
    R, H, T, N, Hd = toy.root, toy.hips, toy.torso, toy.neck, toy.head
    for o in (R, T, N, Hd): o.rotation_euler = (0, 0, 0)
    H.location = (0, 0, .44); H.rotation_euler = (0, 0, 0); T.scale = (1, 1, 1); R.location = (0, 0, -.045)
    for k, a in enumerate(toy.arms): a.rotation_euler = (0, (-1 if k == 0 else 1) * .12, 0)
    for l in toy.legs: l.rotation_euler = (0, 0, 0)
    if toy.tl: toy.tl.rotation_euler = (0, 0, 0)
    face = 'smile'; squash = 1.0
    A0, A1 = toy.arms; L0, L1 = toy.legs
    if anim in ('idle', 'back_idle', 'blink', 'talk'):
        b = math.sin(w); squash = 1 + .025 * b; T.scale = (1 - .012 * b, 1 - .012 * b, 1 + .025 * b); Hd.rotation_euler = (.03 * math.sin(w + 1), 0, .04 * math.sin(w * .5))
        A0.rotation_euler = (.05 * b, -.14, 0); A1.rotation_euler = (-.05 * b, .14, 0); toy.tl.rotation_euler = (0, .15 * math.sin(w), 0) if toy.tl else None
        if anim == 'blink': face = 'shut'
        if anim == 'talk': face = 'open' if i % 2 == 0 else 'smile'; Hd.rotation_euler = (.06 * math.sin(w * 2), 0, .05 * math.sin(w))
    elif anim in ('walk', 'back_walk', 'run'):
        sp = 1.6 if anim == 'run' else 1.0; s_ = math.sin(w); c_ = math.cos(w)
        L0.rotation_euler = (.55 * sp * s_, 0, 0); L1.rotation_euler = (-.55 * sp * s_, 0, 0)
        A0.rotation_euler = (-.6 * sp * s_, -.18, 0); A1.rotation_euler = (.6 * sp * s_, .18, 0)
        H.location = (0, 0, .44 + .045 * sp * abs(c_)); T.rotation_euler = ((.18 if anim == 'run' else .05), 0, .06 * s_)
        squash = 1 + .03 * abs(c_); T.scale = (1, 1, squash)
        if toy.tl: toy.tl.rotation_euler = (0, .3 * s_, 0)
    elif anim == 'attack':
        k = [0, .3, 1, 1, .6, .2][min(i, 5)]; wind = [0, 1, 0, 0, 0, 0][min(i, 5)]
        A1.rotation_euler = (-2.4 * wind + 1.3 * k, .3, 0); A0.rotation_euler = (.4 * k, -.3, 0); T.rotation_euler = (.25 * k - .1 * wind, 0, -.3 * k + .2 * wind)
        H.location = (0, -.12 * k, .44); L0.rotation_euler = (-.4 * k, 0, 0); L1.rotation_euler = (.3 * k, 0, 0); face = 'grit' if k > .2 else 'smile'
    elif anim == 'hurt':
        T.rotation_euler = (-.35, 0, .15); Hd.rotation_euler = (-.3, 0, .2); A0.rotation_euler = (-1.2, -.6, 0); A1.rotation_euler = (-1.0, .6, 0); H.location = (0, .1, .40); face = 'shut'
        T.scale = (1.06, 1.06, .9) if i == 0 else (1, 1, 1)
    elif anim == 'down':
        R.rotation_euler = (0, math.pi / 2 - .06, 0); R.location = (-.55, 0, .26); A0.rotation_euler = (0, -1.2, 0); A1.rotation_euler = (0, 1.2, 0); face = 'shut'
    elif anim == 'win':
        j = abs(math.sin(w)); H.location = (0, 0, .44 + .16 * j); A0.rotation_euler = (-2.6, -.4, 0); A1.rotation_euler = (-2.6, .4, 0); face = 'laugh'; T.scale = (1 - .03 * j, 1 - .03 * j, 1 + .05 * j)
    elif anim == 'jump':
        k = [0, 1, .6][min(i, 2)]; H.location = (0, 0, .44 + .3 * k); L0.rotation_euler = (.5 * k, 0, 0); L1.rotation_euler = (-.3 * k, 0, 0); A0.rotation_euler = (-1.4 * k, -.4, 0); A1.rotation_euler = (-1.4 * k, .4, 0)
        T.scale = (1.05, 1.05, .9) if i == 0 else (.96, .96, 1.08)
    elif anim == 'cast':
        k = [0, .5, 1, .7][min(i, 3)]; A0.rotation_euler = (-1.8 * k, -.3, 0); A1.rotation_euler = (-2.0 * k, .3, 0); Hd.rotation_euler = (.2 * k, 0, 0); H.location = (0, 0, .44 + .05 * k)
    elif anim == 'block':
        A0.rotation_euler = (-1.5, -.9, 0); A1.rotation_euler = (-1.5, .9, 0); T.rotation_euler = (.2, 0, 0); H.location = (0, 0, .40); face = 'grit'; L0.rotation_euler = (-.3, 0, 0)
    elif anim == 'daze':
        T.rotation_euler = (0, .2 * math.sin(w), 0); Hd.rotation_euler = (.15, .25 * math.sin(w + 1), 0); A0.rotation_euler = (0, -.5, 0); A1.rotation_euler = (0, .5, 0); face = 'daze'
    elif anim == 'laugh':
        b = abs(math.sin(w)); T.rotation_euler = (-.12 * b, 0, 0); Hd.rotation_euler = (-.2 * b, 0, 0); A0.rotation_euler = (-.6, -.4, 0); A1.rotation_euler = (-.6, .4, 0); face = 'laugh'; H.location = (0, 0, .44 + .03 * b)
    elif anim == 'gasp':
        T.rotation_euler = (-.15, 0, 0); A0.rotation_euler = (-1.1, -.7, 0); A1.rotation_euler = (-1.1, .7, 0); face = 'gasp'; T.scale = (.97, .97, 1.05)
    elif anim == 'tired':
        b = math.sin(w); T.rotation_euler = (.35, 0, 0); Hd.rotation_euler = (.25, 0, 0); A0.rotation_euler = (.2, -.05, 0); A1.rotation_euler = (.2, .05, 0); H.location = (0, 0, .38 + .02 * b); face = 'shut'
    faceset(toy, face)
    if anim.startswith('back'): R.rotation_euler = (R.rotation_euler[0], R.rotation_euler[1], math.pi)
    return squash

def faceset(toy, face):
    eyes_open = face in ('smile', 'open', 'grit', 'gasp', 'daze')
    for e in toy.eyes: e.hide_render = not eyes_open; e.scale = (1, 1, .55 if face == 'grit' else 1.15 if face == 'gasp' else 1)
    for o in toy.head.children:
        if o.name.startswith('hi'): o.hide_render = not eyes_open
    for st in toy.lids:
        for o in st: o.hide_render = eyes_open
        for o in st: o.scale = (1, 1, 1)
    # laughing lids curve up, shut lids curve down
    for st in toy.lids:
        for o in st: o.location.z = o.location.z
    toy.mouth.hide_render = face not in ('open', 'gasp', 'laugh'); toy.mouth.scale = (1.3, 1, 1.6) if face == 'gasp' else (1.2, 1, 1.2) if face == 'laugh' else (1, 1, 1)
    for o in toy.smile: o.hide_render = face in ('gasp',)

# ---------------------------------------------------------------- camera and frames
def camera(scene, yaw, height=1.0):
    cd = bpy.data.cameras.new('cam'); cd.type = 'ORTHO'; cd.ortho_scale = 2.6
    c = bpy.data.objects.new('cam', cd); scene.collection.objects.link(c); scene.camera = c
    # looking down a little, the toy turned towards the viewer's right like the original pictures
    el = math.radians(18); d = 12
    c.location = (0, -d * math.cos(el), d * math.sin(el) + .9 * height); c.rotation_euler = (math.pi / 2 - el, 0, 0)
    return c

def foot_px(scene, cam, pt):
    from bpy_extras.object_utils import world_to_camera_view
    v = world_to_camera_view(scene, cam, Vector(pt)); r = scene.render
    return v.x * r.resolution_x, (1 - v.y) * r.resolution_y
