"""Batch 59: futuristic, eleventh set. Puffy inflated forms and folded planes.
Procedural builders, owned geometry, original designs. Metres, Z up, front -Y."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity
import proc_common as pc
from warm_living import _ext, _soft, _pill
from classic_living import _rot, _move
from dining_office import _cable
from modern_b26 import _cut
from modern_b34 import _rug, _quad
from fut_b49 import _rrect, _oval, _ring, _loop, _band, _smooth_pts
from fut_b51 import _disc_xz
from fut_b52 import _ground


def _puff(name, w, d, h, loc, r=None, crown=0.02):
    """A pillowy rounded block: a soft box with a large bevel and crowned faces so it reads as inflated."""
    r = r if r is not None else min(w, d, h) * 0.42
    o, _ = pc.soft_box(name, (w, d, h), loc, r, 10, crown, 0.0, False)
    return o


def _superell(name, a, b, c, loc, e=0.45, nu=96, nv=48):
    """A smooth superellipsoid (half-axes a, b, c; e < 1 squares it off) for pillowy gloss or opal
    pieces where a bevelled box would show its facets."""
    import bmesh
    def sp(w, m): return math.copysign(abs(w) ** m, w)
    verts = [(0, 0, -c)]
    for j in range(1, nv):
        v = -math.pi / 2 + math.pi * j / nv
        for i in range(nu):
            u = 2 * math.pi * i / nu
            cv = sp(math.cos(v), e)
            verts.append((a * cv * sp(math.cos(u), e), b * cv * sp(math.sin(u), e), c * sp(math.sin(v), e)))
    verts.append((0, 0, c))
    faces = []
    for i in range(nu):
        faces.append((0, 1 + (i + 1) % nu, 1 + i))
    for j in range(nv - 2):
        r0 = 1 + j * nu; r1 = r0 + nu
        for i in range(nu):
            faces.append((r0 + i, r0 + (i + 1) % nu, r1 + (i + 1) % nu, r1 + i))
    top = len(verts) - 1; r0 = 1 + (nv - 2) * nu
    for i in range(nu):
        faces.append((r0 + i, r0 + (i + 1) % nu, top))
    me = bpy.data.meshes.new(name); me.from_pydata([(x + loc[0], y + loc[1], z + loc[2]) for x, y, z in verts], [], faces); me.update()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    return o


def _fold(pts, t, width, plane="YZ", off=0.0, bevel=0.004):
    """A folded plane: a polyline profile thickened to t and extruded by width."""
    return pc.extrude("fold", _band(pts, t), width, plane, off, bevel)


# ================================================================== LIVING
def sofa_puffy(W=2.30, D=0.98, H=0.72, seat_h=0.42):
    """Sofa: inflated-looking pillowy upholstered blocks, a thick puffy seat, puffy back and two puffy
    rolled arms, on a recessed gloss plinth."""
    P = {"fabric": [], "base": []}
    zb = 0.06
    P["fabric"].append(_puff("seat", W - 0.36, D - 0.10, seat_h - zb, (0, -0.04, zb + (seat_h - zb) / 2), 0.10))
    P["fabric"].append(_puff("back", W - 0.36, 0.26, H - zb, (0, D / 2 - 0.13, zb + (H - zb) / 2), 0.11))
    for s in (-1, 1):
        P["fabric"].append(_puff(f"arm{s}", 0.20, D, seat_h + 0.16 - zb, (s * (W / 2 - 0.10), 0, zb + (seat_h + 0.16 - zb) / 2), 0.09))
    P["base"].append(_ext("plinth", _rrect(W - 0.30, D - 0.30, 0.05), 0.0, zb + 0.002, 0.003))
    return _ground(P)


def armchair_puffy(W=0.90, D=0.88, H=0.74, seat_h=0.40):
    """Armchair: the pillowy inflated block chair, puffy seat, back and arms, on a recessed plinth."""
    P = {"fabric": [], "base": []}
    zb = 0.06
    P["fabric"].append(_puff("seat", W - 0.32, D - 0.10, seat_h - zb, (0, -0.04, zb + (seat_h - zb) / 2), 0.09))
    P["fabric"].append(_puff("back", W - 0.32, 0.24, H - zb, (0, D / 2 - 0.12, zb + (H - zb) / 2), 0.10))
    for s in (-1, 1):
        P["fabric"].append(_puff(f"arm{s}", 0.18, D, seat_h + 0.14 - zb, (s * (W / 2 - 0.09), 0, zb + (seat_h + 0.14 - zb) / 2), 0.08))
    P["base"].append(_ext("plinth", _rrect(W - 0.26, D - 0.26, 0.05), 0.0, zb + 0.002, 0.003))
    return _ground(P)


def pouf_puffy_ring(Dm=0.60, H=0.40):
    """Pouf: a pillowy upholstered ring with a deeply rounded section around a gloss centre disc
    that sits just below the top."""
    import bmesh
    from shapely.geometry.polygon import orient
    P = {"fabric": [], "shell": []}
    R = Dm / 2; ri = R * 0.38; rc = min(0.09, (R - ri) / 2 - 0.005)
    sec = orient(sbox(ri, 0.0, R, H).buffer(-rc).buffer(rc, quad_segs=10), 1)
    pts = list(sec.exterior.coords)[:-1]
    k0 = min(range(len(pts)), key=lambda i: (pts[i][1], pts[i][0]))
    pts = pts[k0:] + pts[:k0]; pts.append(pts[0])
    o = pc.lathe("ring", pts, 96)
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); o.data.update(); bm.free()
    P["fabric"].append(o)
    P["shell"].append(pc.cyl("disc", ri + 0.01, H - 0.03, (0, 0, 0.0), 64, 0.006))
    return P


def coffee_folded_plane(W=1.10, D=0.60, H=0.36):
    """Coffee table: one gloss plane folded into a Z, top, slanted web and floor plate, with soft
    folds."""
    P = {"shell": []}
    pts = [(-W / 2, 0.008), (W / 2 - 0.28, 0.008), (-W / 2 + 0.28, H - 0.008), (W / 2, H - 0.008)]
    pts = _smooth_pts(pts, 2)
    P["shell"].append(pc.extrude("z", _band(pts, 0.016), D, "XZ", 0.0, 0.004))
    return _ground(P)


def side_folded_c(W=0.45, D=0.40, H=0.52):
    """Side table: a gloss plane folded into a C on its side, slipping under a sofa arm."""
    P = {"shell": []}
    pts = _smooth_pts([(-D / 2, 0.008), (D / 2 - 0.02, 0.008), (D / 2 - 0.008, 0.03), (D / 2 - 0.008, H - 0.03), (D / 2 - 0.02, H - 0.008), (-D / 2, H - 0.008)], 2)
    P["shell"].append(pc.extrude("c", _band(pts, 0.016), W, "YZ", 0.0, 0.004))
    return _ground(P)


def console_folded_wall(W=1.20, D=0.36, H=0.85):
    """Console: one gloss plane folded from the floor up the wall and out as a top, with a small
    folded lip at the front."""
    P = {"shell": []}
    pts = _smooth_pts([(D / 2 - 0.008, 0.008), (D / 2 - 0.10, 0.008), (D / 2 - 0.008, 0.10), (D / 2 - 0.008, H - 0.008), (-D / 2 + 0.02, H - 0.008), (-D / 2 + 0.008, H - 0.06)], 2)
    P["shell"].append(pc.extrude("fold", _band(pts, 0.016), W, "YZ", 0.0, 0.004))
    return _ground(P)


def bookcase_folded_zigzag(W=1.00, D=0.32, H=1.70, n=5):
    """Bookcase: a gloss plane folded in a zigzag between two side panels, forming slanted shelves
    that alternate direction."""
    P = {"shell": []}
    for s in (-1, 1):
        P["shell"].append(pc.extrude(f"side{s}", _rrect(D, H, 0.05, 0, H / 2), 0.025, "YZ", s * (W / 2 - 0.0125), 0.005))
    pts = []
    for k in range(n + 1):
        z = 0.06 + (H - 0.12) * k / n
        x = (-1) ** k * (W / 2 - 0.03)
        pts.append((x, z))
    P["shell"].append(pc.extrude("zig", _band(_smooth_pts(pts, 1), 0.018), D - 0.02, "XZ", 0.0, 0.003))
    for k in range(n + 1):
        z = 0.06 + (H - 0.12) * k / n
        P["shell"].append(pc.box(f"sh{k}", (W - 0.05, D - 0.02, 0.018), (0, 0, z), 0.002))
    return _ground(P)


def tv_unit_puffy_front(W=1.90, D=0.44, H=0.46):
    """Media unit: a gloss carcass with pillowy upholstered drawer fronts that look inflated, on a
    recessed LED plinth."""
    P = {"shell": [], "fabric": [], "base": [], "light": []}
    zb = 0.08
    P["shell"].append(pc.box("body", (W, D - 0.06, H - zb), (0, 0.03, zb + (H - zb) / 2), 0.01))
    n = 3; dw = (W - 0.02) / n
    for k in range(n):
        x = -(W - 0.02) / 2 + dw * (k + 0.5)
        P["fabric"].append(_puff(f"d{k}", dw - 0.01, 0.08, H - zb - 0.02, (x, -D / 2 + 0.04, zb + (H - zb) / 2), 0.035))
    P["base"].append(_ext("plinth", _rrect(W - 0.16, D - 0.14, 0.04), 0.0, zb + 0.002, 0.003))
    P["light"].append(_ext("led", _rrect(W - 0.18, D - 0.16, 0.035).difference(_rrect(W - 0.22, D - 0.20, 0.03)), 0.0, 0.004, 0.0))
    return P


# ================================================================== MAJLIS
def majlis_puffy_floor(W=2.00, D=0.80, H=0.62, seat_h=0.28):
    """Majlis floor seating: a long pillowy floor mattress with a row of puffy back cushions and puffy
    end bolsters."""
    P = {"fabric": [], "accent": []}
    P["fabric"].append(_puff("seat", W, D - 0.06, seat_h, (0, -0.03, seat_h / 2), 0.08))
    n = int(round(W / 0.65)); cw = (W - 0.36) / n
    for k in range(n):
        x = -(W - 0.36) / 2 + cw * (k + 0.5)
        b = _puff(f"bk{k}", cw - 0.02, 0.22, H - seat_h + 0.04, (x, D / 2 - 0.13, seat_h - 0.04 + (H - seat_h + 0.04) / 2), 0.09)
        _rot([b], "x", -6, about=(x, D / 2 - 0.13, seat_h)); P["fabric"].append(b)
    for s in (-1, 1):
        P["accent"].append(_puff(f"bol{s}", 0.18, D - 0.10, 0.30, (s * (W / 2 - 0.09), -0.02, seat_h - 0.02 + 0.15), 0.085))
    return _ground(P)


def majlis_tea_puffy(Dm=0.70, H=0.30):
    """Majlis tea table: a gloss disc top with a puffy upholstered skirt ring wrapping its drum."""
    P = {"shell": [], "fabric": []}
    r = Dm / 2
    P["shell"].append(pc.lathe("top", [(0, H - 0.03), (r, H - 0.03), (r, H - 0.006), (r - 0.006, H), (0, H)], 96))
    P["fabric"].append(_ring("skirt", r * 0.72, (H - 0.03) / 2, (H - 0.03) / 2, 96, 24))
    P["shell"].append(pc.cyl("core", r * 0.70, H - 0.03 + 0.001, (0, 0, 0), 64, 0.0))
    return P


# ================================================================== DINING
def dining_folded_legs(W=1.80, D=0.90, H=0.75):
    """Dining table: a gloss top carried on two gloss planes each folded into a V leg."""
    P = {"top": [], "base": []}
    t = 0.04
    P["top"].append(_ext("top", _rrect(W, D, 0.06), H - t, H, 0.01))
    for s in (-1, 1):
        x = s * W * 0.32
        pts = [(x - 0.22, H - t - 0.008), (x, 0.016), (x + 0.22, H - t - 0.008)]
        P["base"].append(pc.extrude(f"v{s}", _band(pts, 0.022), D - 0.20, "XZ", 0.0, 0.004))
    return _ground(P)


def dining_chair_puffy(W=0.52, D=0.56, H=0.80, seat_h=0.46):
    """Dining chair: a pillowy upholstered seat and puffy back on a slim folded gloss plane frame."""
    P = {"fabric": [], "shell": []}
    zs = seat_h - 0.10
    pts = _smooth_pts([(-D / 2 + 0.04, 0.008), (-D / 2 + 0.08, zs), (D / 2 - 0.08, zs), (D / 2 - 0.04, 0.008)], 1)
    for s in (-1, 1):
        P["shell"].append(pc.extrude(f"fr{s}", _band(pts, 0.016), 0.04, "YZ", s * (W / 2 - 0.05), 0.004))
    P["shell"].append(pc.box("pan", (W - 0.06, D - 0.12, 0.016), (0, 0, zs + 0.008), 0.003))
    P["fabric"].append(_puff("seat", W, D - 0.06, 0.10, (0, -0.02, zs + 0.016 + 0.05), 0.045))
    b = _puff("back", W - 0.04, 0.12, H - seat_h, (0, D / 2 - 0.08, seat_h + (H - seat_h) / 2 - 0.01), 0.05)
    _rot([b], "x", -8, about=(0, D / 2 - 0.08, seat_h)); P["fabric"].append(b)
    for s in (-1, 1):
        P["shell"].append(pc.tube(f"st{s}", [(s * (W / 2 - 0.05), D / 2 - 0.08, zs), (s * (W / 2 - 0.05), D / 2 - 0.07, seat_h + 0.06)], [0.008] * 2, 8))
    return _ground(P)


# ================================================================== BEDROOM
def bed_puffy(mw=1.80, ml=2.00, H=1.10):
    """Bed: a pillowy inflated upholstered surround and headboard of three puffy panels, on a
    recessed gloss plinth."""
    P = {"fabric": [], "base": []}
    zp = 0.08; Wt = mw + 0.20
    P["base"].append(_ext("plinth", _rrect(mw - 0.20, ml - 0.40, 0.10), 0.0, zp + 0.002, 0.003))
    P["fabric"].append(_puff("frame", Wt, ml + 0.14, 0.24, (0, -0.02, zp + 0.12), 0.10))
    yb = ml / 2 + 0.10
    for k, x in enumerate((-Wt / 3, 0.0, Wt / 3)):
        P["fabric"].append(_puff(f"hb{k}", Wt / 3 - 0.02, 0.18, H - zp - 0.18, (x, yb, zp + 0.18 + (H - zp - 0.18) / 2), 0.08))
    from modern_b36 import _bedding
    return _bedding(mw, ml, zp + 0.24 - 0.05, P)


def nightstand_folded(W=0.46, D=0.38, H=0.50):
    """Bedside table: a gloss plane folded into a square spiral, top, side, shelf, with a puffy drawer
    pull-pad."""
    P = {"shell": []}
    pts = _smooth_pts([(-W / 2 + 0.008, 0.008), (W / 2 - 0.008, 0.008), (W / 2 - 0.008, H - 0.008), (-W / 2 + 0.008, H - 0.008), (-W / 2 + 0.008, H * 0.45), (W / 2 - 0.12, H * 0.45)], 1)
    P["shell"].append(pc.extrude("fold", _band(pts, 0.016), D, "XZ", 0.0, 0.004))
    return _ground(P)


def wardrobe_puffy_doors(W=1.80, D=0.62, H=2.20, n=3):
    """Wardrobe: a gloss carcass with tall pillowy upholstered doors that look gently inflated, on a
    recessed plinth."""
    P = {"shell": [], "fabric": [], "base": []}
    zb = 0.08
    P["shell"].append(pc.box("body", (W, D - 0.08, H - zb), (0, 0.04, zb + (H - zb) / 2), 0.01))
    dw = (W - 0.02) / n
    for k in range(n):
        x = -(W - 0.02) / 2 + dw * (k + 0.5)
        P["fabric"].append(_puff(f"d{k}", dw - 0.01, 0.08, H - zb - 0.02, (x, -D / 2 + 0.04, zb + (H - zb) / 2), 0.035))
    P["base"].append(pc.box("plinth", (W - 0.08, D - 0.14, zb), (0, 0.04, zb / 2), 0.002))
    return P


# ================================================================== CHILDREN
def kids_sofa_puffy(W=1.00, D=0.55, H=0.50, seat_h=0.26):
    """Children's sofa: a small pillowy block sofa with a puffy seat, back and arms."""
    P = {"fabric": []}
    P["fabric"].append(_puff("seat", W - 0.24, D - 0.06, seat_h, (0, -0.03, seat_h / 2), 0.07))
    P["fabric"].append(_puff("back", W - 0.24, 0.16, H, (0, D / 2 - 0.08, H / 2), 0.07))
    for s in (-1, 1):
        P["fabric"].append(_puff(f"arm{s}", 0.12, D, seat_h + 0.10, (s * (W / 2 - 0.06), 0, (seat_h + 0.10) / 2), 0.055))
    return _ground(P)


def kids_desk_folded(W=1.00, D=0.55, H=0.58):
    """Children's desk: one gloss plane folded into a desk top and two sides, with a puffy upholstered
    pin-board panel at the back."""
    P = {"shell": [], "fabric": []}
    pts = _smooth_pts([(-W / 2 + 0.008, 0.008), (-W / 2 + 0.008, H - 0.008), (W / 2 - 0.008, H - 0.008), (W / 2 - 0.008, 0.008)], 1)
    P["shell"].append(pc.extrude("fold", _band(pts, 0.018), D, "XZ", 0.0, 0.004))
    b = _puff("board", W - 0.06, 0.05, 0.36, (0, D / 2 - 0.025, H + 0.18), 0.02)
    P["fabric"].append(b)
    P["shell"].append(pc.box("back", (W - 0.04, 0.012, 0.40), (0, D / 2 - 0.006 + 0.0 + 0.0, H + 0.18), 0.002))
    return _ground(P)


# ================================================================== LIGHTING
def pendant_puffy_cloud(W=0.70, drop=0.9):
    """Pendant: a pillowy inflated opal shade like a soft square cushion, glowing, on one cable."""
    P = {"glass": [], "metal": []}
    P["glass"].append(_puff("shade", W, W, 0.18, (0, 0, 0.09), 0.08))
    top = 0.18 + drop
    P["metal"].append(_cable("c", 0, 0, 0.175, top - 0.02, 0.0015))
    P["metal"].append(pc.cyl("canopy", 0.06, 0.02, (0, 0, top - 0.02), 48, 0.003))
    return _ground(P)


def table_lamp_puffy(H=0.36):
    """Table lamp: a pillowy inflated opal cube glowing on a polished disc base."""
    P = {"glass": [], "metal": []}
    w = H - 0.03
    P["glass"].append(_superell("cube", w / 2, w / 2, w / 2, (0, 0, 0.026 + w / 2), 0.40))
    P["metal"].append(pc.lathe("base", [(0, 0), (0.09, 0), (0.092, 0.006), (0.088, 0.031), (0, 0.031)], 64))
    return P


def floor_lamp_folded_blade(H=1.55):
    """Floor lamp: one gloss plane folded from a floor plate up into a tall blade that bends forward
    at the top, an opal LED under the bend."""
    P = {"shell": [], "glass": []}
    pts = _smooth_pts([(-0.16, 0.008), (0.14, 0.008), (-0.02, 0.06), (-0.02, H - 0.20), (0.02, H - 0.05), (0.26, H - 0.008)], 2)
    P["shell"].append(pc.extrude("fold", _band(pts, 0.016), 0.16, "YZ", 0.0, 0.004))
    _rot(P["shell"], "z", 90)
    P["glass"].append(pc.box("led", (0.12, 0.18, 0.004), (0, -0.16, H - 0.03), 0.0))
    return _ground(P)


def wall_light_folded(W=0.30, H=0.22):
    """Wall light: a gloss plane folded into a shallow V away from the wall, an opal LED washing light
    up and down from the fold."""
    P = {"shell": [], "glass": []}
    pts = [(0.0, 0.008), (-0.07, H / 2), (0.0, H - 0.008)]
    P["shell"].append(pc.extrude("v", _band(_smooth_pts(pts, 1), 0.012), W, "YZ", 0.0, 0.003))
    _rot(P["shell"], "z", 0)
    P["glass"].append(pc.box("led", (W - 0.04, 0.012, 0.012), (0, -0.05, H / 2), 0.0))
    return _ground(P)


# ================================================================== BATH / DECOR / RUGS
def bath_mat_puffy(W=0.80, D=0.50):
    """Bath mat: a pillowy quilted mat of rounded puffy squares."""
    P = {"fabric": []}
    n = 4; m = 3
    cw = W / n; cd = D / m
    for i in range(n):
        for j in range(m):
            P["fabric"].append(_ext(f"q{i}{j}", _rrect(cw - 0.006, cd - 0.006, 0.035, -W / 2 + cw * (i + 0.5), -D / 2 + cd * (j + 0.5)), 0.0, 0.024, 0.009))
    return _ground(P)


def vase_puffy(H=0.30):
    """Vase: a pillowy inflated gloss vessel like a soft cushion standing on end, with a small mouth."""
    P = {"ceramic": []}
    w = H * 0.70
    o = _superell("v", w / 2, w * 0.275, H / 2, (0, 0, H / 2), 0.45)
    _cut(o, pc.cyl("mouth", 0.018, 0.10, (0, 0, H - 0.08), 24, 0.0)); P["ceramic"].append(o)
    return _ground(P)


def mirror_puffy_frame(W=0.70, H=0.90):
    """Wall mirror: a mirror in a pillowy upholstered frame that looks inflated; underside at z = 0."""
    P = {"glass": [], "fabric": []}
    fr = _rrect(W, H, 0.12, 0, H / 2).difference(_rrect(W - 0.16, H - 0.16, 0.06, 0, H / 2))
    for k, seg in enumerate([sbox(-W / 2, 0, W / 2, 0.08), sbox(-W / 2, H - 0.08, W / 2, H), sbox(-W / 2, 0.08, -W / 2 + 0.08, H - 0.08), sbox(W / 2 - 0.08, 0.08, W / 2, H - 0.08)]):
        b = seg.bounds
        P["fabric"].append(_puff(f"f{k}", b[2] - b[0], 0.07, b[3] - b[1], ((b[0] + b[2]) / 2, -0.035, (b[1] + b[3]) / 2), 0.03))
    P["glass"].append(pc.extrude("mirror", _rrect(W - 0.12, H - 0.12, 0.05, 0, H / 2), 0.006, "XZ", -0.02))
    return _ground(P)


def rug_puffy_tufts(W=2.00, D=1.40):
    """Rug: a soft rounded field with a grid of raised round tufts in a second tone."""
    o = _rrect(W, D, 0.25)
    dots = [Point(-W / 2 + 0.20 + i * 0.20, -D / 2 + 0.20 + j * 0.20).buffer(0.055, quad_segs=16) for i in range(int((W - 0.30) / 0.20) + 1) for j in range(int((D - 0.30) / 0.20) + 1)]
    return _quad(_rug(o, [("accent", unary_union(dots), False)]), W, D)
