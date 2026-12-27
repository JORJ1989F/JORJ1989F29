# Renders one plush character's full set of frames to match the original picture set, then packs the sheets.
# venv/bin/python make_sheet.py <spec.json> <orig-frames.json> <out-dir>
# Produced by Jack Orville Rose Jr.
import sys, os, math, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, plush
from mathutils import Vector

spec = json.load(open(sys.argv[1])); orig = json.load(open(sys.argv[2])); out = sys.argv[3]; os.makedirs(out, exist_ok=True)
name = os.path.basename(sys.argv[1])[:-5]
scene = plush.reset(); plush.COL = scene.collection; toy = plush.Toy(spec).build()
turn = plush.empty('turn'); toy.root.parent = turn; turn.rotation_euler = (0, 0, math.radians(spec.get('yaw', 32)))
cam = plush.camera(scene, 0)
samples = int(os.environ.get('PLUSH_SAMPLES', '40')); scene.cycles.samples = samples

def bbox_alpha(path):
    from PIL import Image
    im = Image.open(path); return im.getchannel('A').point(lambda a: 255 if a > 8 else 0).getbbox(), im.size

# ---- size: the plush stands as tall in the picture as the original did in its idle pose
oi = orig['anims']['idle']['f'][0]; target_h = oi[3]
scene.render.resolution_x = scene.render.resolution_y = 400; cam.data.ortho_scale = 3.2
plush.pose(toy, 'idle', 0, 6); scene.cycles.samples = 4; scene.render.filepath = os.path.join(out, '_cal.png'); bpy.ops.render.render(write_still=True)
bb, _ = bbox_alpha(scene.render.filepath); h_px = bb[3] - bb[1]
units = 3.2 * h_px / 400   # world height of the toy
ppu = target_h / units      # pixels per world unit in the final pictures
side = int(math.ceil(ppu * 3.0)); scene.render.resolution_x = scene.render.resolution_y = side; cam.data.ortho_scale = side / ppu
scene.cycles.samples = samples
print('calibrated', name, 'units', round(units, 3), 'target', target_h, 'canvas', side, flush=True)

frames = {}; t0 = time.time()
def render_anim(kind, a):
    n = len(a['f']); res = []
    for i in range(n):
        sq = plush.pose(toy, kind, i, n); p = os.path.join(out, '%s_%02d.png' % (kind, i)); scene.render.filepath = p
        bpy.ops.render.render(write_still=True)
        fx, fy = plush.foot_px(scene, cam, (toy.root.matrix_world.translation.x if kind == 'down' else turn.matrix_world.translation.x, 0, 0))
        res.append((p, fx, fy, round(sq, 2)))
    return res
for part in ('anims', 'more'):
    src = orig['anims'] if part == 'anims' else (orig.get('more') or {}).get('anims', {})
    for kind, a in src.items():
        frames[(part, kind)] = (a, render_anim(kind, a))
        print(kind, len(a['f']), 'frames', round(time.time() - t0), 's', flush=True)
json.dump({'%s|%s' % k: [[r[0], r[1], r[2], r[3]] for r in v[1]] for k, v in frames.items()}, open(os.path.join(out, '_frames.json'), 'w'))
json.dump({'ppu': ppu, 'side': side}, open(os.path.join(out, '_cal.json'), 'w'))

# ---- a portrait for the talk box: the head, close, a little turned
from PIL import Image
plush.pose(toy, 'idle', 0, 6); hw = toy.head.matrix_world.translation
scene.render.resolution_x = scene.render.resolution_y = 320; cam.data.ortho_scale = 1.45 * spec.get('height', 1.0) * spec.get('portrait', 1.0)
el = math.radians(10); cam.location = (hw.x, hw.y - 12 * math.cos(el), hw.z + 12 * math.sin(el) - .05); cam.rotation_euler = (math.pi / 2 - el, 0, 0)
scene.cycles.samples = max(samples, 64); scene.render.filepath = os.path.join(out, '_face.png'); bpy.ops.render.render(write_still=True)
print('done', name, round(time.time() - t0), 's', flush=True)
