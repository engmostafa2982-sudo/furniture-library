"""Procedural modern dining-room and home-office pieces (batch 04). Every function returns
{slot: [objects]} in metres, Z up, front -Y (wall items: wall at +Y); build_item.py assigns
materials and normalises. Designs are original to this library; sizes follow common Saudi
retail products (dining tables 75 cm high, desks 74-75 cm, seat height 46-48 cm)."""
import bpy, bmesh, math
import numpy as np
from shapely.geometry import Polygon, Point, box as sbox
from shapely import affinity
import proc_common as pc
from bedroom import _rrect, _leg, _sq_leg, _fluted_panel, _case, _fronts, _knob, rug_plain, canvas_framed  # noqa: F401
from arabic import curtain  # noqa: F401


# ---------------------------------------------------------------- shared parts
def _slab(name, shape, z0, t, bevel=0.003):
    """Plan shape (shapely, XY) extruded from z0 up by t with a small edge bevel."""
    o = pc.extrude(name, shape, t, "XY", z0 + t / 2, bevel=bevel)
    return o


def _sector_wall(name, R, t, a0, a1, z0, h, segs=48, round_r=0.012):
    """Curved upright band (chair back / arms): annular sector in plan, radius R (outer),
    thickness t, from angle a0 to a1 (deg, 0 = +X, 90 = +Y), extruded z0..z0+h, edges rounded."""
    ang = np.radians(np.linspace(a0, a1, segs))
    outer = [(R * math.cos(a), R * math.sin(a)) for a in ang]
    inner = [((R - t) * math.cos(a), (R - t) * math.sin(a)) for a in ang[::-1]]
    shp = Polygon(outer + inner).buffer(-round_r * 0.5, join_style=1).buffer(round_r * 0.5, quad_segs=6)
    o = pc.extrude(name, shp, h, "XY", z0 + h / 2, bevel=min(round_r, t * 0.4))
    return o


def _tub_shell(name, R, t, a0, a1, z0, hfun, n=120, prof_n=10):
    """Closed upholstered band: annular sector R-t..R from a0 to a1 (deg), bottom z0, top
    height hfun(angle_deg) with a fully rounded top edge and rounded ends."""
    verts, faces, rings = [], [], []
    for i, ad in enumerate(np.linspace(a0, a1, n)):
        a = math.radians(ad); zt = hfun(ad); c, s_ = math.cos(a), math.sin(a)
        e = min(i, n - 1 - i)                                  # rounded ends: shrink the last rings
        k = 1.0 if e >= 4 else math.sin(math.pi / 2 * (e + 1) / 5)
        rm = R - t / 2; hw = t / 2 * k
        loop = [(rm + hw, z0), (rm + hw, zt - t / 2)]
        loop += [(rm + hw * math.cos(b), zt - t / 2 + t / 2 * math.sin(b) * (0.6 + 0.4 * k)) for b in np.linspace(0, math.pi, prof_n)[1:-1]]
        loop += [(rm - hw, zt - t / 2), (rm - hw, z0)]
        ids = []
        for r_, z in loop:
            ids.append(len(verts)); verts.append((r_ * c, r_ * s_, z))
        rings.append(ids)
    m = len(rings[0])
    for A, B in zip(rings[:-1], rings[1:]):
        for j in range(m):
            j1 = (j + 1) % m
            faces.append((A[j], A[j1], B[j1], B[j]))
    faces.append(tuple(rings[0])); faces.append(tuple(rings[-1][::-1]))
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    o = pc.link(name, me); pc.clean(o)
    return pc.smooth(o, 50)


def _bend(o, k, y0=0.0):
    """Curve a panel in plan: y += k * x^2 (concave towards -Y, the sitter)."""
    for v in o.data.vertices:
        v.co.y += k * v.co.x ** 2
    o.data.update()


def _rect_tube(name, pts, w=0.04, h=0.02):
    """Rectangular-section steel tube along a 2D polyline in the XZ plane (y = 0)."""
    from shapely.geometry import LineString
    ln = LineString(pts).buffer(w / 2, cap_style=2, join_style=2)
    return pc.extrude(name, ln, h, "XZ", 0.0, bevel=0.0015)


def _cable(name, x, y, z0, z1, r=0.0012):
    return pc.cyl(name, r, z1 - z0, (x, y, z0), 8, 0.0)


def _canopy(name, z_ceiling, r=0.06, h=0.03):
    return pc.lathe(name, [(0, z_ceiling), (r, z_ceiling), (r, z_ceiling - h + 0.004), (r - 0.004, z_ceiling - h), (0, z_ceiling - h)], segs=48)


def _caster(name, x, y, r=0.025):
    """Twin-wheel castor: hub housing + two wheels (axis along the arm direction)."""
    out = []
    a = math.atan2(y, x)
    for s in (-1, 1):
        w = pc.cyl(f"{name}w{s}", r, 0.012, (0, 0, -0.006), 24, 0.002)
        w.rotation_euler = (0, math.radians(90), 0); pc.apply_tf(w)
        w.location = (x + s * 0.009 * math.cos(a) - 0.012 * math.cos(a), y + s * 0.009 * math.sin(a) - 0.012 * math.sin(a), r)
        w.rotation_euler = (0, 0, a); pc.apply_tf(w); out.append(w)
    out.append(pc.cyl(f"{name}h", 0.012, 0.03, (x, y, r + 0.005), 16, 0.002))
    return out


# ================================================================ DINING TABLES
def dining_table_sled(W=2.00, D=1.00, H=0.75, top_t=0.035):
    """Rectangular dining table: solid-oak top with a 10 mm under-bevel (knife edge look),
    two black powder-coated steel sled frames (60 x 20 mm flat tube), long centre rail."""
    P = {"top": [], "metal": []}
    o = pc.box("top", (W, D, top_t), (0, 0, H - top_t / 2), 0.004, 3)
    P["top"].append(o)
    fh = H - top_t
    for sx in (-1, 1):
        x = sx * (W / 2 - 0.22)
        fr = _rect_tube(f"sled{sx}", [(-D / 2 + 0.07, 0.01), (-D / 2 + 0.07, fh - 0.01), (D / 2 - 0.07, fh - 0.01), (D / 2 - 0.07, 0.01), (-D / 2 + 0.07, 0.01)], 0.02, 0.06)
        fr.rotation_euler = (0, 0, math.radians(90)); fr.location = (x, 0, 0); pc.apply_tf(fr)
        P["metal"].append(fr)
    P["metal"].append(pc.box("rail", (W - 0.44 - 0.06, 0.04, 0.02), (0, 0, fh - 0.03), 0.0015))
    return P


def dining_table_oval(W=2.40, D=1.10, H=0.75, top_t=0.04):
    """Racetrack (stadium) walnut dining table on two oval tapered pedestal bases, 8-10 seats."""
    P = {"top": [], "base": []}
    r = D / 2
    top = sbox(-W / 2 + r, -r, W / 2 - r, r).union(Point(-W / 2 + r, 0).buffer(r, quad_segs=24)).union(Point(W / 2 - r, 0).buffer(r, quad_segs=24))
    P["top"].append(_slab("top", top, H - top_t, top_t, 0.006))
    for sx in (-1, 1):
        cx = sx * (W / 2 - 0.55)
        prof = [(0, 0), (0.20, 0), (0.205, 0.004), (0.205, 0.02), (0.19, 0.03), (0.10, 0.12), (0.085, H - top_t - 0.05), (0.13, H - top_t - 0.012), (0.13, H - top_t), (0, H - top_t)]
        b = pc.lathe(f"ped{sx}", prof, segs=64, smooth_angle=35)
        b.scale = (1.0, 1.45, 1.0); b.location = (cx, 0, 0); pc.apply_tf(b)
        P["base"].append(b)
    return P


def dining_table_round(Dm=1.20, H=0.75, top_t=0.03):
    """Round dining table: polished marble top on a fluted solid-oak cylinder pedestal with
    a round plinth, 4-5 seats."""
    P = {"top": [], "base": []}
    R = Dm / 2
    P["top"].append(pc.lathe("top", [(0, H - top_t), (R - 0.006, H - top_t), (R, H - top_t + 0.006), (R, H - 0.004), (R - 0.004, H), (0, H)], segs=128, smooth_angle=30))
    # fluted column: star-like outline (24 flutes) extruded
    n = 24; rc = 0.20
    pts = []
    for k in range(n * 8):
        a = 2 * math.pi * k / (n * 8)
        rr = rc - 0.008 * max(0.0, math.sin(math.pi * ((k % 8) / 8.0))) ** 1.2
        pts.append((rr * math.cos(a), rr * math.sin(a)))
    colh = H - top_t - 0.06
    col = pc.extrude("column", Polygon(pts), colh, "XY", 0.04 + colh / 2, bevel=0.0)
    pc.smooth(col, 30); P["base"].append(col)
    P["base"].append(pc.lathe("plinth", [(0, 0), (0.29, 0), (0.30, 0.006), (0.30, 0.034), (0.29, 0.04), (0, 0.04)], segs=96, smooth_angle=30))
    P["base"].append(pc.lathe("cap", [(0, H - top_t - 0.02), (0.25, H - top_t - 0.02), (0.25, H - top_t), (0, H - top_t)], segs=96, smooth_angle=30))
    return P


# ================================================================ DINING SEATING
def dining_chair_upholstered(W=0.48, D=0.56, H=0.86, seat_h=0.47):
    """Upholstered side chair: welted seat cushion and padded back on solid-oak tapered legs
    (rear legs raked back), seat rail hidden under the cushion."""
    P = {"fabric": [], "legs": []}
    sz = seat_h - 0.07
    for sx in (-1, 1):
        P["legs"].append(_sq_leg(f"fl{sx}", sx * (W / 2 - 0.035), -D / 2 + 0.05, sz + 0.01, 0.036, 0.026))
        rl = _sq_leg(f"rl{sx}", 0, 0, sz + 0.01, 0.036, 0.026)
        rl.rotation_euler = (math.radians(-7), 0, 0); rl.location = (sx * (W / 2 - 0.035), D / 2 - 0.07, 0); pc.apply_tf(rl)
        P["legs"].append(rl)
    P["legs"].append(pc.box("rail", (W - 0.07, D - 0.14, 0.05), (0, -0.01, sz - 0.02), 0.002))
    c, ws = pc.soft_box("seat", (W, D - 0.06, 0.09), (0, -0.03, seat_h - 0.045), 0.025, 8, 0.012, 0.005, welts=True, welt_r=0.0035)
    P["fabric"] += [c] + ws
    bh = H - seat_h - 0.02
    b, bw = pc.soft_box("back", (W - 0.01, 0.07, bh), (0, 0, 0), 0.025, 8, 0.01, 0.004, welts=True, welt_r=0.0035)
    for o in [b] + bw:
        o.rotation_euler = (math.radians(-9), 0, 0); o.location = (0, D / 2 - 0.035, seat_h + 0.02 + bh / 2); pc.apply_tf(o)
    P["fabric"] += [b] + bw
    return P


def dining_armchair_tub(W=0.58, D=0.57, H=0.78, seat_h=0.47):
    """Tub dining armchair: one continuous curved upholstered back-and-arms band over a
    welted seat cushion, four turned solid-oak legs."""
    P = {"fabric": [], "legs": []}
    R = W / 2
    cy = -0.02
    for k, a in enumerate((-125, -55, 125, 55)):
        x = (R - 0.06) * math.cos(math.radians(a)); y = cy + (R - 0.06) * math.sin(math.radians(a))
        P["legs"].append(_leg(f"leg{k}", x, y, seat_h - 0.09, 0.019, 0.013))
    front = -D / 2 + 0.02
    base = Point(0, cy).buffer(R - 0.004, quad_segs=24).intersection(sbox(-R, front + 0.035, R, R + cy))
    P["fabric"].append(pc.smooth(_slab("base", base, seat_h - 0.10, 0.05, 0.012), 70))
    arm_h = 0.66
    hf = lambda a: arm_h + (H - arm_h) * max(0.0, math.sin(math.radians(a))) ** 1.5
    shell = _tub_shell("shell", R, 0.065, -20, 200, seat_h - 0.10, hf)
    shell.location = (0, cy, 0); pc.apply_tf(shell)
    P["fabric"].append(shell)
    sw = 2 * (R - 0.07); sd = (R + cy) - (front + 0.005) - 0.03
    c, ws = pc.soft_box("seat", (sw, sd, 0.075), (0, front + 0.005 + sd / 2, seat_h - 0.0375), 0.03, 8, 0.012, 0.006, welts=True, welt_r=0.0035)
    P["fabric"] += [c] + ws
    return P


def dining_chair_wood(W=0.47, D=0.52, H=0.78, seat_h=0.46):
    """Solid-oak dining chair: saddle-shaped solid seat, round tapered legs with stretchers,
    steam-bent curved back rail on two spindles."""
    P = {"wood": []}
    st = 0.035
    seat = _rrect(W, D - 0.02, 0.06, 0, -0.01)
    P["wood"].append(_slab("seat", seat, seat_h - st, st, 0.008))
    lx, fy, by = W / 2 - 0.055, -D / 2 + 0.07, D / 2 - 0.09
    for sx in (-1, 1):
        for y, name in ((fy, "f"), (by, "b")):
            lg = _leg(f"{name}{sx}", 0, 0, seat_h - st, 0.018, 0.013)
            lg.rotation_euler = (math.radians(4 if name == "b" else -3), math.radians(-3 * sx), 0)
            lg.location = (sx * lx, y, 0); pc.apply_tf(lg); P["wood"].append(lg)
        P["wood"].append(pc.tube(f"sst{sx}", [(sx * (lx - 0.008), fy + 0.008, 0.16), (sx * (lx - 0.008), by - 0.011, 0.16)], [0.009, 0.009], 12))
    P["wood"].append(pc.tube("fst", [(-lx + 0.0115, fy + 0.0115, 0.22), (lx - 0.0115, fy + 0.0115, 0.22)], [0.009, 0.009], 12))
    for sx in (-1, 1):
        P["wood"].append(pc.tube(f"sp{sx}", [(sx * 0.16, D / 2 - 0.10, seat_h - 0.01), (sx * 0.165, 0.183, H - 0.06)], [0.012, 0.011], 12))
    rail = _sector_wall("rail", 0.42, 0.024, 62, 118, H - 0.095, 0.075, 32, 0.008)
    rail.location = (0, D / 2 - 0.05 - 0.40, 0); pc.apply_tf(rail)
    P["wood"].append(rail)
    return P


def dining_bench(W=1.60, D=0.38, H=0.45, top_t=0.04):
    """Dining bench: solid-oak top on two slab ends joined by a through stretcher."""
    P = {"wood": []}
    P["wood"].append(pc.box("top", (W, D, top_t), (0, 0, H - top_t / 2), 0.004, 3))
    for sx in (-1, 1):
        P["wood"].append(pc.box(f"end{sx}", (0.04, D - 0.06, H - top_t), (sx * (W / 2 - 0.14), 0, (H - top_t) / 2), 0.003, 2))
    P["wood"].append(pc.box("stretcher", (W - 0.28 + 0.06, 0.035, 0.07), (0, 0, 0.18), 0.003, 2))
    return P


# ================================================================ STORAGE
def sideboard_doors(W=2.00, D=0.45, H=0.78, leg_h=0.16, doors=4):
    """Sideboard: walnut case and flush doors with routed finger-pull top edges and slim
    black steel bar pulls, on a black steel frame base."""
    P = {"body": [], "door": [], "handle": [], "metal": []}
    ch = H - leg_h
    P["body"].append(pc.box("case", (W, D, ch), (0, 0.01, leg_h + ch / 2), 0.003))
    gap = 0.003; dw = (W - 0.04 - gap * (doors - 1)) / doors
    for i in range(doors):
        cx = -W / 2 + 0.02 + dw / 2 + i * (dw + gap)
        P["door"].append(pc.box(f"door{i}", (dw, 0.018, ch - 0.04), (cx, -D / 2 + 0.01 - 0.009, leg_h + ch / 2), 0.0015))
        px = cx + (dw / 2 - 0.05) * (1 if i % 2 == 0 else -1)
        P["handle"].append(pc.box(f"pull{i}", (0.012, 0.022, 0.18), (px, -D / 2 - 0.009, leg_h + ch - 0.14), 0.003))
    fy = D / 2 - 0.04
    for sx in (-1, 1):
        x = sx * (W / 2 - 0.08)
        fr = _rect_tube(f"frame{sx}", [(-fy, 0.0), (-fy, leg_h), (fy, leg_h), (fy, 0.0)], 0.025, 0.025)
        fr.rotation_euler = (0, 0, math.radians(90)); fr.location = (x, 0.01, 0); pc.apply_tf(fr)
        P["metal"].append(fr)
    for sy in (-1, 1):
        P["metal"].append(pc.box(f"long{sy}", (W - 0.16, 0.025, 0.025), (0, 0.01 + sy * fy, leg_h - 0.0125), 0.0015))
    return P


def sideboard_rounded(W=1.80, D=0.46, H=0.80, plinth=0.08):
    """Sideboard with half-round ends: oak case, three vertically fluted doors on the flat
    front, honed travertine top, recessed plinth."""
    P = {"body": [], "door": [], "top": []}
    r = D / 2
    plan = _rrect(W, D, r - 0.001)
    ch = H - plinth - 0.03
    P["body"].append(_slab("case", plan, plinth, ch, 0.003))
    P["body"].append(_slab("plinth", _rrect(W - 0.06, D - 0.06, r - 0.03), 0.0, plinth + 0.002, 0.0))
    P["top"].append(_slab("top", _rrect(W + 0.01, D + 0.01, r), H - 0.03, 0.03, 0.004))
    fw = W - 2 * r; gap = 0.003; dw = (fw - gap * 2) / 3
    for i in range(3):
        cx = -fw / 2 + dw / 2 + i * (dw + gap)
        P["door"].append(_fluted_panel(f"door{i}", dw, ch - 0.03, 0.016, cx, -D / 2 - 0.001, plinth + 0.015, pitch=0.024, depth=0.005))
    return P


def display_cabinet(W=1.00, D=0.42, H=1.90, plinth=0.06):
    """Glass display cabinet: black steel frame (20 mm), glazed sides and two glazed doors,
    four oak shelves, oak base and top."""
    P = {"metal": [], "glass": [], "wood": []}
    f = 0.02
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.box(f"post{sx}{sy}", (f, f, H - plinth), (sx * (W / 2 - f / 2), sy * (D / 2 - f / 2), plinth + (H - plinth) / 2), 0.001))
    for z in (plinth + f / 2, H - f / 2):
        for sy in (-1, 1):
            P["metal"].append(pc.box(f"rx{z:.2f}{sy}", (W - 2 * f, f, f), (0, sy * (D / 2 - f / 2), z), 0.001))
        for sx in (-1, 1):
            P["metal"].append(pc.box(f"ry{z:.2f}{sx}", (f, D - 2 * f, f), (sx * (W / 2 - f / 2), 0, z), 0.001))
    P["metal"].append(pc.box("mull", (0.012, f, H - plinth - 2 * f), (0, -D / 2 + f / 2, plinth + (H - plinth) / 2), 0.001))
    P["wood"].append(pc.box("base", (W - 0.02, D - 0.02, plinth), (0, 0, plinth / 2), 0.002))
    P["wood"].append(pc.box("bottom", (W - 2 * f, D - 2 * f, 0.018), (0, 0, plinth + f + 0.009), 0.0015))
    for k in range(1, 4):
        z = plinth + f + k * (H - plinth - 2 * f) / 4
        P["wood"].append(pc.box(f"shelf{k}", (W - 2 * f - 0.004, D - 2 * f - 0.004, 0.018), (0, 0, z), 0.0015))
    gh = H - plinth - 2 * f
    for sx in (-1, 1):
        P["glass"].append(pc.box(f"side{sx}", (0.005, D - 2 * f, gh), (sx * (W / 2 - f / 2), 0, plinth + f + gh / 2), 0.0))
    P["glass"].append(pc.box("back", (W - 2 * f, 0.005, gh), (0, D / 2 - f / 2, plinth + f + gh / 2), 0.0))
    for sx in (-1, 1):
        P["glass"].append(pc.box(f"door{sx}", ((W - 2 * f) / 2 - 0.008, 0.005, gh), (sx * (W / 4 - f / 2 + 0.002), -D / 2 + f / 2, plinth + f + gh / 2), 0.0))
        P["metal"].append(pc.box(f"pull{sx}", (0.01, 0.02, 0.30), (sx * 0.03, -D / 2 - 0.01, plinth + gh * 0.55), 0.002))
    return P


# ================================================================ OFFICE DESKS
def desk_writing(W=1.40, D=0.70, H=0.75, top_t=0.03):
    """Writing desk: oak top and slim drawer box (one push-open drawer) on black steel
    tapered rectangular legs; cable slot at the back."""
    P = {"top": [], "drawer": [], "metal": []}
    P["top"].append(pc.box("top", (W, D, top_t), (0, 0, H - top_t / 2), 0.003, 3))
    P["top"].append(pc.box("apron", (W - 0.14, D - 0.10, 0.10), (0, 0.02, H - top_t - 0.05), 0.002))
    P["drawer"].append(pc.box("drawer", (0.60, 0.018, 0.085), (0, -D / 2 + 0.05 - 0.009 + 0.02, H - top_t - 0.05), 0.0015))
    for sx in (-1, 1):
        for sy in (-1, 1):
            lg = _sq_leg(f"leg{sx}{sy}", sx * (W / 2 - 0.05), sy * (D / 2 - 0.05), H - top_t, 0.035, 0.022)
            P["metal"].append(lg)
    return P


def desk_executive(W=1.80, D=0.85, H=0.75, top_t=0.04):
    """Executive desk: walnut top, three-drawer pedestal on the right, solid walnut panel
    leg on the left, recessed modesty panel, black steel pulls."""
    P = {"body": [], "drawer": [], "handle": []}
    P["body"].append(pc.box("top", (W, D, top_t), (0, 0, H - top_t / 2), 0.004, 3))
    pw = 0.45
    ph = H - top_t
    P["body"].append(pc.box("ped", (pw, D - 0.05, ph), (W / 2 - pw / 2 - 0.01, 0.025, ph / 2), 0.003))
    P["body"].append(pc.box("panel", (0.04, D - 0.05, ph), (-W / 2 + 0.03, 0.025, ph / 2), 0.003))
    P["body"].append(pc.box("modesty", (W - pw - 0.06, 0.02, 0.40), (-pw / 2 + 0.005, D / 2 - 0.10, ph - 0.20), 0.002))
    gap = 0.003; dh = (ph - 0.04 - 3 * gap) / 3
    for k in range(3):
        cz = 0.04 + gap + dh / 2 + k * (dh + gap)
        P["drawer"].append(pc.box(f"dr{k}", (pw - 0.01, 0.018, dh), (W / 2 - pw / 2 - 0.01, -D / 2 + 0.05 - 0.009 + 0.001, cz), 0.0015))
        P["handle"].append(pc.box(f"pull{k}", (0.20, 0.02, 0.012), (W / 2 - pw / 2 - 0.01, -D / 2 + 0.05 - 0.028, cz + dh / 2 - 0.04), 0.003))
    P["body"].append(pc.box("plinth", (pw - 0.04, D - 0.09, 0.04), (W / 2 - pw / 2 - 0.01, 0.045, 0.02), 0.0))
    return P


def drawer_pedestal(W=0.40, D=0.50, H=0.60):
    """Mobile drawer pedestal: oak case, pencil drawer + two drawers, black finger pulls,
    four hidden castors."""
    P = {"body": [], "drawer": [], "handle": [], "metal": []}
    cz = 0.04
    P["body"].append(pc.box("case", (W, D, H - cz), (0, 0.01, cz + (H - cz) / 2), 0.003))
    hs = [0.10, 0.18, 0.24]; gap = 0.003; z = cz + 0.005
    for k, h in enumerate(reversed(hs)):
        P["drawer"].append(pc.box(f"dr{k}", (W - 0.01, 0.018, h - gap), (0, -D / 2 + 0.01 - 0.009, z + h / 2), 0.0015))
        P["handle"].append(pc.box(f"pull{k}", (0.12, 0.02, 0.01), (0, -D / 2 - 0.012, z + h - 0.025), 0.003))
        z += h
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.cyl(f"cast{sx}{sy}", 0.02, cz, (sx * (W / 2 - 0.05), sy * (D / 2 - 0.06) + 0.01, 0), 20, 0.003))
    return P


def bookcase_open(W=0.90, D=0.35, H=2.00, t=0.025):
    """Open bookcase: solid-oak sides, five fixed shelves, black steel back panel,
    recessed plinth. Freestanding; fix to wall."""
    P = {"wood": [], "metal": []}
    for sx in (-1, 1):
        P["wood"].append(pc.box(f"side{sx}", (t, D, H), (sx * (W / 2 - t / 2), 0, H / 2), 0.002))
    P["wood"].append(pc.box("top", (W - 2 * t, D, t), (0, 0, H - t / 2), 0.002))
    P["wood"].append(pc.box("plinth", (W - 2 * t, 0.02, 0.06), (0, -D / 2 + 0.04, 0.03), 0.0015))
    n = 5
    for k in range(n):
        z = 0.06 + k * (H - 0.06 - t) / n
        P["wood"].append(pc.box(f"sh{k}", (W - 2 * t, D - 0.015, t), (0, -0.0075, z + t / 2), 0.0015))
    P["metal"].append(pc.box("back", (W - 2 * t, 0.006, H - 0.06 - t), (0, D / 2 - 0.006, 0.06 + (H - 0.06 - t) / 2), 0.0))
    return P


def credenza_low(W=1.60, D=0.42, H=0.65, plinth=0.08):
    """Low office credenza: oak case, two sliding doors (one side open shelving behind
    each), black steel plinth."""
    P = {"body": [], "door": [], "metal": []}
    ch = H - plinth
    P["body"].append(pc.box("case", (W, D, ch), (0, 0, plinth + ch / 2), 0.003))
    dw = W / 2 + 0.01
    for i, (cx, yo) in enumerate(((-W / 4 + 0.005, -D / 2 - 0.009), (W / 4 - 0.005, -D / 2 - 0.028))):
        P["door"].append(pc.box(f"door{i}", (dw, 0.018, ch - 0.03), (cx, yo, plinth + ch / 2), 0.0015))
        P["door"].append(pc.box(f"grip{i}", (0.02, 0.008, 0.16), (cx + (dw / 2 - 0.04) * (1 if i == 0 else -1), yo - 0.0095, plinth + ch / 2), 0.002))
    P["metal"].append(pc.box("base", (W - 0.06, D - 0.06, plinth), (0, 0, plinth / 2), 0.002))
    return P


def wall_shelf_bracket(W=1.20, D=0.25, T=0.03, levels=2, gap=0.35):
    """Wall shelving: oak boards on black steel L-brackets (3 per board). Wall at +Y; z = 0
    is the bottom of the lowest bracket."""
    P = {"wood": [], "metal": []}
    for k in range(levels):
        z = k * gap
        P["wood"].append(pc.box(f"board{k}", (W, D, T), (0, 0, z + 0.004 + T / 2), 0.002))
        for sx in (-1, 0, 1):
            x = sx * (W / 2 - 0.15)
            br = _rect_tube(f"br{k}{sx}", [(0.0, -0.12), (0.0, 0.0), (-(D - 0.03), 0.0)], 0.008, 0.025)
            br.rotation_euler = (0, 0, math.radians(90)); br.location = (x, D / 2 - 0.004, z + 0.004); pc.apply_tf(br)
            # mirror so the vertical leg sits against the wall (+Y) and the arm runs to -Y
            P["metal"].append(br)
    return P


# ================================================================ OFFICE SEATING
def task_chair(W=0.66, H=1.00, seat_h=0.48):
    """Ergonomic task chair: five-star polished-black aluminium base with twin-wheel castors,
    gas lift, upholstered seat on a black shell, mesh-free upholstered back on a curved
    spine, loop armrests."""
    P = {"fabric": [], "metal": []}
    R = W / 2 - 0.02
    for k in range(5):
        a = math.radians(90 + k * 72)
        ex, ey = R * math.cos(a), R * math.sin(a)
        P["metal"].append(pc.tube(f"arm{k}", [(0.03 * math.cos(a), 0.03 * math.sin(a), 0.10), (ex * 0.6, ey * 0.6, 0.095), (ex, ey, 0.07)], [0.018, 0.016, 0.013], 12))
        P["metal"] += _caster(f"c{k}", ex * 0.96, ey * 0.96)
    P["metal"].append(pc.cyl("hub", 0.045, 0.06, (0, 0, 0.065), 32, 0.004))
    P["metal"].append(pc.cyl("gas", 0.025, seat_h - 0.20, (0, 0, 0.12), 24, 0.002))
    P["metal"].append(pc.box("mech", (0.24, 0.26, 0.05), (0, 0.0, seat_h - 0.10), 0.01))
    seat = _rrect(0.50, 0.48, 0.08)
    P["metal"].append(_slab("shell", seat.buffer(-0.01), seat_h - 0.08, 0.012, 0.004))
    c, ws = pc.soft_box("seat", (0.50, 0.48, 0.07), (0, -0.01, seat_h - 0.035), 0.03, 8, 0.012, 0.006, welts=False)
    P["fabric"].append(c)
    # back: curved upholstered panel, slight recline
    bh = H - seat_h - 0.08
    back, _ = pc.soft_box("back", (0.48, 0.06, bh), (0, 0.30, bh / 2), 0.025, 10, 0.012, 0.006, welts=False)
    _bend(back, 0.45, 0.30)
    back.rotation_euler = (math.radians(-10), 0, 0); pc.apply_tf(back)       # recline about the bottom edge
    back.location = (0, 0, seat_h + 0.04); pc.apply_tf(back)
    P["fabric"].append(back)
    P["metal"].append(pc.tube("spine", [(0, 0.0, seat_h - 0.08), (0, 0.22, seat_h - 0.075), (0, 0.31, seat_h + 0.0), (0, 0.335, seat_h + 0.20)], [0.016] * 4, 12))
    for sx in (-1, 1):
        x = sx * 0.27
        P["metal"].append(pc.tube(f"armr{sx}", [(x * 0.85, -0.05, seat_h - 0.07), (x, -0.06, seat_h + 0.10), (x, -0.06, seat_h + 0.18)], [0.012] * 3, 12))
        P["fabric"].append(pc.box(f"pad{sx}", (0.07, 0.24, 0.025), (x, -0.04, seat_h + 0.19), 0.01, 3))
    return P


def executive_chair(W=0.68, H=1.18, seat_h=0.49):
    """High-back executive chair: channel-stitched leather seat, back and headrest on a
    polished five-star base with castors; leather-padded arms on steel loops."""
    P = {"leather": [], "metal": []}
    R = W / 2 - 0.02
    for k in range(5):
        a = math.radians(90 + k * 72)
        ex, ey = R * math.cos(a), R * math.sin(a)
        P["metal"].append(pc.tube(f"arm{k}", [(0.03 * math.cos(a), 0.03 * math.sin(a), 0.10), (ex * 0.6, ey * 0.6, 0.095), (ex, ey, 0.07)], [0.019, 0.017, 0.014], 12))
        P["metal"] += _caster(f"c{k}", ex * 0.96, ey * 0.96)
    P["metal"].append(pc.cyl("hub", 0.05, 0.06, (0, 0, 0.065), 32, 0.004))
    P["metal"].append(pc.cyl("gas", 0.026, seat_h - 0.21, (0, 0, 0.12), 24, 0.002))
    P["metal"].append(pc.box("mech", (0.26, 0.28, 0.05), (0, 0.0, seat_h - 0.115), 0.01))
    # seat: three channels
    for i, x in enumerate((-0.17, 0.0, 0.17)):
        c, _ = pc.soft_box(f"seat{i}", (0.172, 0.52, 0.10), (x, -0.01, seat_h - 0.05), 0.035, 8, 0.016, 0.006, welts=False)
        P["leather"].append(c)
    # back: horizontal channels, reclined 12 deg
    bh = H - seat_h - 0.02; n = 5
    for i in range(n):
        h = bh / n
        c, _ = pc.soft_box(f"back{i}", (0.50 - 0.02 * abs(i - 1.5), 0.10, h + 0.004), (0, 0, 0), 0.035, 8, 0.016, 0.006, welts=False)
        c.location = (0, 0, seat_h + 0.03 + h * (i + 0.5)); pc.apply_tf(c)
        P["leather"].append(c)
    for o in P["leather"][3:]:
        o.location = (0, 0, -(seat_h + 0.03)); pc.apply_tf(o)
        o.rotation_euler = (math.radians(-12), 0, 0); o.location = (0, 0.25, seat_h + 0.03); pc.apply_tf(o)
    for sx in (-1, 1):
        x = sx * 0.30
        P["metal"].append(pc.tube(f"armr{sx}", [(x * 0.8, 0.10, seat_h - 0.08), (x, 0.08, seat_h + 0.18), (x, -0.20, seat_h + 0.18), (x * 0.8, -0.18, seat_h - 0.08)], [0.011] * 4, 12))
        c, _ = pc.soft_box(f"pad{sx}", (0.07, 0.30, 0.035), (x, -0.06, seat_h + 0.205), 0.012, 6, 0.006, 0.003, welts=False)
        P["leather"].append(c)
    return P


# ================================================================ LIGHTING
def pendant_linear(L=1.50, drop=1.00, w=0.05, h=0.06):
    """Linear LED pendant over a dining table: black aluminium profile with an opal
    diffuser underneath, two steel suspension cables to round canopies (z = drop + h)."""
    P = {"metal": [], "glass": []}
    P["metal"].append(pc.box("body", (L, w, h - 0.006), (0, 0, 0.006 + (h - 0.006) / 2), 0.003))
    P["glass"].append(pc.box("diffuser", (L - 0.01, w - 0.008, 0.008), (0, 0, 0.005), 0.002))
    top = h + drop
    for sx in (-1, 1):
        x = sx * (L / 2 - 0.15)
        P["metal"].append(_cable(f"cab{sx}", x, 0, h, top - 0.025))
        cn = _canopy(f"can{sx}", top, 0.04, 0.025); cn.location = (x, 0, 0); pc.apply_tf(cn)
        P["metal"].append(cn)
    return P


def pendant_dome(D=0.45, H=0.26, drop=0.80):
    """Dome pendant: spun-steel shade (black outside, inner reflector), aged-brass cap and
    cord grip, opal-diffused bulb; braided cord to a ceiling canopy."""
    P = {"metal": [], "bulb": [], "base": []}
    R = D / 2
    prof = []
    for a in np.linspace(0, math.pi / 2, 24):
        if R * math.cos(a) > 0.046: prof.append((R * math.cos(a), H * 0.85 * math.sin(a)))
    prof = [(R, -0.004)] + prof + [(0.04, H * 0.85), (0.04, H * 0.85 + 0.002)]
    inner = [(r * 0.985, z - 0.003) for r, z in reversed(prof[1:-1])]
    shade = pc.lathe("shade", prof + inner + [(R * 0.985, -0.004), (R, -0.004)], segs=96, smooth_angle=35)
    P["metal"].append(shade)
    P["base"].append(pc.lathe("cap", [(0, H), (0.042, H), (0.045, H * 0.85 - 0.004), (0.03, H * 0.85 - 0.01), (0, H * 0.85 - 0.01)], segs=48))
    P["bulb"].append(pc.sphere("bulb", 0.055, (0, 0, H * 0.85 - 0.08), 32))
    P["metal"].append(_cable("cord", 0, 0, H, H + drop - 0.03, 0.0035))
    P["metal"].append(_canopy("canopy", H + drop, 0.06, 0.03))
    return P


def pendant_cluster(n=5, Dc=0.55, drop=0.90):
    """Cluster pendant: five opal-glass globes (150-220 mm) at staggered drops from one round
    black canopy plate; brass cord sleeves."""
    P = {"metal": [], "glass": [], "base": []}
    rng = np.random.default_rng(4)
    top = drop + 0.25
    P["metal"].append(pc.cyl("plate", Dc / 2, 0.025, (0, 0, top - 0.025), 64, 0.003))
    sizes = [0.22, 0.18, 0.20, 0.15, 0.17]; drops = [0.0, 0.18, 0.08, 0.26, 0.13]
    for k in range(n):
        a = 2 * math.pi * k / n + 0.3
        rr = 0.0 if k == 0 else Dc / 2 - 0.10
        x, y = rr * math.cos(a), rr * math.sin(a)
        R = sizes[k] / 2; zc = drops[k] + R
        P["glass"].append(pc.sphere(f"globe{k}", R, (x, y, zc), 48))
        P["base"].append(pc.cyl(f"sleeve{k}", 0.018, 0.05, (x, y, zc + R * 0.93), 24, 0.002))
        P["metal"].append(_cable(f"cord{k}", x, y, zc + R * 0.93 + 0.05, top - 0.025, 0.0025))
    return P


def ceiling_linear(L=1.20, W=0.30, H=0.05):
    """Surface-mounted linear LED ceiling panel for a home office: slim black aluminium frame,
    opal diffuser (diffuser faces down at z = 0, ceiling at z = H)."""
    P = {"metal": [], "glass": []}
    P["metal"].append(pc.box("frame", (L, W, H - 0.004), (0, 0, 0.004 + (H - 0.004) / 2), 0.004))
    P["glass"].append(pc.box("diffuser", (L - 0.03, W - 0.03, 0.006), (0, 0, 0.003), 0.0015))
    return P


def floor_lamp_arc(H=2.05, reach=1.30, shade_d=0.40):
    """Arc floor lamp: square crema-marble base block, brushed-steel arc, black dome shade
    with opal bulb; the arc reaches forward (-Y) over a desk or dining corner."""
    P = {"base": [], "metal": [], "bulb": []}
    P["base"].append(pc.box("block", (0.30, 0.30, 0.10), (0, 0.0, 0.05), 0.008, 3))
    pts = []
    for t in np.linspace(0, 1, 40):
        a = math.pi * t / 1.1
        pts.append((0, -reach * (1 - math.cos(a)) / (1 - math.cos(math.pi / 1.1)), 0.10 + (H - 0.30) * math.sin(min(a, math.pi / 2)) + (0 if a < math.pi / 2 else -0.25 * (a - math.pi / 2))))
    P["metal"].append(pc.tube("arc", pts, [0.011] * len(pts), 12))
    ex, ey, ez = pts[-1]
    R = shade_d / 2; sh = 0.20
    prof = [(R, 0.0)] + [(R * math.cos(a), sh * math.sin(a)) for a in np.linspace(0.05, math.pi / 2 - 0.15, 16)] + [(0.03, sh), (0.03, sh + 0.004)]
    inner = [(r * 0.98, z - 0.003) for r, z in reversed(prof[1:-1])]
    s = pc.lathe("shade", prof + inner + [(R * 0.98, 0.0), (R, 0.0)], segs=96, smooth_angle=35)
    s.location = (ex, ey, ez - sh - 0.01); pc.apply_tf(s); P["metal"].append(s)
    P["bulb"].append(pc.sphere("bulb", 0.05, (ex, ey, ez - sh + 0.02 - 0.06), 32))
    return P


def desk_lamp_minimal(H=0.45, base_d=0.16, reach=0.20):
    """Minimal desk lamp: weighted round steel base, slim upright, horizontal arm and a flat
    round head with a flush LED disc facing down."""
    P = {"metal": [], "bulb": []}
    P["metal"].append(pc.lathe("base", [(0, 0), (base_d / 2, 0), (base_d / 2, 0.016), (base_d / 2 - 0.004, 0.02), (0, 0.02)], segs=64))
    y0 = 0.04; zt = H - 0.03; b = 0.03
    pts = [(0, y0, 0.018), (0, y0, zt - b)]
    pts += [(0, y0 - b + b * math.cos(a), zt - b + b * math.sin(a)) for a in np.linspace(0, math.pi / 2, 7)[1:]]
    pts.append((0, y0 - reach + 0.04, zt))
    P["metal"].append(pc.tube("arm", pts, [0.006] * len(pts), 16))
    hy = y0 - reach
    P["metal"].append(pc.lathe("head", [(0, zt - 0.012), (0.050, zt - 0.012), (0.052, zt - 0.006), (0.052, zt + 0.012), (0.048, zt + 0.018), (0, zt + 0.018)], segs=64))
    P["metal"][-1].location = (0, hy, 0); pc.apply_tf(P["metal"][-1])
    led = pc.cyl("led", 0.042, 0.002, (0, hy, zt - 0.0135), 48, 0.0)
    P["bulb"].append(led)
    return P


# ================================================================ DECOR / TEXTILES
def wall_clock_minimal(Dm=0.40, depth=0.045):
    """Wall clock: oak rim, matt white dial, black baton hour markers and hands, quartz
    movement. No branding. Wall at +Y; face points -Y."""
    P = {"wood": [], "panel": [], "metal": []}
    R = Dm / 2
    ring = Point(0, R).buffer(R, quad_segs=32).difference(Point(0, R).buffer(R - 0.02, quad_segs=32))
    P["wood"].append(pc.extrude("rim", ring, depth, "XZ", 0.0, bevel=0.003))
    yd = -depth / 2 + 0.010                                   # dial front face, 10 mm behind the rim
    P["panel"].append(pc.extrude("dial", Point(0, R).buffer(R - 0.018, quad_segs=32), 0.006, "XZ", yd + 0.003))
    for k in range(12):
        a = 2 * math.pi * k / 12
        L = 0.035 if k % 3 == 0 else 0.022
        w = 0.008 if k % 3 == 0 else 0.004
        m = pc.box(f"mk{k}", (w, 0.002, L), (0, 0, 0), 0.0)
        m.rotation_euler = (0, a, 0); m.location = ((R - 0.05) * math.sin(a), yd - 0.001, R + (R - 0.05) * math.cos(a)); pc.apply_tf(m)
        P["metal"].append(m)
    for name, L, w, ang, y in (("hour", R * 0.50, 0.010, 300, yd - 0.004), ("min", R * 0.75, 0.007, 60, yd - 0.0065)):
        h = pc.box(name, (w, 0.0015, L + 0.02), (0, 0, L / 2 - 0.01), 0.0)
        h.rotation_euler = (0, math.radians(ang), 0); h.location = (0, y, R); pc.apply_tf(h)
        P["metal"].append(h)
    hub = pc.cyl("hub", 0.008, 0.010, (0, 0, -0.005), 24, 0.0)
    hub.rotation_euler = (math.radians(90), 0, 0); hub.location = (0, yd - 0.006, R); pc.apply_tf(hub)
    P["metal"].append(hub)
    return P


def table_runner(W=0.40, L=1.80, t=0.004):
    """Linen table runner with a 15 mm hem, laid flat (hangs over nothing: 1.8 m runner for a
    2.0 m table). Origin under the centre."""
    P = {"fabric": []}
    P["fabric"].append(pc.box("runner", (L, W, t), (0, 0, t / 2), 0.0015, 2))
    for sy in (-1, 1):
        P["fabric"].append(pc.box(f"hem{sy}", (L, 0.015, t * 0.6), (0, sy * (W / 2 - 0.0075), t + t * 0.3 - 0.0005), 0.0008, 2))
    return P


def fruit_bowl_footed(Dm=0.32, H=0.12):
    """Footed ceramic serving/fruit bowl, wide shallow form, glazed."""
    R = Dm / 2
    prof = [(0, 0), (0.06, 0), (0.062, 0.004), (0.055, 0.03)]
    for a in np.linspace(0, math.pi / 2, 14):
        prof.append((0.055 + (R - 0.055) * math.sin(a), 0.03 + (H - 0.03) * (1 - math.cos(a))))
    prof += [(R - 0.002, H + 0.002), (R - 0.008, H)]
    for a in np.linspace(math.pi / 2, 0, 14)[1:]:
        prof.append((0.055 + (R - 0.065) * math.sin(a), 0.04 + (H - 0.042) * (1 - math.cos(a))))
    prof.append((0, 0.04))
    return {"body": [pc.lathe("bowl", prof, segs=96, smooth_angle=40)]}


def hurricane_candle(Dm=0.16, H=0.32):
    """Glass hurricane on a turned oak base with a pillar candle (dining centrepiece)."""
    P = {"glass": [], "wood": [], "bulb": []}
    R = Dm / 2
    P["wood"].append(pc.lathe("base", [(0, 0), (R + 0.01, 0), (R + 0.012, 0.004), (R + 0.012, 0.022), (R + 0.006, 0.03), (0, 0.03)], segs=64))
    prof = [(R, 0.03), (R + 0.004, 0.10), (R + 0.008, H * 0.6), (R - 0.002, H)]
    inner = [(r - 0.003, z) for r, z in reversed(prof)]
    P["glass"].append(pc.lathe("glass", prof + [(R - 0.002 - 0.003, H)] + inner[1:] + [(R, 0.03)], segs=64, smooth_angle=50))
    P["bulb"].append(pc.cyl("candle", 0.035, 0.15, (0, 0, 0.03), 48, 0.003))
    return P


def pinboard_felt(W=0.90, H=0.60, t=0.02):
    """Wall pinboard: wool-felt panel on an oak frame. Wall at +Y."""
    P = {"fabric": [], "wood": []}
    outer = sbox(-W / 2, 0, W / 2, H)
    inner = sbox(-W / 2 + 0.02, 0.02, W / 2 - 0.02, H - 0.02)
    P["wood"].append(pc.extrude("frame", outer.difference(inner), t + 0.006, "XZ", 0.0, bevel=0.002))
    P["fabric"].append(pc.extrude("felt", inner.buffer(0.002), t, "XZ", 0.003))
    return P


def serving_trolley(W=0.72, D=0.42, H=0.80):
    """Tea / serving trolley (majlis and dining): two oak trays with raised rims on a slim
    aged-brass tube frame with a push handle and four soft castors."""
    P = {"top": [], "metal": []}
    r = 0.009; lx, ly = W / 2 - 0.03, D / 2 - 0.03; cz = 0.05
    for z in (0.17, H - 0.10):
        P["top"].append(pc.box(f"tray{z:.2f}", (W - 0.04, D - 0.04, 0.018), (0, 0, z), 0.002))
        ring = _rrect(W - 0.04, D - 0.04, 0.012).difference(_rrect(W - 0.064, D - 0.064, 0.004))
        P["top"].append(_slab(f"rim{z:.2f}", ring, z + 0.009, 0.035, 0.002))
    for sx in (-1, 1):
        for sy in (-1, 1):
            top_z = H - 0.02 if sx == 1 else H - 0.10 + 0.045          # handle end posts run up to the handle
            P["metal"].append(pc.cyl(f"post{sx}{sy}", r, top_z - cz, (sx * lx, sy * ly, cz), 20, 0.0))
            P["metal"].append(pc.cyl(f"cast{sx}{sy}", 0.022, cz, (sx * lx, sy * ly, 0), 24, 0.004))
    hx = W / 2 + 0.06
    b = 0.04; zt = H - 0.02
    pts = [(lx, -ly, zt)]
    pts += [(hx - b + b * math.sin(a), -ly + b - b * math.cos(a), zt) for a in np.linspace(0, math.pi / 2, 7)]
    pts += [(hx - b + b * math.cos(a), ly - b + b * math.sin(a), zt) for a in np.linspace(0, math.pi / 2, 7)]
    pts.append((lx, ly, zt))
    P["metal"].append(pc.tube("handle", pts, [r] * len(pts), 16))
    return P
