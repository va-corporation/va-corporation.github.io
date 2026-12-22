"""3D emblem of VA Corporation. python scene.py out.npy size samples [t] [ortho] [mode]
t: 0..1 position in the intro animation (0 = still logo)."""
import os, bpy, sys, math, numpy as np
from mathutils import Matrix, Vector
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
from shapely.geometry import Polygon
from shapely.affinity import translate, scale as sscale
from shapely.ops import unary_union

# usage: scene.py outdir_or_file size samples ortho [frames]   (frames > 0: the intro animation, else one still)
out, SIZE, SPP = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
ORTHO = float(sys.argv[4]) if len(sys.argv) > 4 else 3.9
FRAMES = int(sys.argv[5]) if len(sys.argv) > 5 else 0
T = 0.0

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = SPP; c.use_adaptive_sampling = True; c.adaptive_threshold = .015
c.use_denoising = True; c.max_bounces = 7; c.glossy_bounces = 5; c.transparent_max_bounces = 16; c.caustics_reflective = False; c.caustics_refractive = False
c.sample_clamp_indirect = 6; sc.render.use_persistent_data = True; c.seed = 3; sc.render.film_transparent = True
sc.render.resolution_x = sc.render.resolution_y = SIZE; sc.render.resolution_percentage = 100; sc.render.threads_mode = 'AUTO'


def link(o): sc.collection.objects.link(o); return o


def mat(name): m = bpy.data.materials.new(name); m.use_nodes = True; return m, m.node_tree.nodes, m.node_tree.links


def pbr(name, col, metal, rough, coat=0, emit=None, es=0):
    m, n, l = mat(name); b = n['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rough
    b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .04
    if emit: b.inputs['Emission Color'].default_value = (*emit, 1); b.inputs['Emission Strength'].default_value = es
    return m


# ---------- letters: exact chisel ("roof") over the glyph polygons of Montserrat Black
TTF = 'montserrat-900.ttf'
if not os.path.exists(TTF):
    from fontTools.varLib.instancer import instantiateVariableFont
    vf = TTFont(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../assets/fonts/montserrat-var.woff')); vf = instantiateVariableFont(vf, {'wght': 900}); vf.flavor = None; vf.save(TTF)
font = TTFont(TTF); gs = font.getGlyphSet(); cmap = font.getBestCmap()


BAR = {(163, 122): (157, 100), (223, 292): (201, 222), (545, 292): (567, 222), (605, 122): (611, 100)}      # lower, thinner bar: the A stays readable at icon size


def glyph(ch):
    p = RecordingPen(); gs[cmap[ord(ch)]].draw(p); cs, cur = [], []
    for op, a in p.value:
        if op == 'moveTo': cur = [a[0]]
        elif op == 'lineTo': cur.append(a[0])
        elif op in ('qCurveTo', 'curveTo'): cur += list(a)
        elif op in ('closePath', 'endPath'): cs.append([BAR.get(q, q) for q in cur])
    from shapely.geometry import LineString
    from shapely.ops import polygonize

    def wind(p):
        w = 0
        for cc in cs:
            for (ax, ay), (bx, by) in zip(cc, cc[1:] + cc[:1]):
                side = (bx - ax) * (p.y - ay) - (p.x - ax) * (by - ay)
                if ay <= p.y < by and side > 0: w += 1
                elif by <= p.y < ay and side < 0: w -= 1
        return w
    net = unary_union([LineString(cc + cc[:1]) for cc in cs])
    return unary_union([q for q in polygonize(net) if wind(q.representative_point())]).buffer(0)      # non-zero fill, as fonts do


V, A = glyph('V'), glyph('A')
GAP = -118                                   # V and A lean into each other with an even gap
A = translate(A, V.bounds[2] - A.bounds[0] + GAP, 0)
both = unary_union([V, A]); x0, y0, x1, y1 = both.bounds
W = 1.84; SLOPE = .46; YAW = -11; k = W / (x1 - x0)
norm = lambda g: sscale(translate(g, -(x0 + x1) / 2, -(y0 + y1) / 2), k, k, origin=(0, 0))
V, A = norm(V), norm(A)


def rings(g):
    gs_ = [g] if g.geom_type == 'Polygon' else list(g.geoms)
    for q in gs_:
        yield np.array(q.exterior.coords)
        for i in q.interiors: yield np.array(i.coords)


def roof(name, g, front, slope, cap, depth, material, s=.0022):
    """height field over polygon g; front = distance towards the camera of the rim, slope/cap = chisel, depth = side wall."""
    segs = np.concatenate([np.stack([r[:-1], r[1:]], 1) for r in rings(g)])
    bx = g.bounds; xs = np.arange(bx[0] - 3 * s, bx[2] + 4 * s, s); zs = np.arange(bx[1] - 3 * s, bx[3] + 4 * s, s)
    X, Z = np.meshgrid(xs, zs); P = np.stack([X.ravel(), Z.ravel()], 1)
    best = np.full(len(P), 9.); CP = np.zeros_like(P); ins = np.zeros(len(P), bool)
    for a, b in segs:
        d = b - a; L = d @ d
        if L < 1e-12: continue
        t = np.clip(((P - a) @ d) / L, 0, 1); q = a + t[:, None] * d; r = np.hypot(*(P - q).T); m = r < best; best[m] = r[m]; CP[m] = q[m]
        c1 = (a[1] > P[:, 1]) != (b[1] > P[:, 1])
        if abs(d[1]) > 1e-12: ins ^= c1 & (P[:, 0] < (b[0] - a[0]) * (P[:, 1] - a[1]) / d[1] + a[0])
    I = ins.reshape(X.shape); N = np.zeros_like(I)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1): N |= np.roll(np.roll(I, dy, 0), dx, 1)
    use = N.ravel(); snap = use & ~ins; Q = P.copy(); Q[snap] = CP[snap]; h = np.where(ins, np.minimum(best, cap) * slope, 0)
    idx = np.full(len(P), -1); idx[use] = np.arange(use.sum()); G = idx.reshape(X.shape)
    f = np.stack([G[:-1, :-1], G[:-1, 1:], G[1:, 1:], G[1:, :-1]], -1).reshape(-1, 4)
    Ii = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4)
    f = f[(f >= 0).all(1) & Ii.any(1)]
    v = np.stack([Q[use, 0], -(front + h[use]), Q[use, 1]], 1)
    n0 = len(v); wv, wf = [], []
    for r in rings(g):
        for a, b in zip(r[:-1], r[1:]):
            i = n0 + len(wv); wv += [(a[0], -front, a[1]), (b[0], -front, b[1]), (b[0], -front + depth, b[1]), (a[0], -front + depth, a[1])]; wf.append((i, i + 1, i + 2, i + 3))
    me = bpy.data.meshes.new(name); me.from_pydata(np.concatenate([v, np.array(wv)]).tolist(), [], f.tolist() + wf); me.materials.append(material); me.validate(); me.update()
    return link(bpy.data.objects.new(name, me))


gold = pbr('gold', (1.0, .50, .105), 1, .11)
plat = pbr('plat', (.66, .74, .90), 1, .09)
dark = pbr('dark', (.006, .009, .035), .0, .30, coat=1)
L = bpy.data.objects.new('letters', None); link(L)
for nm, g in (('V', V), ('A', A)):
    a = roof(nm + 'g', g, .17, SLOPE, 9, .16, gold); a.parent = L
MIT = dict(join_style=2, mitre_limit=1.9)
rim = unary_union([V.buffer(.058, **MIT), A.buffer(.058, **MIT)]).difference(unary_union([V.buffer(.020, **MIT), A.buffer(.020, **MIT)]))
r_ = roof('rim', rim, .10, 1.0, .010, .20, plat); r_.parent = L
fl = roof('floor', unary_union([V.buffer(.050, **MIT), A.buffer(.050, **MIT)]), .055, 0, 0, .14, dark, s=.01); fl.parent = L
L.location = (0, -1.03, .13); L.rotation_euler = (math.radians(4), 0, math.radians(YAW))

# ---------- planet
bpy.ops.mesh.primitive_uv_sphere_add(segments=256, ring_count=128, radius=1); pl = bpy.context.object; bpy.ops.object.shade_smooth()
m, n, l = mat('planet'); b = n['Principled BSDF']
b.inputs['Base Color'].default_value = (.010, .020, .085, 1); b.inputs['Roughness'].default_value = .34; b.inputs['Coat Weight'].default_value = .8; b.inputs['Coat Roughness'].default_value = .06
tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (.42, -.28, .5 + T * 1.0); l.new(tc.outputs['Object'], mp.inputs['Vector'])


def M(op, a, b=None, c_=None):
    q = n.new('ShaderNodeMath'); q.operation = op
    for k_, v_ in enumerate((a, b, c_)):
        if v_ is None: continue
        if isinstance(v_, (int, float)): q.inputs[k_].default_value = v_
        else: l.new(v_, q.inputs[k_])
    return q.outputs[0]


def ramp(v_, lo, hi, smooth=True):
    q = n.new('ShaderNodeMapRange'); q.interpolation_type = 'SMOOTHSTEP' if smooth else 'LINEAR'; q.inputs['From Min'].default_value = lo; q.inputs['From Max'].default_value = hi; l.new(v_, q.inputs['Value']); return q.outputs[0]


sx = n.new('ShaderNodeSeparateXYZ'); l.new(mp.outputs[0], sx.inputs[0])
lat = M('ARCSINE', sx.outputs[2]); lon = M('ARCTAN2', sx.outputs[1], sx.outputs[0])
near = lambda ang, step, wd: ramp(M('ABSOLUTE', M('SUBTRACT', M('FRACT', M('DIVIDE', ang, math.radians(step))), .5)), .5 - wd, .5)
grid = M('MAXIMUM', near(lat, 15, .022), near(lon, 15, .022))
no = n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1.7; no.inputs['Detail'].default_value = 7; no.inputs['Roughness'].default_value = .62; l.new(mp.outputs[0], no.inputs['Vector'])
land = ramp(no.outputs[0], .49, .56)
vo = n.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 34; l.new(mp.outputs[0], vo.inputs['Vector']); sp = n.new('ShaderNodeSeparateColor'); l.new(vo.outputs['Color'], sp.inputs[0])
city = M('MULTIPLY', M('MULTIPLY', M('SUBTRACT', 1, ramp(vo.outputs['Distance'], .05, .30)), M('POWER', sp.outputs[0], 2.5)), land)
em_ = M('ADD', M('MULTIPLY', city, 13), M('MULTIPLY', grid, M('ADD', .07, M('MULTIPLY', land, .20))))
l.new(em_, b.inputs['Emission Strength']); b.inputs['Emission Color'].default_value = (1, .60, .20, 1)
mc = n.new('ShaderNodeMix'); mc.data_type = 'RGBA'; l.new(land, mc.inputs['Factor']); mc.inputs[6].default_value = (.006, .022, .15, 1); mc.inputs[7].default_value = (.020, .060, .24, 1); l.new(mc.outputs[2], b.inputs['Base Color'])
pl.data.materials.append(m)

# ---------- ring system (own frame, tilted)
R = bpy.data.objects.new('ringframe', None); link(R)
R.matrix_world = Matrix.Rotation(math.radians(-14), 4, 'Y') @ Matrix.Rotation(math.radians(22), 4, 'X')
SPIN = T * 2 * math.pi
NS = 512; an = np.linspace(0, 2 * math.pi, NS, endpoint=False); rr = np.linspace(1.36, 1.74, 14)
vv = [(r * math.cos(a), r * math.sin(a), 0) for r in rr for a in an]
ff = [(i * NS + j, i * NS + (j + 1) % NS, (i + 1) * NS + (j + 1) % NS, (i + 1) * NS + j) for i in range(len(rr) - 1) for j in range(NS)]
me = bpy.data.meshes.new('disc'); me.from_pydata(vv, [], ff); disc = link(bpy.data.objects.new('disc', me)); disc.parent = R
m, n, l = mat('disc'); n.clear(); o = n.new('ShaderNodeOutputMaterial'); mix = n.new('ShaderNodeMixShader'); tr = n.new('ShaderNodeBsdfTransparent'); em = n.new('ShaderNodeEmission')
tc = n.new('ShaderNodeTexCoord'); le = n.new('ShaderNodeVectorMath'); le.operation = 'LENGTH'; l.new(tc.outputs['Object'], le.inputs[0])
no = n.new('ShaderNodeTexNoise'); no.noise_dimensions = '1D'; no.inputs['Scale'].default_value = 26; no.inputs['Detail'].default_value = 5; l.new(le.outputs['Value'], no.inputs['W'])
rp = n.new('ShaderNodeValToRGB'); e = rp.color_ramp.elements; e[0].position = .0; e[0].color = (.05, .55, 1, 1); e[1].position = 1; e[1].color = (1, .50, .10, 1); q = e.new(.45); q.color = (.55, .85, 1, 1); q = e.new(.7); q.color = (1, .80, .42, 1)
mr = n.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 1.74; mr.inputs['From Max'].default_value = 1.36; l.new(le.outputs['Value'], mr.inputs['Value']); l.new(mr.outputs[0], rp.inputs[0]); l.new(rp.outputs[0], em.inputs['Color']); em.inputs['Strength'].default_value = .85
ar = n.new('ShaderNodeMapRange'); ar.inputs['From Min'].default_value = .43; ar.inputs['From Max'].default_value = .68; ar.inputs['To Max'].default_value = .62; l.new(no.outputs[0], ar.inputs['Value'])
l.new(ar.outputs[0], mix.inputs[0]); l.new(tr.outputs[0], mix.inputs[1]); l.new(em.outputs[0], mix.inputs[2]); l.new(mix.outputs[0], o.inputs[0]); me.materials.append(m)

# bright orbit line with comet trails behind the little planets
MOONS = [(-.62, .150, (.02, .55, .95), (.0, .25, .5)), (2.20, .115, (.42, .12, .95), (.12, .0, .4)), (4.02, .095, (.02, .75, .38), (.0, .25, .1))]
bpy.ops.mesh.primitive_torus_add(major_radius=1.56, minor_radius=.0105, major_segments=720, minor_segments=10); to = bpy.context.object; to.parent = R; to.matrix_parent_inverse = Matrix(); bpy.ops.object.shade_smooth(); to.rotation_euler = (0, 0, SPIN); orbit = to
m, n, l = mat('orbit'); n.clear(); o = n.new('ShaderNodeOutputMaterial'); em = n.new('ShaderNodeEmission'); tc = n.new('ShaderNodeTexCoord'); sx = n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Object'], sx.inputs[0])
at = n.new('ShaderNodeMath'); at.operation = 'ARCTAN2'; l.new(sx.outputs[1], at.inputs[0]); l.new(sx.outputs[0], at.inputs[1]); prev = None
for a0, *_ in MOONS:
    s1 = n.new('ShaderNodeMath'); s1.operation = 'SUBTRACT'; s1.inputs[0].default_value = a0; l.new(at.outputs[0], s1.inputs[1])
    d1 = n.new('ShaderNodeMath'); d1.operation = 'DIVIDE'; d1.inputs[1].default_value = 2 * math.pi; l.new(s1.outputs[0], d1.inputs[0])
    f1 = n.new('ShaderNodeMath'); f1.operation = 'FRACT'; l.new(d1.outputs[0], f1.inputs[0])
    g1 = n.new('ShaderNodeMath'); g1.operation = 'MULTIPLY'; g1.inputs[1].default_value = -9; l.new(f1.outputs[0], g1.inputs[0])
    x1_ = n.new('ShaderNodeMath'); x1_.operation = 'EXPONENT'; l.new(g1.outputs[0], x1_.inputs[0])
    if prev: ad = n.new('ShaderNodeMath'); ad.operation = 'ADD'; l.new(prev.outputs[0], ad.inputs[0]); l.new(x1_.outputs[0], ad.inputs[1]); prev = ad
    else: prev = x1_
fi = n.new('ShaderNodeMath'); fi.operation = 'MULTIPLY_ADD'; fi.inputs[1].default_value = 9; fi.inputs[2].default_value = .9; l.new(prev.outputs[0], fi.inputs[0]); l.new(fi.outputs[0], em.inputs['Strength'])
em.inputs['Color'].default_value = (.45, .82, 1, 1); l.new(em.outputs[0], o.inputs[0]); to.data.materials.append(m)

# glitter
rng = np.random.default_rng(7); NP = 2600; ico = []
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1); t0 = bpy.context.object; iv = np.array([v.co[:] for v in t0.data.vertices]); iF = np.array([p.vertices[:] for p in t0.data.polygons]); bpy.data.objects.remove(t0)
aa = rng.uniform(0, 2 * math.pi, NP) + SPIN * .8; ra = np.clip(rng.normal(1.55, .10, NP), 1.33, 1.79); hz = rng.normal(0, .010, NP); sz = rng.uniform(.0022, .0062, NP) * np.where(rng.random(NP) < .05, 2.0, 1)
cen = np.stack([ra * np.cos(aa), ra * np.sin(aa), hz], 1); vs = (cen[:, None] + iv[None] * sz[:, None, None]).reshape(-1, 3); fs = (iF[None] + np.arange(NP)[:, None, None] * len(iv)).reshape(-1, 3)
me = bpy.data.meshes.new('glit'); me.from_pydata(vs.tolist(), [], fs.tolist()); pal = np.array([(1, .62, .18), (1, .86, .6), (.35, .8, 1), (.75, .55, 1)]); ci = rng.choice(4, NP, p=[.46, .22, .24, .08]); br = rng.uniform(.6, 5.5, NP)
at_ = me.attributes.new('gc', 'FLOAT_COLOR', 'POINT'); colr = np.ones((NP, len(iv), 4)); colr[..., :3] = (pal[ci] * br[:, None])[:, None]; at_.data.foreach_set('color', colr.astype(np.float32).ravel())
gl = link(bpy.data.objects.new('glit', me)); gl.parent = R
m, n, l = mat('glit'); n.clear(); o = n.new('ShaderNodeOutputMaterial'); em = n.new('ShaderNodeEmission'); at2 = n.new('ShaderNodeAttribute'); at2.attribute_name = 'gc'; l.new(at2.outputs['Color'], em.inputs['Color']); em.inputs['Strength'].default_value = 1; l.new(em.outputs[0], o.inputs[0]); me.materials.append(m)

MOON_NAMES = []
for i, (a0, r0, col, emi) in enumerate(MOONS):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=r0); s = bpy.context.object; MOON_NAMES.append(s.name); bpy.ops.object.shade_smooth(); s.parent = R; s.matrix_parent_inverse = Matrix(); a = a0 + SPIN; s.location = (1.56 * math.cos(a), 1.56 * math.sin(a), 0)
    s.data.materials.append(pbr('moon%d' % i, col, .15, .22, coat=1, emit=emi, es=.55))


# ---------- light
def area(name, loc, target, size, col, power, sy=None):
    d = bpy.data.lights.new(name, 'AREA'); d.energy = power; d.color = col; d.size = size
    if sy: d.shape = 'RECTANGLE'; d.size_y = sy
    ob = link(bpy.data.objects.new(name, d)); ob.location = loc; ob.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return ob


sweep = -1 if T <= 0 else -1.6 + 3.4 * min(1, T * 1.25)
area('key', (-3.6, -5.2, 4.2), (0, -1, 0), 2.2, (1, .93, .82), 260)
area('sun', (2.6, 3.4, 2.7), (.2, 0, .2), 1.0, (1, .66, .28), 1500)
area('cyan', (-4.2, 2.6, -1.6), (0, 0, 0), 1.6, (.1, .7, 1), 700)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; n = w.node_tree.nodes; l = w.node_tree.links; bg = n['Background']
tc = n.new('ShaderNodeTexCoord'); total = None


def lobe(d, c0, c1, col, k_):
    """light panel seen in reflections: direction, angle where it starts / is full (degrees), colour, strength"""
    global total
    v = Vector(d).normalized(); q = n.new('ShaderNodeVectorMath'); q.operation = 'DOT_PRODUCT'; nz = n.new('ShaderNodeVectorMath'); nz.operation = 'NORMALIZE'; l.new(tc.outputs['Generated'], nz.inputs[0]); l.new(nz.outputs[0], q.inputs[0]); q.inputs[1].default_value = v
    r = n.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; r.inputs['From Min'].default_value = math.cos(math.radians(c0)); r.inputs['From Max'].default_value = math.cos(math.radians(c1)); l.new(q.outputs['Value'], r.inputs['Value'])
    s_ = n.new('ShaderNodeVectorMath'); s_.operation = 'SCALE'; s_.inputs[0].default_value = [x * k_ for x in col]; l.new(r.outputs[0], s_.inputs['Scale'])
    global LAST; LAST = (q.inputs[1], s_.inputs[0])
    if total is None: total = s_.outputs[0]
    else: ad = n.new('ShaderNodeVectorMath'); ad.operation = 'ADD'; l.new(total, ad.inputs[0]); l.new(s_.outputs[0], ad.inputs[1]); total = ad.outputs[0]


lobe((0, 0, 1), 180, 0, (.10, .13, .34), 1.0)                 # night sky
lobe((-1.0, -.85, .35), 46, 16, (1, .95, .86), 1.95)           # big warm window, left
lobe((1.0, -.80, .10), 40, 12, (1, .66, .40), .80)           # sunset, right
lobe((.1, -.75, 1.0), 34, 14, (1, .97, .92), 1.9)             # top
lobe((0, -.8, -1.0), 38, 12, (1, .46, .18), .62)              # warm floor
lobe((.15, -1, .05), 26, 6, (1, .88, .74), .55)               # behind the camera
lobe((-1.9, -.9, .15), 17, 3, (1, .97, .92), 0); BAR_DIR, BAR_ON = LAST                                  # light bar that runs across the metal
lp = n.new('ShaderNodeLightPath'); mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; l.new(lp.outputs['Is Glossy Ray'], mx.inputs['Factor']); mx.inputs[6].default_value = (.03, .045, .13, 1); l.new(total, mx.inputs[7]); l.new(mx.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = 1

cam = bpy.data.cameras.new('cam'); cam.lens = 100; cam.sensor_width = 36; co = link(bpy.data.objects.new('cam', cam)); dist = ORTHO * 100 / 36 ; co.location = (0, -dist, 0); co.rotation_euler = (math.pi / 2, 0, 0); sc.camera = co

from bpy_extras.object_utils import world_to_camera_view
import json, os, time
sc.render.image_settings.file_format = 'OPEN_EXR'; sc.render.image_settings.color_depth = '32'; sc.render.image_settings.color_mode = 'RGBA'
moons = [bpy.data.objects[x] for x in MOON_NAMES]
ease = lambda x: x * x * x * (x * (6 * x - 15) + 10)
clamp = lambda x: max(0., min(1., x))


def pose(t):
    e = .5 - .5 * math.cos(math.pi * t); spin = math.radians(235) * e
    orbit.rotation_euler = (0, 0, spin); gl.rotation_euler = (0, 0, spin * .85)
    for o_, (a0, *_x) in zip(moons, MOONS): o_.location = (1.56 * math.cos(a0 + spin), 1.56 * math.sin(a0 + spin), 0)
    L.rotation_euler = (math.radians(4 - 2 * ease(t)), 0, math.radians(YAW + 22 * ease(clamp((t - .04) / .86))))
    mp.inputs['Rotation'].default_value = (.42, -.28, .5 + .95 * e)
    p = clamp((t - .10) / .66); BAR_DIR.default_value = Vector((-1.9 + 3.8 * p, -.9, .15)).normalized(); k_ = 8.5 * math.sin(math.pi * p) ** .7 if 0 < p < 1 else 0; BAR_ON.default_value = (k_, k_ * .97, k_ * .92)


def corner(x, z, y=-.17): q = world_to_camera_view(sc, co, L.matrix_world @ Vector((x, y, z))); return [q.x, 1 - q.y]


def shoot(name, t):
    pose(t); bpy.context.view_layer.update(); vb, ab = V.bounds, A.bounds
    json.dump({'t': t, 'v': corner(vb[0], vb[3]), 'a': corner(ab[0] + (ab[2] - ab[0]) * (519 + 19) / 844, ab[3]), 'm': corner(vb[2], vb[3]), 'f': corner(ab[2], ab[1])}, open(name + '.json', 'w'))
    sc.render.filepath = name + '.exr'; bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(name + '.exr'); im.colorspace_settings.name = 'Non-Color'; a = np.empty(SIZE * SIZE * 4, np.float32); im.pixels.foreach_get(a); np.save(name + '.npy', a.reshape(SIZE, SIZE, 4)[::-1].astype(np.float16 if FRAMES else np.float32)); bpy.data.images.remove(im); os.remove(name + '.exr')


if FRAMES:
    os.makedirs(out, exist_ok=True)
    for i in range(FRAMES):
        if not os.path.exists(f'{out}/f{i:03d}.npy'): t0_ = time.time(); shoot(f'{out}/f{i:03d}', i / (FRAMES - 1)); print('frame', i, round(time.time() - t0_, 1), 's', flush=True)
else: shoot(out.replace('.npy', ''), 0.0)
print('done', out, flush=True)
