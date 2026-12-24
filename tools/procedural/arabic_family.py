"""Procedural Arabic-family pieces (batch 21): Saudi heritage (Asiri, Hijazi, AlUla, Bedouin, Najdi),
Gulf (Omani, Emirati, Gulf modern), Islamic (Moroccan, Andalusian, Cairene, Islamic modern) and
Levant / Persian / Ottoman (Damascene, Ottoman, Persian). Every function returns {slot: [objects]}
in metres, Z up, front -Y (seating: sitter faces -Y, back at +Y; wall pieces: wall at +Y; ceiling
pieces: ceiling at the top). build_item.py assigns materials and normalises.

Designs are original to this library and follow generic regional types (mandoos chest, kursi table,
sedari banquette, divan, rawashin screen, barjeel tower, arish palm panel, horseshoe arch, ablaq
courses, aineh-kari mirror mosaic). Patterns (Al-Qatt, zellige, Iznik-style tile, inlay, carpet) are
original compositions drawn in tools/make_owned_textures.py."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, box as sbox, MultiPolygon
from shapely.ops import unary_union
from shapely import affinity
import proc_common as pc


# ================================================================ helpers
def _b(name, sx, sy, sz, x=0.0, y=0.0, z0=0.0, bev=0.002, segs=2):
    """Box by size with its BOTTOM at z0."""
    return pc.box(name, (sx, sy, sz), (x, y, z0 + sz / 2), bev, segs)


def _rot_z(o, deg, about=(0, 0, 0)):
    o.rotation_euler = (0, 0, math.radians(deg)); pc.apply_tf(o); return o


def _pointed(x0, x1, ys, k=0.75):
    """Pointed (two-centred) arch opening from y=0 up: rectangle to ys, then two arcs of radius k*span."""
    s = x1 - x0; r = k * s
    c1, c2 = Point(x1 - r, ys).buffer(r, quad_segs=24), Point(x0 + r, ys).buffer(r, quad_segs=24)
    top = c1.intersection(c2).intersection(sbox(x0, ys, x1, ys + 2 * r))
    return sbox(x0, -1e-4, x1, ys).union(top)


def _horseshoe(a, ys, bulge=1.14):
    """Horseshoe arch opening, half-width a: rectangle to the springing ys, then a circle wider than
    the jambs (radius a * bulge) whose centre sits above ys so the arc returns inward at the springing."""
    R = a * bulge; cz = ys + math.sqrt(max(R * R - a * a, 0))
    circ = Point(0, cz).buffer(R, quad_segs=48)
    return sbox(-a, -1e-4, a, cz).union(circ.difference(sbox(-R - 1, -1, R + 1, ys)))


def _ring2d(shape, w):
    return shape.difference(shape.buffer(-w))


def _frame_door(name, w, h, rail, t, x, y, z0):
    """Door frame (stiles and rails) as one extruded piece, face at y (front -Y)."""
    g = sbox(-w / 2, 0, w / 2, h).difference(sbox(-w / 2 + rail, rail, w / 2 - rail, h - rail))
    o = pc.extrude(name, g, t, "XZ", 0.0, bevel=0.002)
    o.location = (x, y, z0); pc.apply_tf(o); return o


def _slats_v(name, x0, x1, z0, z1, y, pitch, w=0.010, t=0.012):
    out = []; n = max(1, int((x1 - x0) / pitch))
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        out.append(_b(f"{name}{i}", w, t, z1 - z0, x, y, z0, 0.001))
    return out


def _slats_h(name, x0, x1, z0, z1, y, pitch, w=0.010, t=0.012):
    out = []; n = max(1, int((z1 - z0) / pitch))
    for i in range(n + 1):
        z = z0 + (z1 - z0) * i / n
        out.append(_b(f"{name}{i}", x1 - x0, t, w, (x0 + x1) / 2, y, z - w / 2, 0.001))
    return out


def _merlons(name, W, h, n, depth, y, z0, kind="tri"):
    """Row of crenellations along x: triangular (Najdi / Asiri) or stepped (AlUla) merlons."""
    p = W / n; shapes = []
    for i in range(n):
        x0 = -W / 2 + i * p; xc = x0 + p / 2
        if kind == "tri":
            shapes.append(Polygon([(x0 + p * 0.08, 0), (x0 + p * 0.92, 0), (xc, h)]))
        else:
            q = p * 0.84 / 2
            shapes.append(Polygon([(xc - q, 0), (xc + q, 0), (xc + q, h / 3), (xc + q * 0.66, h / 3), (xc + q * 0.66, 2 * h / 3),
                                   (xc + q * 0.33, 2 * h / 3), (xc + q * 0.33, h), (xc - q * 0.33, h), (xc - q * 0.33, 2 * h / 3),
                                   (xc - q * 0.66, 2 * h / 3), (xc - q * 0.66, h / 3), (xc - q, h / 3)]))
    o = pc.extrude(name, unary_union(shapes), depth, "XZ", 0.0, bevel=0.001)
    o.location = (0, y, z0); pc.apply_tf(o); return o


def _ring_pull(name, x, y, z, R=0.020, r=0.003):
    ros = pc.cyl(f"{name}_r", 0.010, 0.006, (0, 0, 0), 20, 0.001)
    ros.rotation_euler = (math.radians(90), 0, 0); ros.location = (x, y, z); pc.apply_tf(ros)
    pts = [(x + R * math.sin(a), y - 0.007, z - R + R * math.cos(a) - 0.004) for a in np.linspace(0, 2 * math.pi, 33)]
    ring = pc.tube(f"{name}_ring", pts, [r] * len(pts), 10, cap=False)
    return [ros, ring]


def _knob(name, x, y, z, r=0.014):
    k = pc.sphere(name, r, (x, y - r * 0.6, z), 16, (1, 0.7, 1)); return k


def _scroll(name, x, y, z, R, turns=1.25, r=0.006, plane_rot=0.0, up=True):
    """Flat spiral scroll (wrought iron) in a vertical plane rotated plane_rot about Z."""
    pts = []
    for t in np.linspace(0, turns * 2 * math.pi, 40):
        rr = R * (1 - t / (turns * 2 * math.pi) * 0.8)
        u, v = rr * math.cos(t), rr * math.sin(t) * (1 if up else -1)
        pts.append((x + u * math.cos(plane_rot), y + u * math.sin(plane_rot), z + v))
    return pc.tube(name, pts, [r] * len(pts), 10)


# ================================================================ SAUDI HERITAGE
def cabinet_qatt(W=1.00, D=0.45, H=1.20):
    """Asiri two-door cabinet: lime-washed carcass on a recessed plinth, framed doors whose sunk
    panels carry hand-painted Al-Qatt bands, black iron ring pulls."""
    P = {"body": [], "panel": [], "metal": []}
    pl = 0.08; top_t = 0.03; hc = H - pl - top_t
    P["body"].append(_b("plinth", W - 0.05, D - 0.05, pl, 0, 0.01, 0))
    P["body"].append(_b("carcass", W, D, hc, 0, 0, pl, 0.003))
    P["body"].append(_b("top", W + 0.024, D + 0.02, top_t, 0, 0.005, pl + hc, 0.006, 3))
    dw = (W - 0.03) / 2; dh = hc - 0.03; yf = -D / 2 - 0.010
    for s in (-1, 1):
        x = s * (dw / 2 + 0.004)
        P["body"].append(_frame_door(f"door{s}", dw, dh, 0.07, 0.020, x, yf, pl + 0.015))
        P["panel"].append(_b(f"pan{s}", dw - 0.14 + 0.004, 0.010, dh - 0.14 + 0.004, x, yf + 0.006, pl + 0.015 + 0.068, 0.0015))
        P["metal"] += _ring_pull(f"pull{s}", s * 0.05, yf - 0.010, pl + 0.015 + dh * 0.55)
    return P


def panel_qatt(W=1.20, H=0.95, T=0.035):
    """Asiri wall panel: framed field of hand-painted Al-Qatt bands under a lime-plaster cornice with
    triangular merlons (wall at +Y)."""
    P = {"frame": [], "panel": [], "plaster": []}
    f = 0.06; hb = H - 0.14
    g = sbox(-W / 2, 0, W / 2, hb).difference(sbox(-W / 2 + f, f, W / 2 - f, hb - f))
    o = pc.extrude("frame", g, T, "XZ", 0.0, bevel=0.004); o.location = (0, -T / 2, 0); pc.apply_tf(o); P["frame"].append(o)
    P["panel"].append(_b("field", W - 2 * f + 0.004, 0.012, hb - 2 * f + 0.004, 0, -0.006, f - 0.002, 0.0005))
    P["plaster"].append(_b("cornice", W + 0.03, T + 0.012, 0.04, 0, -T / 2 - 0.006 + 0.0, hb, 0.004))
    P["plaster"].append(_merlons("merlons", W, 0.10, 10, 0.03, -T / 2, hb + 0.04))
    return P


def rawashin_panel(W=1.20, H=1.80, D=0.14):
    """Hijazi rawashin wall screen: painted timber posts, panelled apron on a sill, a tall lattice of
    fine vertical slats and rails, a band of angled louvres and a stepped cornice with merlons."""
    P = {"wood": [], "lattice": []}
    yb = D / 2 - 0.01
    P["wood"].append(_b("back", W - 0.12, 0.02, H - 0.24, 0, yb, 0.06, 0.001))
    for s in (-1, 1):
        P["wood"].append(_b(f"post{s}", 0.06, D, H - 0.12, s * (W / 2 - 0.03), 0, 0, 0.004))
    P["wood"].append(_b("apron", W - 0.12, 0.03, 0.30, 0, -D / 2 + 0.03, 0.0, 0.002))
    for k, x in enumerate((-W / 4 + 0.015, W / 4 - 0.015)):
        P["wood"].append(_b(f"apan{k}", W / 2 - 0.16, 0.012, 0.20, x, -D / 2 + 0.010, 0.05, 0.004, 3))
    P["wood"].append(_b("sill", W + 0.02, D + 0.03, 0.05, 0, -0.015, 0.30, 0.004))
    zl0, zl1 = 0.35, 1.42; xi = W / 2 - 0.06; yl = -D / 2 + 0.035
    P["lattice"] += _slats_v("sv", -xi + 0.015, xi - 0.015, zl0, zl1, yl, 0.032, 0.010, 0.014)
    P["lattice"] += _slats_h("sh", -xi, xi, zl0 + 0.01, zl1 - 0.01, yl - 0.012, 0.135, 0.016, 0.010)
    P["wood"].append(_b("mid_rail", W - 0.12, D - 0.02, 0.04, 0, 0, zl1, 0.003))
    for k, z in enumerate(np.linspace(zl1 + 0.06, 1.58, 5)):
        o = _b(f"louvre{k}", W - 0.12, 0.05, 0.008, 0, 0, 0, 0.001)
        o.rotation_euler = (math.radians(-35), 0, 0); o.location = (0, -D / 2 + 0.05, z); pc.apply_tf(o); P["lattice"].append(o)
    P["wood"].append(_b("top_rail", W - 0.12, D - 0.02, 0.04, 0, 0, 1.60, 0.003))
    P["wood"].append(_b("cornice1", W + 0.04, D + 0.04, 0.04, 0, -0.02, 1.64, 0.004))
    P["wood"].append(_b("cornice2", W + 0.08, D + 0.07, 0.03, 0, -0.035, 1.68, 0.004))
    P["wood"].append(_merlons("merlons", W, 0.09, 8, 0.025, -D / 2 - 0.03, 1.71))
    return P


def cabinet_rawashin(W=0.90, D=0.42, H=1.95):
    """Hijazi display cabinet: painted carcass, panelled lower doors, upper doors filled with
    rawashin lattice (fine slats and rails) in natural timber, stepped cornice with merlons."""
    P = {"body": [], "lattice": [], "metal": []}
    t = 0.022; pl = 0.09; z1 = H - 0.17
    P["body"].append(_b("plinth", W - 0.04, D - 0.04, pl, 0, 0.01, 0, 0.003))
    for s in (-1, 1): P["body"].append(_b(f"side{s}", t, D, z1 - pl, s * (W / 2 - t / 2), 0, pl, 0.002))
    P["body"].append(_b("back", W - 2 * t, 0.012, z1 - pl, 0, D / 2 - 0.006, pl, 0.001))
    for k, z in enumerate((pl, 0.84, 1.22, z1 - t)):
        P["body"].append(_b(f"shelf{k}", W - 2 * t, D - 0.03, t, 0, 0.0, z, 0.001))
    dw = (W - 2 * t) / 2 - 0.004; yf = -D / 2 - 0.010
    for s in (-1, 1):
        x = s * (dw / 2 + 0.002)
        P["body"].append(_frame_door(f"ld{s}", dw, 0.84 - pl - 0.01, 0.06, 0.02, x, yf, pl + 0.005))
        P["body"].append(_b(f"lp{s}", dw - 0.12, 0.010, 0.84 - pl - 0.13, x, yf + 0.005, pl + 0.065, 0.004, 3))
        zu0, zu1 = 0.85, z1 - 0.01
        P["body"].append(_frame_door(f"ud{s}", dw, zu1 - zu0, 0.05, 0.02, x, yf, zu0))
        P["lattice"] += _slats_v(f"uv{s}_", x - dw / 2 + 0.06, x + dw / 2 - 0.06, zu0 + 0.05, zu1 - 0.05, yf + 0.004, 0.026, 0.008, 0.010)
        P["lattice"] += _slats_h(f"uh{s}_", x - dw / 2 + 0.05, x + dw / 2 - 0.05, zu0 + 0.06, zu1 - 0.06, yf - 0.004, 0.12, 0.012, 0.008)
        P["metal"].append(_knob(f"k{s}a", s * 0.03, yf - 0.012, 0.72, 0.011))
        P["metal"].append(_knob(f"k{s}b", s * 0.03, yf - 0.012, 0.95, 0.011))
    P["body"].append(_b("cornice1", W + 0.03, D + 0.03, 0.04, 0, -0.015, z1, 0.004))
    P["body"].append(_b("cornice2", W + 0.06, D + 0.05, 0.03, 0, -0.025, z1 + 0.04, 0.004))
    P["body"].append(_merlons("merlons", W, 0.10, 6, 0.022, -D / 2 - 0.02, z1 + 0.07))
    return P


def bench_rawashin(W=1.60, D=0.52, H=0.94):
    """Hijazi window bench: painted panelled base, loose seat cushion, back of rawashin lattice
    between posts, two leaning back cushions, cornice rail with merlons (back at +Y)."""
    P = {"wood": [], "lattice": [], "fabric": [], "cushion": []}
    bh = 0.34
    P["wood"].append(_b("base", W, D, bh, 0, 0, 0, 0.003))
    for k, x in enumerate(np.linspace(-W / 2 + W / 6, W / 2 - W / 6, 3)):
        P["wood"].append(_b(f"bp{k}", W / 3 - 0.08, 0.012, bh - 0.12, x, -D / 2 - 0.004, 0.06, 0.004, 3))
    c, ws = pc.soft_box("seat", (W - 0.03, D - 0.10, 0.09), (0, -0.04, bh + 0.045), 0.02, 7, 0.010, 0.005)
    P["fabric"] += [c] + ws
    yb = D / 2 - 0.03
    for s in (-1, 1): P["wood"].append(_b(f"post{s}", 0.05, 0.06, H - bh, s * (W / 2 - 0.025), yb, bh, 0.003))
    P["lattice"] += _slats_v("lv", -W / 2 + 0.07, W / 2 - 0.07, bh + 0.03, H - 0.10, yb, 0.034, 0.010, 0.014)
    P["lattice"] += _slats_h("lh", -W / 2 + 0.05, W / 2 - 0.05, bh + 0.05, H - 0.12, yb - 0.012, 0.13, 0.014, 0.010)
    P["wood"].append(_b("toprail", W, 0.08, 0.05, 0, yb, H - 0.10, 0.004))
    P["wood"].append(_merlons("merlons", W - 0.04, 0.05, 10, 0.02, yb, H - 0.05))
    for k, x in enumerate((-W / 4, W / 4)):
        c, ws = pc.soft_box(f"bk{k}", (W / 2 - 0.08, 0.14, 0.38), (0, 0, 0.19), 0.03, 7, 0.022, 0.006)
        for o in [c] + ws:
            o.rotation_euler = (math.radians(-10), 0, 0); o.location = (x, yb - 0.10, bh + 0.08); pc.apply_tf(o)
        P["cushion"] += [c] + ws
    return P


def coffee_sandstone(W=1.20, D=0.70, H=0.38):
    """AlUla coffee table: honed sandstone slab on a solid base whose ends step outward in the
    crow-step profile of the region's rock-cut facades."""
    P = {"stone": []}
    tt = 0.07; hb = H - tt
    P["stone"].append(_b("top", W, D, tt, 0, 0, hb, 0.008, 3))
    wb = W * 0.62; st = 4
    pts = [(-wb / 2, 0)]
    for k in range(st):                                                        # steps narrowing upward
        x = -wb / 2 + k * 0.045; z = hb * (k + 1) / (st + 1)
        pts += [(x, z), (x + 0.045, z)]
    xr = [(-p[0], p[1]) for p in pts[::-1]]
    pts = pts + [(pts[-1][0], hb), (-pts[-1][0], hb)] + xr
    o = pc.extrude("base", Polygon(pts).buffer(0), D * 0.58, "XZ", 0.0, bevel=0.004)
    P["stone"].append(o)
    return P


def side_sandstone(S=0.40, H=0.52):
    """AlUla side block: sandstone pillar with a stepped (crow-step) cap and plinth and a band of
    incised grooves."""
    P = {"stone": []}
    P["stone"].append(_b("plinth", S + 0.04, S + 0.04, 0.03, 0, 0, 0, 0.003))
    P["stone"].append(_b("plinth2", S + 0.02, S + 0.02, 0.02, 0, 0, 0.03, 0.003))
    P["stone"].append(_b("shaft", S - 0.04, S - 0.04, H - 0.05 - 0.09, 0, 0, 0.05, 0.004))
    z = H - 0.09
    for k, d in enumerate((0.0, 0.03, 0.06)):
        P["stone"].append(_b(f"cap{k}", S - 0.04 + d + 0.02, S - 0.04 + d + 0.02, 0.03, 0, 0, z + 0.03 * k, 0.003))
    for k, zz in enumerate((0.16, 0.19, 0.22)):
        P["stone"].append(_b(f"groove{k}", S - 0.036, S - 0.036, 0.008, 0, 0, zz, 0.001))
    return P


def baskets_khoos():
    """Three lidded palm-leaf (khoos) baskets of different heights with conical lids, knobs and a
    leather binding on the rims; placed as a group."""
    P = {"basket": [], "leather": []}
    for k, (R, h, x, y) in enumerate(((0.14, 0.34, -0.13, 0.0), (0.11, 0.26, 0.11, -0.05), (0.08, 0.18, 0.25, 0.09))):
        prof = [(0, 0), (R * 0.82, 0), (R * 0.97, h * 0.15), (R, h * 0.55), (R * 0.93, h * 0.92), (R * 0.90, h),
                (R * 0.90 - 0.006, h), (R * 0.93 - 0.006, h * 0.92), (R - 0.006, h * 0.55), (R * 0.97 - 0.006, h * 0.15), (R * 0.82 - 0.006, 0.006), (0, 0.006)]
        b = pc.lathe(f"b{k}", prof, 48); b.location = (x, y, 0); pc.apply_tf(b); P["basket"].append(b)
        lid = [(0, h + R * 0.55), (R * 0.20, h + R * 0.48), (R * 0.96, h + 0.012), (R * 0.96, h), (0, h)]
        l = pc.lathe(f"lid{k}", lid, 48); l.location = (x, y, 0.001); pc.apply_tf(l); P["basket"].append(l)
        kb = pc.sphere(f"knob{k}", 0.018, (x, y, h + R * 0.55 + 0.012), 16, (1, 1, 0.8)); P["leather"].append(kb)
        rim = [(x + (R * 0.90 + 0.002) * math.cos(a), y + (R * 0.90 + 0.002) * math.sin(a), h - 0.008) for a in np.linspace(0, 2 * math.pi, 49)]
        P["leather"].append(pc.tube(f"rim{k}", rim, [0.006] * len(rim), 10, cap=False))
    return P


def masnad():
    """Pair of Bedouin masnad armrests: firm triangular wedges in Sadu weave, rounded edges, placed
    side by side as a pair."""
    P = {"fabric": []}
    tri = Polygon([(-0.27, 0), (0.27, 0), (0.15, 0.30), (-0.15, 0.30)]).buffer(-0.04, quad_segs=8).buffer(0.04, quad_segs=8)
    for k, x in enumerate((-0.16, 0.16)):
        o = pc.extrude(f"w{k}", tri, 0.20, "YZ", 0.0, bevel=0.018)
        mn = min(v.co.z for v in o.data.vertices)
        o.location = (x, 0, -mn); pc.apply_tf(o); P["fabric"].append(o)
    return P


def console_najdi(W=1.40, D=0.38, H=0.80):
    """Najdi console: thick lime-plaster ends pierced with stacked triangles, plaster shelf and back
    upstand crowned with triangular merlons, walnut top."""
    P = {"body": [], "top": []}
    te = 0.08; tt = 0.04; zt = H - tt
    tris = unary_union([Polygon([(-0.05, z), (0.05, z), (0, z + 0.08)]) for z in (0.16, 0.30, 0.44)])
    side = sbox(-D / 2, 0, D / 2, zt).difference(affinity.translate(tris, 0, 0))
    for s in (-1, 1):
        o = pc.extrude(f"end{s}", side, te, "YZ", s * (W / 2 - te / 2), bevel=0.006); P["body"].append(o)
    P["body"].append(_b("shelf", W - 2 * te, D - 0.04, 0.04, 0, 0.0, 0.12, 0.004))
    P["top"].append(_b("top", W, D, tt, 0, 0, zt, 0.004))
    P["body"].append(_b("upstand", W, 0.04, 0.06, 0, D / 2 - 0.02, H, 0.004))
    P["body"].append(_merlons("merlons", W, 0.07, 9, 0.04, D / 2 - 0.02, H + 0.06))
    return P


# ================================================================ GULF
def mandoos(W=0.92, D=0.50, H=0.64):
    """Gulf mandoos chest: teak body on bracket feet, lid with moulded edge, three carved front
    panels outlined in rows of brass studs, brass corner plates, lock plate and side handles."""
    P = {"wood": [], "metal": []}
    fh = 0.07; zl = H - 0.08
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(_b(f"foot{sx}{sy}", 0.08, 0.08, fh, sx * (W / 2 - 0.05), sy * (D / 2 - 0.05), 0, 0.006, 3))
    P["wood"].append(_b("body", W, D, zl - fh, 0, 0, fh, 0.004))
    P["wood"].append(_b("lid", W + 0.03, D + 0.03, 0.05, 0, 0, zl + 0.004, 0.008, 3))
    P["wood"].append(_b("lidtop", W - 0.02, D - 0.02, 0.026, 0, 0, zl + 0.054, 0.006, 3))
    yf = -D / 2; pw = (W - 0.10) / 3; ph = zl - fh - 0.10
    for i in range(3):
        x = -W / 2 + 0.05 + pw * (i + 0.5)
        P["wood"].append(_b(f"pan{i}", pw - 0.04, 0.012, ph, x, yf - 0.005, fh + 0.05, 0.006, 3))
        xs = np.linspace(x - pw / 2 + 0.03, x + pw / 2 - 0.03, 8); zs = np.linspace(fh + 0.07, fh + 0.03 + ph, 9)
        for j, xx in enumerate(xs):
            for zz in (zs[0] - 0.035, zs[-1] + 0.035):
                P["metal"].append(pc.sphere(f"s{i}_{j}_{zz:.3f}", 0.0055, (xx, yf - 0.002, zz), 10, (1, 0.6, 1)))
        for zz in zs[::2]:
            for xx in (x - pw / 2 + 0.008, x + pw / 2 - 0.008):
                P["metal"].append(pc.sphere(f"v{i}_{xx:.3f}_{zz:.3f}", 0.0055, (xx, yf - 0.002, zz), 10, (1, 0.6, 1)))
    for sx in (-1, 1):
        for zz in (fh + 0.005, zl - 0.065):
            P["metal"].append(_b(f"cp{sx}{zz:.2f}", 0.06, 0.004, 0.06, sx * (W / 2 - 0.03), yf - 0.002, zz, 0.001))
        h = [(sx * (W / 2 + 0.002), -0.06, zl - 0.12), (sx * (W / 2 + 0.035), -0.05, zl - 0.14), (sx * (W / 2 + 0.035), 0.05, zl - 0.14), (sx * (W / 2 + 0.002), 0.06, zl - 0.12)]
        P["metal"].append(pc.tube(f"handle{sx}", h, [0.006] * 4, 12))
    P["metal"].append(_b("lock", 0.07, 0.004, 0.09, 0, yf - 0.017, zl - 0.04, 0.001))
    P["metal"].append(_b("hasp", 0.03, 0.006, 0.08, 0, yf - 0.018, zl + 0.01, 0.001))
    return P


def mabkhara_omani(S=0.16, H=0.26):
    """Omani incense burner: square teak body tapering to a stepped waist on four block feet,
    silver-clad round bowl, silver corner studs and band."""
    P = {"wood": [], "metal": []}
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(_b(f"f{sx}{sy}", 0.03, 0.03, 0.03, sx * (S / 2 - 0.015), sy * (S / 2 - 0.015), 0, 0.002))
    body = [(0, 0.03), (S * 0.71, 0.03), (S * 0.71, 0.07), (S * 0.45, 0.13), (S * 0.40, 0.15), (S * 0.62, 0.20), (S * 0.62, H - 0.04), (0, H - 0.04)]
    P["wood"].append(pc.lathe("body", body, segs=4, rot_deg=45, smooth_angle=15))
    P["metal"].append(pc.lathe("band", [(0, 0.15), (S * 0.43, 0.15), (S * 0.43, 0.16), (0, 0.16)], segs=4, rot_deg=45, smooth_angle=15))
    bowl = [(0, H - 0.045), (S * 0.20, H - 0.045), (S * 0.26, H - 0.02), (S * 0.27, H - 0.008), (S * 0.25, H - 0.008), (S * 0.23, H - 0.02), (S * 0.17, H - 0.032), (0, H - 0.032)]
    P["metal"].append(pc.lathe("bowl", bowl, 48))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.sphere(f"st{sx}{sy}", 0.007, (sx * S * 0.43, sy * S * 0.43, H - 0.06), 12))
    return P


def floor_lamp_barjeel(S=0.30, H=1.55):
    """Emirati barjeel (wind-tower) floor lamp: plaster shaft on a timber base, head with louvred
    openings on all four faces lit from an opal glass core, cap and stepped parapet."""
    P = {"body": [], "wood": [], "glass": [], "bulb": []}
    P["wood"].append(_b("base", S + 0.04, S + 0.04, 0.05, 0, 0, 0, 0.004))
    P["body"].append(_b("shaft", S - 0.08, S - 0.08, 1.10, 0, 0, 0.05, 0.004))
    zh0, zh1 = 1.15, 1.45
    P["body"].append(_b("collar", S, S, 0.03, 0, 0, zh0, 0.003))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["body"].append(_b(f"post{sx}{sy}", 0.04, 0.04, zh1 - zh0 - 0.03, sx * (S / 2 - 0.02), sy * (S / 2 - 0.02), zh0 + 0.03, 0.002))
    for k in range(4):
        for i, u in enumerate(np.linspace(-S / 2 + 0.05, S / 2 - 0.05, 6)):
            o = _b(f"slat{k}_{i}", 0.008, 0.03, zh1 - zh0 - 0.03, u, -S / 2 + 0.02, zh0 + 0.03, 0.001)
            o.rotation_euler = (0, 0, math.radians(90 * k)); pc.apply_tf(o); P["wood"].append(o)
    P["glass"].append(_b("core", S - 0.11, S - 0.11, zh1 - zh0 - 0.03, 0, 0, zh0 + 0.03, 0.004))
    P["bulb"].append(pc.sphere("bulb", 0.03, (0, 0, (zh0 + zh1) / 2), 16))
    P["body"].append(_b("cap", S + 0.03, S + 0.03, 0.03, 0, 0, zh1, 0.003))
    for k in range(4):
        m = _merlons(f"par{k}", S + 0.02, 0.07, 4, 0.02, -(S + 0.03) / 2 + 0.01, zh1 + 0.03, kind="step")
        m.rotation_euler = (0, 0, math.radians(90 * k)); pc.apply_tf(m); P["body"].append(m)
    return P


def arish_panel(W=0.90, H=1.20):
    """Emirati arish panel: teak frame filled with close-set palm ribs bound by three woven
    palm-leaf bands, front and back (wall at +Y)."""
    P = {"frame": [], "fibre": []}
    f = 0.05; T = 0.04
    g = sbox(-W / 2, 0, W / 2, H).difference(sbox(-W / 2 + f, f, W / 2 - f, H - f))
    o = pc.extrude("frame", g, T, "XZ", 0.0, bevel=0.004); P["frame"].append(o)
    n = int((W - 2 * f) / 0.021)
    for i in range(n):
        x = -W / 2 + f + 0.0105 + i * 0.021
        P["fibre"].append(pc.cyl(f"rib{i}", 0.0095, H - 2 * f, (x, 0, f), 10, 0.0))
    for k, z in enumerate(np.linspace(f + 0.15, H - f - 0.15, 3)):
        for y in (-0.012, 0.012):
            P["fibre"].append(_b(f"band{k}{y}", W - 2 * f, 0.004, 0.045, 0, y, z - 0.0225, 0.001))
    return P


def coffee_gulf(W=1.40, D=0.80, H=0.38):
    """Gulf coffee table: cream marble slab edged in brass on a recessed walnut plinth with a brass
    inlay band."""
    P = {"top": [], "metal": [], "base": []}
    tt = 0.045; zt = H - tt
    P["top"].append(_b("slab", W - 0.012, D - 0.012, tt, 0, 0, zt, 0.002))
    edge = _ring2d(sbox(-W / 2, -D / 2, W / 2, D / 2), 0.006)
    o = pc.extrude("edge", edge, tt, "XY", 0.0, bevel=0.0005); o.location = (0, 0, zt + tt / 2); pc.apply_tf(o); P["metal"].append(o)
    P["base"].append(_b("plinth", W - 0.36, D - 0.30, zt, 0, 0, 0, 0.004))
    band = _ring2d(sbox(-(W - 0.36) / 2 - 0.002, -(D - 0.30) / 2 - 0.002, (W - 0.36) / 2 + 0.002, (D - 0.30) / 2 + 0.002), 0.004)
    o = pc.extrude("band", band, 0.012, "XY", 0.0); o.location = (0, 0, zt * 0.55); pc.apply_tf(o); P["metal"].append(o)
    return P


def armchair_gulf(W=0.92, D=0.88, H=0.78):
    """Gulf majlis armchair: low walnut plinth with a brass band, deep box seat, upright back cushion
    and wide track arms in velvet."""
    P = {"base": [], "metal": [], "fabric": [], "cushion": []}
    pl = 0.10
    P["base"].append(_b("plinth", W, D, pl, 0, 0, 0, 0.004))
    band = _ring2d(sbox(-W / 2 - 0.002, -D / 2 - 0.002, W / 2 + 0.002, D / 2 + 0.002), 0.004)
    o = pc.extrude("band", band, 0.012, "XY", 0.0); o.location = (0, 0, 0.05); pc.apply_tf(o); P["metal"].append(o)
    aw = 0.15
    for s in (-1, 1):
        c, ws = pc.soft_box(f"arm{s}", (aw, D, 0.50), (s * (W / 2 - aw / 2), 0, pl + 0.25), 0.04, 7, 0.006, 0.004)
        P["fabric"] += [c] + ws
    c, ws = pc.soft_box("back", (W - 2 * aw, 0.18, H - pl), (0, D / 2 - 0.09, pl + (H - pl) / 2), 0.04, 7, 0.01, 0.004)
    P["fabric"] += [c] + ws
    c, ws = pc.soft_box("seatbase", (W - 2 * aw, D - 0.18, 0.20), (0, -0.09, pl + 0.10), 0.02, 5, 0.0, 0.002, welts=False)
    P["fabric"].append(c)
    c, ws = pc.soft_box("seat", (W - 2 * aw - 0.006, D - 0.20, 0.14), (0, -0.10, pl + 0.20 + 0.07), 0.035, 8, 0.016, 0.006)
    P["cushion"] += [c] + ws
    c, ws = pc.soft_box("backc", (W - 2 * aw - 0.02, 0.16, 0.40), (0, 0, 0.20), 0.04, 7, 0.028, 0.006)
    for o in [c] + ws:
        o.rotation_euler = (math.radians(-8), 0, 0); o.location = (0, D / 2 - 0.27, pl + 0.31); pc.apply_tf(o)
    P["cushion"] += [c] + ws
    return P


# ================================================================ ISLAMIC
def _iron_legs(P, n, Rl, Hl, r=0.008, a0=0.0, ring_z=0.12):
    for k in range(n):
        a = a0 + 2 * math.pi * k / n; ca, sa = math.cos(a), math.sin(a)
        pts = [((Rl) * ca, (Rl) * sa, Hl), ((Rl + 0.01) * ca, (Rl + 0.01) * sa, Hl * 0.55),
               ((Rl + 0.03) * ca, (Rl + 0.03) * sa, 0.08), ((Rl + 0.06) * ca, (Rl + 0.06) * sa, 0.012)]
        sp = []
        P2 = np.array(pts)
        for t in np.linspace(0, 1, 20):
            i = min(int(t * 3), 2); u = t * 3 - i; sp.append(tuple(P2[i] * (1 - u) + P2[i + 1] * u))
        P["metal"].append(pc.tube(f"leg{k}", sp, [r] * len(sp), 10))
        P["metal"].append(_scroll(f"foot{k}", (Rl + 0.06) * ca + 0.028 * ca, (Rl + 0.06) * sa + 0.028 * sa, 0.03, 0.026, 1.1, r * 0.9, a + math.pi))
        P["metal"].append(_scroll(f"cs{k}", (Rl - 0.005) * ca, (Rl - 0.005) * sa, Hl - 0.06, 0.035, 0.9, r * 0.7, a + math.pi, up=False))
    ring = [((Rl + 0.022) * math.cos(t), (Rl + 0.022) * math.sin(t), ring_z) for t in np.linspace(0, 2 * math.pi, 65)]
    P["metal"].append(pc.tube("ring", ring, [r * 0.8] * len(ring), 10, cap=False))


def coffee_zellige(A=0.80, H=0.42):
    """Moroccan octagonal coffee table: zellige top in a wrought-iron rim on four iron legs with
    scrolled feet and brackets and a ring stretcher."""
    P = {"tile": [], "metal": []}
    R = A / 2 / math.cos(math.pi / 8)
    octo = Polygon([(R * math.cos(math.pi / 8 + k * math.pi / 4), R * math.sin(math.pi / 8 + k * math.pi / 4)) for k in range(8)])
    tt = 0.025
    o = pc.extrude("top", octo.buffer(-0.010, join_style=2), tt, "XY", 0.0, bevel=0.001); o.location = (0, 0, H - tt / 2); pc.apply_tf(o); P["tile"].append(o)
    o = pc.extrude("rim", _ring2d(octo, 0.012), 0.04, "XY", 0.0, bevel=0.001); o.location = (0, 0, H - 0.02); pc.apply_tf(o); P["metal"].append(o)
    _iron_legs(P, 4, A / 2 - 0.08, H - 0.04, 0.009, math.pi / 4)
    return P


def side_zellige(R=0.23, H=0.52):
    """Moroccan round side table: zellige top in an iron rim on a three-leg wrought-iron base with
    scrolls."""
    P = {"tile": [], "metal": []}
    tt = 0.022
    P["tile"].append(pc.cyl("top", R - 0.01, tt, (0, 0, H - tt), 64, 0.001))
    o = pc.extrude("rim", _ring2d(Point(0, 0).buffer(R, quad_segs=32), 0.012), 0.035, "XY", 0.0, bevel=0.001); o.location = (0, 0, H - 0.0175); pc.apply_tf(o); P["metal"].append(o)
    _iron_legs(P, 3, R - 0.06, H - 0.035, 0.008, math.pi / 2, 0.14)
    return P


def sedari(W=2.20, D=0.78, H=0.74):
    """Moroccan sedari banquette: teak base with a carved apron of pointed arches, firm mattress,
    upright back cushions and round bolsters at the ends (back at +Y)."""
    P = {"base": [], "fabric": [], "cushion": []}
    bh = 0.26
    P["base"].append(_b("box", W - 0.04, D - 0.06, bh - 0.02, 0, 0.02, 0.0, 0.003))
    na = 6; span = (W - 0.10) / na
    holes = unary_union([affinity.translate(_pointed(-span / 2 + 0.03, span / 2 - 0.03, 0.06, 0.8), -W / 2 + 0.05 + span * (i + 0.5), 0.06) for i in range(na)])
    apron = sbox(-W / 2, 0, W / 2, bh).difference(holes)
    o = pc.extrude("apron", apron, 0.022, "XZ", 0.0, bevel=0.002); o.location = (0, -D / 2 + 0.011, 0); pc.apply_tf(o); P["base"].append(o)
    P["base"].append(_b("ledge", W, D, 0.02, 0, 0, bh - 0.02, 0.003))
    c, ws = pc.soft_box("mattress", (W - 0.01, D - 0.01, 0.15), (0, 0, bh + 0.075), 0.03, 8, 0.012, 0.006)
    P["fabric"] += [c] + ws
    nb = 3; bw = (W - 0.40) / nb
    for i in range(nb):
        x = -W / 2 + 0.20 + bw * (i + 0.5)
        c, ws = pc.soft_box(f"back{i}", (bw - 0.01, 0.16, H - bh - 0.15 + 0.04), (0, 0, (H - bh - 0.11) / 2), 0.035, 7, 0.026, 0.006)
        for o in [c] + ws:
            o.rotation_euler = (math.radians(-6), 0, 0); o.location = (x, D / 2 - 0.10, bh + 0.13); pc.apply_tf(o)
        P["cushion"] += [c] + ws
    for s in (-1, 1):
        prof = [(0, -0.30), (0.08, -0.30), (0.10, -0.29), (0.11, -0.27), (0.11, 0.27), (0.10, 0.29), (0.08, 0.30), (0, 0.30)]
        b = pc.lathe(f"bolster{s}", prof, 48); b.rotation_euler = (math.radians(90), 0, 0)
        b.location = (s * (W / 2 - 0.12), -0.02, bh + 0.15 + 0.105); pc.apply_tf(b); P["cushion"].append(b)
    return P


def vases_tadelakt():
    """Three tadelakt vessels: tall bottle, round-bellied jar and low bowl, hollow with real walls."""
    P = {"body": []}
    shapes = [([(0.05, 0), (0.09, 0.08), (0.10, 0.20), (0.07, 0.34), (0.035, 0.42), (0.04, 0.46)], -0.16, 0.04),
              ([(0.07, 0), (0.13, 0.07), (0.145, 0.15), (0.11, 0.25), (0.08, 0.29), (0.085, 0.31)], 0.06, -0.05),
              ([(0.06, 0), (0.12, 0.03), (0.16, 0.08), (0.175, 0.11)], 0.30, 0.06)]
    for k, (outer, x, y) in enumerate(shapes):
        t = 0.008; inner = [(max(r - t, 0.002), z) for r, z in outer[::-1]]
        prof = [(0, 0)] + outer + [(outer[-1][0] - t, outer[-1][1])] + inner[1:-1] + [(inner[-1][0], t), (0, t)]
        o = pc.lathe(f"v{k}", prof, 64); o.location = (x, y, 0); pc.apply_tf(o); P["body"].append(o)
    return P


def mirror_horseshoe(W=0.72, H=1.12):
    """Andalusian mirror: horseshoe-arch glass inside a zellige frame squared off by an alfiz,
    with brass rims round the arch and the outer edge (wall at +Y)."""
    P = {"tile": [], "metal": [], "mirror": [], "frame": []}
    a = W / 2 - 0.11; ys = H - 0.11 - a * 1.14 - math.sqrt((a * 1.14) ** 2 - a * a) + 0.02
    op = affinity.translate(_horseshoe(a, ys), 0, 0.10)
    outer = sbox(-W / 2, 0, W / 2, H)
    o = pc.extrude("tilefield", outer.buffer(-0.012).difference(op.buffer(0.012)), 0.018, "XZ", 0.0, bevel=0.001); o.location = (0, -0.009, 0); pc.apply_tf(o); P["tile"].append(o)
    o = pc.extrude("rim_out", _ring2d(outer, 0.014), 0.032, "XZ", 0.0, bevel=0.002); o.location = (0, -0.016, 0); pc.apply_tf(o); P["frame"].append(o)
    o = pc.extrude("rim_arch", op.buffer(0.014).difference(op), 0.026, "XZ", 0.0, bevel=0.002); o.location = (0, -0.013, 0); pc.apply_tf(o); P["metal"].append(o)
    o = pc.extrude("glass", op, 0.005, "XZ", 0.0); o.location = (0, -0.003, 0); pc.apply_tf(o); P["mirror"].append(o)
    return P


def console_horseshoe(W=1.20, D=0.36, H=0.80):
    """Andalusian console: walnut front apron pierced with five horseshoe arches over square legs,
    side aprons with one arch, a top with an inset zellige panel."""
    P = {"wood": [], "tile": []}
    tt = 0.035; zt = H - tt; lw = 0.05
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(_b(f"leg{sx}{sy}", lw, lw, zt, sx * (W / 2 - lw / 2 - 0.01), sy * (D / 2 - lw / 2 - 0.01), 0, 0.002))
    ah = 0.22; n = 5; a = (W - 0.12) / n / 2 - 0.025
    holes = unary_union([affinity.translate(_horseshoe(a, 0.05), -W / 2 + 0.06 + (W - 0.12) / n * (i + 0.5), 0.02) for i in range(n)])
    ap = sbox(-W / 2 + 0.01, 0, W / 2 - 0.01, ah).difference(holes)
    o = pc.extrude("front", ap, 0.02, "XZ", 0.0, bevel=0.002); o.location = (0, -D / 2 + 0.02, zt - ah); pc.apply_tf(o); P["wood"].append(o)
    o = pc.extrude("rear", sbox(-W / 2 + 0.01, 0, W / 2 - 0.01, ah * 0.5), 0.02, "XZ", 0.0); o.location = (0, D / 2 - 0.02, zt - ah * 0.5); pc.apply_tf(o); P["wood"].append(o)
    sa = sbox(-D / 2 + 0.06, 0, D / 2 - 0.06, ah).difference(affinity.translate(_horseshoe(0.06, 0.05), 0, 0.02))
    for s in (-1, 1):
        o = pc.extrude(f"side{s}", sa, 0.02, "YZ", s * (W / 2 - 0.02)); o.location = (0, 0, zt - ah); pc.apply_tf(o); P["wood"].append(o)
    frame = _ring2d(sbox(-W / 2, -D / 2, W / 2, D / 2), 0.06)
    o = pc.extrude("top", frame, tt, "XY", 0.0, bevel=0.003); o.location = (0, 0, zt + tt / 2); pc.apply_tf(o); P["wood"].append(o)
    P["wood"].append(_b("topbase", W - 0.12, D - 0.12, tt - 0.012, 0, 0, zt, 0.0005))
    P["tile"].append(_b("zellige", W - 0.124, D - 0.124, 0.011, 0, 0, zt + tt - 0.012, 0.0005))
    return P


def cabinet_turned_mashrabiya(W=1.00, D=0.42, H=1.65):
    """Cairene cabinet: walnut carcass, panelled lower doors, upper doors filled with true turned
    mashrabiya (rods with turned beads at every node and between nodes)."""
    P = {"wood": [], "lattice": [], "metal": []}
    t = 0.022; pl = 0.08; z1 = H - 0.08
    P["wood"].append(_b("plinth", W - 0.04, D - 0.04, pl, 0, 0.01, 0, 0.003))
    for s in (-1, 1): P["wood"].append(_b(f"side{s}", t, D, z1 - pl, s * (W / 2 - t / 2), 0, pl, 0.002))
    P["wood"].append(_b("back", W - 2 * t, 0.012, z1 - pl, 0, D / 2 - 0.006, pl, 0.001))
    for k, z in enumerate((pl, 0.70, 1.15, z1 - t)):
        P["wood"].append(_b(f"shelf{k}", W - 2 * t, D - 0.03, t, 0, 0, z, 0.001))
    P["wood"].append(_b("cornice", W + 0.04, D + 0.03, 0.05, 0, -0.015, z1, 0.006, 3))
    P["wood"].append(_b("cornice2", W + 0.07, D + 0.045, 0.03, 0, -0.022, z1 + 0.05, 0.004))
    dw = (W - 2 * t) / 2 - 0.004; yf = -D / 2 - 0.010
    for s in (-1, 1):
        x = s * (dw / 2 + 0.002)
        P["wood"].append(_frame_door(f"ld{s}", dw, 0.70 - pl - 0.01, 0.06, 0.02, x, yf, pl + 0.005))
        P["wood"].append(_b(f"lp{s}", dw - 0.12, 0.010, 0.70 - pl - 0.13, x, yf + 0.005, pl + 0.065, 0.004, 3))
        zu0, zu1 = 0.71, z1 - 0.01
        P["wood"].append(_frame_door(f"ud{s}", dw, zu1 - zu0, 0.05, 0.022, x, yf, zu0))
        p = 0.044; xs = np.arange(x - dw / 2 + 0.05 + p / 2, x + dw / 2 - 0.05, p); zs = np.arange(zu0 + 0.05 + p / 2, zu1 - 0.05, p)
        yl = yf
        for i, xx in enumerate(xs):
            P["lattice"].append(pc.cyl(f"rv{s}{i}", 0.0035, zu1 - zu0 - 0.10, (xx, yl, zu0 + 0.05), 8, 0.0))
        for j, zz in enumerate(zs):
            P["lattice"].append(pc.tube(f"rh{s}{j}", [(x - dw / 2 + 0.05, yl, zz), (x + dw / 2 - 0.05, yl, zz)], [0.0035, 0.0035], 8))
        for i, xx in enumerate(xs):
            for j, zz in enumerate(zs):
                P["lattice"].append(pc.sphere(f"n{s}{i}_{j}", 0.0085, (xx, yl, zz), 8, (1, 1, 1)))
                if j + 1 < len(zs): P["lattice"].append(pc.sphere(f"bv{s}{i}_{j}", 0.0065, (xx, yl, zz + p / 2), 8, (1, 1, 1.6)))
                if i + 1 < len(xs): P["lattice"].append(pc.sphere(f"bh{s}{i}_{j}", 0.0065, (xx + p / 2, yl, zz), 8, (1.6, 1, 1)))
        P["metal"].append(_knob(f"k{s}", s * 0.035, yf - 0.012, 0.68, 0.012))
    return P


def kursi_cairene(R=0.26, H=0.50):
    """Cairene / Damascene kursi: hexagonal table whose six sides are panels cut with pointed
    arches (corners become legs), inlaid top with a moulded edge, all in mother-of-pearl inlay."""
    P = {"body": [], "top": []}
    tt = 0.03; zt = H - tt
    a6 = R * math.cos(math.pi / 6) ; side = R
    for k in range(6):
        phi = math.pi / 6 + k * math.pi / 3
        hole = _pointed(-side / 2 + 0.035, side / 2 - 0.035, 0.24, 0.8)
        g = sbox(-side / 2, 0, side / 2, zt).difference(hole)
        o = pc.extrude(f"side{k}", g, 0.018, "XZ", 0.0, bevel=0.0015)
        o.location = (0, -(a6 - 0.009), 0); pc.apply_tf(o)
        o.rotation_euler = (0, 0, phi + math.pi / 2); pc.apply_tf(o); P["body"].append(o)
    hexa = Polygon([(R * 1.06 * math.cos(k * math.pi / 3), R * 1.06 * math.sin(k * math.pi / 3)) for k in range(6)])
    o = pc.extrude("top", hexa, tt, "XY", 0.0, bevel=0.004); o.location = (0, 0, zt + tt / 2); pc.apply_tf(o); P["top"].append(o)
    sh = Polygon([(R * 0.85 * math.cos(k * math.pi / 3), R * 0.85 * math.sin(k * math.pi / 3)) for k in range(6)])
    o = pc.extrude("shelf", sh, 0.018, "XY", 0.0, bevel=0.002); o.location = (0, 0, 0.06); pc.apply_tf(o); P["body"].append(o)
    return P


def pendant_star(A=0.32, T=0.16, drop=0.60):
    """Islamic star pendant: eight-point star lantern in pierced brass (star-lattice front and back,
    solid band round the edge) over an opal glass core, on a rod with canopy and finial."""
    P = {"metal": [], "glass": [], "bulb": []}
    a = A / 2 / math.sqrt(2)
    zc = -drop + A / 2
    star = pc.star8(0, 0, a)
    face = star.difference(pc.lattice_holes(star.buffer(-0.012, join_style=2), 0.05, 0.005))
    for y in (-T / 2, T / 2):
        o = pc.extrude(f"face{y}", face, 0.003, "XZ", 0.0); o.location = (0, y, zc); pc.apply_tf(o); P["metal"].append(o)
    o = pc.extrude("band", _ring2d(star, 0.004), T, "XZ", 0.0); o.location = (0, 0, zc); pc.apply_tf(o); P["metal"].append(o)
    o = pc.extrude("core", star.buffer(-0.03, join_style=2), T - 0.03, "XZ", 0.0); o.location = (0, 0, zc); pc.apply_tf(o); P["glass"].append(o)
    P["bulb"].append(pc.sphere("bulb", 0.025, (0, 0, zc), 16))
    top = zc + a * math.sqrt(2)
    P["metal"].append(pc.cyl("rod", 0.006, -top - 0.02, (0, 0, top), 16, 0.0))
    P["metal"].append(pc.cyl("canopy", 0.06, 0.02, (0, 0, -0.02), 48, 0.002))
    P["metal"].append(pc.sphere("finial", 0.014, (0, 0, zc - a * math.sqrt(2) - 0.012), 16))
    return P


def coffee_star(A=1.00, H=0.36):
    """Islamic-modern coffee table: eight-point star top in walnut with an inlaid brass star line,
    on an octagonal walnut plinth with a brass band."""
    P = {"wood": [], "metal": []}
    a = A / 2 / math.sqrt(2); tt = 0.04; zt = H - tt
    star = pc.star8(0, 0, a).buffer(0.008).buffer(-0.008)
    o = pc.extrude("top", star, tt, "XY", 0.0, bevel=0.004); o.location = (0, 0, zt + tt / 2); pc.apply_tf(o); P["wood"].append(o)
    o = pc.extrude("inlay", _ring2d(star.buffer(-0.05, join_style=2), 0.006), 0.002, "XY", 0.0); o.location = (0, 0, H + 0.0005); pc.apply_tf(o); P["metal"].append(o)
    Ro = A * 0.24
    octo = Polygon([(Ro * math.cos(math.pi / 8 + k * math.pi / 4), Ro * math.sin(math.pi / 8 + k * math.pi / 4)) for k in range(8)])
    o = pc.extrude("plinth", octo, zt, "XY", 0.0, bevel=0.004); o.location = (0, 0, zt / 2); pc.apply_tf(o); P["wood"].append(o)
    o = pc.extrude("band", _ring2d(octo.buffer(0.002, join_style=2), 0.004), 0.014, "XY", 0.0); o.location = (0, 0, 0.05); pc.apply_tf(o); P["metal"].append(o)
    return P


# ================================================================ LEVANT / PERSIAN / OTTOMAN
def chest_mop(W=1.00, D=0.46, H=0.56):
    """Damascene chest: body and lid in mother-of-pearl inlay, dark walnut mouldings, bracket feet,
    brass escutcheon and side handles."""
    P = {"body": [], "wood": [], "metal": []}
    fh = 0.06; zl = H - 0.07
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["wood"].append(_b(f"ft{sx}{sy}", 0.09, 0.09, fh, sx * (W / 2 - 0.045), sy * (D / 2 - 0.045), 0, 0.008, 3))
    P["wood"].append(_b("basemould", W + 0.01, D + 0.01, 0.025, 0, 0, fh, 0.006, 3))
    P["body"].append(_b("body", W - 0.01, D - 0.01, zl - fh - 0.025, 0, 0, fh + 0.025, 0.002))
    P["wood"].append(_b("lidmould", W + 0.02, D + 0.02, 0.025, 0, 0, zl, 0.008, 3))
    P["body"].append(_b("lid", W - 0.01, D - 0.01, H - zl - 0.025, 0, 0, zl + 0.025, 0.004))
    P["metal"].append(_b("esc", 0.05, 0.004, 0.07, 0, -D / 2 - 0.006, zl - 0.08, 0.001))
    for s in (-1, 1):
        P["metal"] += _ring_pull(f"h{s}", 0, 0, 0, 0.028, 0.004)
        for o in P["metal"][-2:]:
            o.rotation_euler = (0, 0, math.radians(90 * s)); pc.apply_tf(o)
            o.location = (s * (W / 2 + 0.002), 0, zl - 0.06); pc.apply_tf(o)
    return P


def armchair_mop(W=0.62, D=0.60, H=1.00):
    """Damascene armchair: square-section frame in mother-of-pearl inlay, flat arms on turned
    supports, an arched crest pierced with a star, a fretted splat and a crimson velvet seat."""
    P = {"frame": [], "fabric": []}
    sh = 0.44; lw = 0.045
    for sx in (-1, 1):
        for sy in (-1, 1):
            hh = H if sy > 0 else sh - 0.05
            P["frame"].append(_b(f"leg{sx}{sy}", lw, lw, hh, sx * (W / 2 - lw / 2), sy * (D / 2 - lw / 2), 0, 0.003))
    for k, (sx_, sy_, L, ax) in enumerate(((0, -1, W, "x"), (0, 1, W, "x"), (-1, 0, D, "y"), (1, 0, D, "y"))):
        size = (L - 2 * lw, 0.025, 0.08) if ax == "x" else (0.025, L - 2 * lw, 0.08)
        P["frame"].append(pc.box(f"rail{k}", size, (sx_ * (W / 2 - 0.02), sy_ * (D / 2 - 0.02), sh - 0.09), 0.002))
    for k, (sx_, sy_, L, ax) in enumerate(((0, -1, W, "x"), (-1, 0, D, "y"), (1, 0, D, "y"))):
        size = (L - 2 * lw, 0.02, 0.025) if ax == "x" else (0.02, L - 2 * lw, 0.025)
        P["frame"].append(pc.box(f"str{k}", size, (sx_ * (W / 2 - 0.02), sy_ * (D / 2 - 0.02), 0.12), 0.002))
    for s in (-1, 1):
        P["frame"].append(_b(f"arm{s}", 0.06, D - 0.02, 0.025, s * (W / 2 - 0.02), -0.01, 0.64, 0.004))
        P["frame"].append(pc.cyl(f"armsup{s}", 0.016, 0.64 - sh, (s * (W / 2 - 0.02), -D / 2 + 0.05, sh), 16, 0.002))
    cw = W - 2 * lw
    hc = cw / 2 - 0.03
    crest = sbox(-cw / 2, 0, cw / 2, 0.10).union(affinity.scale(Point(0, 0.10).buffer(hc, quad_segs=24), 1, 0.08 / hc, origin=(0, 0.10))).difference(pc.star8(0, 0.10, 0.03))
    o = pc.extrude("crest", crest, 0.025, "XZ", 0.0, bevel=0.002); o.location = (0, D / 2 - 0.02, H - 0.18); pc.apply_tf(o); P["frame"].append(o)
    splat = sbox(-0.12, 0, 0.12, H - 0.18 - sh - 0.02).difference(unary_union([pc.star8(0, z, 0.03) for z in (0.08, 0.22)]))
    o = pc.extrude("splat", splat, 0.018, "XZ", 0.0, bevel=0.002); o.location = (0, D / 2 - 0.02, sh + 0.0); pc.apply_tf(o); P["frame"].append(o)
    c, ws = pc.soft_box("seat", (W - 0.04, D - 0.06, 0.07), (0, -0.01, sh + 0.0), 0.02, 7, 0.012, 0.004)
    P["fabric"] += [c] + ws
    return P


def mirror_mop(W=0.80, H=1.10):
    """Damascene mirror: wide inlaid frame with a pointed-arch glass, crenellated crest and a
    moulded walnut edge (wall at +Y)."""
    P = {"frame": [], "wood": [], "mirror": []}
    f = 0.11; hb = H - 0.10
    op = affinity.translate(_pointed(-W / 2 + f, W / 2 - f, hb - f - (W - 2 * f) * 0.6, 0.75), 0, f)
    outer = sbox(-W / 2, 0, W / 2, hb)
    o = pc.extrude("frame", outer.difference(op.buffer(0.010)), 0.025, "XZ", 0.0, bevel=0.002); o.location = (0, -0.0135, 0); pc.apply_tf(o); P["frame"].append(o)
    o = pc.extrude("edge", outer.buffer(0.012, join_style=2).difference(outer), 0.035, "XZ", 0.0, bevel=0.003); o.location = (0, -0.0185, 0); pc.apply_tf(o); P["wood"].append(o)
    o = pc.extrude("inner", op.buffer(0.010).difference(op), 0.03, "XZ", 0.0, bevel=0.002); o.location = (0, -0.015, 0); pc.apply_tf(o); P["wood"].append(o)
    o = pc.extrude("glass", op, 0.005, "XZ", 0.0); o.location = (0, -0.004, 0); pc.apply_tf(o); P["mirror"].append(o)
    P["wood"].append(_b("cbase", W + 0.03, 0.04, 0.025, 0, -0.021, hb + 0.012, 0.003))
    P["frame"].append(_merlons("crest", W, 0.07, 7, 0.025, -0.0125, hb + 0.037, kind="step"))
    return P


def console_ablaq(W=1.30, D=0.40, H=0.82):
    """Damascene console: two end piers built in alternating courses of white and black marble
    (ablaq), white marble top with an inlaid black border and a black lower shelf."""
    P = {"stone": [], "accent": []}
    tt = 0.04; zt = H - tt; pw = 0.16
    n = 8; ch = zt / n
    for s in (-1, 1):
        for k in range(n):
            P["stone" if k % 2 == 0 else "accent"].append(_b(f"c{s}{k}", pw, D - 0.04, ch - 0.0015, s * (W / 2 - pw / 2 - 0.01), 0, k * ch, 0.0015))
    P["stone"].append(_b("top", W, D, tt, 0, 0, zt, 0.003))
    o = pc.extrude("border", _ring2d(sbox(-W / 2 + 0.03, -D / 2 + 0.03, W / 2 - 0.03, D / 2 - 0.03), 0.02), 0.0015, "XY", 0.0)
    o.location = (0, 0, H + 0.0004); pc.apply_tf(o); P["accent"].append(o)
    P["accent"].append(_b("shelf", W - 2 * pw - 0.02, D - 0.06, 0.03, 0, 0, 0.10, 0.003))
    return P


def divan(W=2.80, D=0.86, H=0.80):
    """Ottoman divan: long low walnut platform on turned feet, mattress, row of upright back
    cushions and two bolsters in crimson-and-gold velvet (back at +Y)."""
    P = {"wood": [], "fabric": [], "cushion": []}
    fh = 0.12; ph = 0.11
    for x in np.linspace(-W / 2 + 0.06, W / 2 - 0.06, 4):
        for y in (-D / 2 + 0.06, D / 2 - 0.06):
            prof = [(0, 0), (0.030, 0), (0.034, 0.02), (0.022, 0.05), (0.032, 0.075), (0.028, fh), (0, fh)]
            o = pc.lathe(f"ft{x:.2f}{y:.2f}", prof, 24); o.location = (x, y, 0); pc.apply_tf(o); P["wood"].append(o)
    P["wood"].append(_b("platform", W, D, ph, 0, 0, fh, 0.006, 3))
    c, ws = pc.soft_box("mattress", (W - 0.02, D - 0.02, 0.14), (0, 0, fh + ph + 0.07), 0.03, 8, 0.012, 0.006)
    P["fabric"] += [c] + ws
    nb = 4; bw = (W - 0.44) / nb; z0 = fh + ph + 0.12
    for i in range(nb):
        x = -W / 2 + 0.22 + bw * (i + 0.5)
        c, ws = pc.soft_box(f"back{i}", (bw - 0.01, 0.17, H - z0 + 0.02), (0, 0, (H - z0 + 0.02) / 2), 0.04, 7, 0.03, 0.007)
        for o in [c] + ws:
            o.rotation_euler = (math.radians(-7), 0, 0); o.location = (x, D / 2 - 0.11, z0); pc.apply_tf(o)
        P["cushion"] += [c] + ws
    for s in (-1, 1):
        prof = [(0, -0.32), (0.08, -0.32), (0.105, -0.30), (0.11, -0.28), (0.11, 0.28), (0.105, 0.30), (0.08, 0.32), (0, 0.32)]
        b = pc.lathe(f"bolster{s}", prof, 48); b.rotation_euler = (math.radians(90), 0, 0)
        b.location = (s * (W / 2 - 0.12), -0.03, fh + ph + 0.14 + 0.105); pc.apply_tf(b); P["cushion"].append(b)
    return P


def iznik_panel(nx=4, nz=3, s=0.25):
    """Ottoman tile panel: a field of Iznik-style tiles (each a separate glazed tile with a slight
    bevel) set on a backing board inside a walnut moulding (wall at +Y)."""
    P = {"tile": [], "frame": []}
    f = 0.05; W = nx * s + 2 * f; H = nz * s + 2 * f
    P["frame"].append(_b("board", nx * s, 0.012, nz * s, 0, 0.006, f, 0.0))
    for i in range(nx):
        for j in range(nz):
            P["tile"].append(_b(f"t{i}{j}", s - 0.002, 0.010, s - 0.002, -nx * s / 2 + s * (i + 0.5), -0.005, f + s * j + 0.001, 0.0012))
    g = sbox(-W / 2, 0, W / 2, H).difference(sbox(-W / 2 + f, f, W / 2 - f, H - f))
    o = pc.extrude("frame", g, 0.035, "XZ", 0.0, bevel=0.006); o.location = (0, -0.005, 0); pc.apply_tf(o); P["frame"].append(o)
    return P


def mirror_mosaic(R=0.32):
    """Persian aineh-kari mirror mosaic: a round plaster medallion faced with hundreds of small
    mirror facets set at slightly varied angles in star and ring patterns, inside a carved rim
    (wall at +Y)."""
    P = {"base": [], "mirror": []}
    rng = np.random.default_rng(21)
    o = pc.cyl("disc", R, 0.02, (0, 0, 0), 96, 0.004); o.rotation_euler = (math.radians(90), 0, 0); o.location = (0, 0.01, R); pc.apply_tf(o); P["base"].append(o)
    o = pc.extrude("rim", _ring2d(Point(0, 0).buffer(R + 0.012, quad_segs=48), 0.03), 0.034, "XZ", 0.0, bevel=0.006)
    o.location = (0, -0.002, R); pc.apply_tf(o); P["base"].append(o)
    st = pc.star8(0, 0, 0.06)
    o = pc.extrude("star", st, 0.004, "XZ", 0.0, bevel=0.0005); o.location = (0, -0.002, R); pc.apply_tf(o); P["mirror"].append(o)
    k = 0
    for rr, n, sz in ((0.10, 16, 0.026), (0.135, 20, 0.024), (0.17, 26, 0.024), (0.205, 32, 0.022), (0.24, 38, 0.022), (0.275, 44, 0.02)):
        for i in range(n):
            a = 2 * math.pi * (i + 0.5 * (k % 2)) / n
            q = _b(f"f{k}_{i}", sz, 0.003, sz * (1.3 if k % 2 else 1.0), 0, 0, -sz / 2, 0.0003, 1)
            q.rotation_euler = (math.radians(rng.normal(0, 6)), math.radians(math.degrees(a) + rng.normal(0, 4)), math.radians(rng.normal(0, 6)))
            q.location = (rr * math.cos(a), -0.002, R + rr * math.sin(a)); pc.apply_tf(q); P["mirror"].append(q)
        k += 1
    return P


def vases_turquoise():
    """Three Persian turquoise-glazed vessels: tall long-necked bottle, round jar and footed bowl,
    hollow with real walls."""
    P = {"body": []}
    shapes = [([(0.045, 0), (0.05, 0.01), (0.10, 0.10), (0.11, 0.17), (0.08, 0.24), (0.03, 0.28), (0.025, 0.40), (0.04, 0.43)], -0.15, 0.04),
              ([(0.06, 0), (0.065, 0.01), (0.13, 0.08), (0.14, 0.16), (0.12, 0.24), (0.09, 0.27), (0.095, 0.29)], 0.07, -0.06),
              ([(0.05, 0), (0.05, 0.03), (0.07, 0.035), (0.14, 0.08), (0.17, 0.13)], 0.31, 0.06)]
    for k, (outer, x, y) in enumerate(shapes):
        t = 0.007; inner = [(max(r - t, 0.002), z) for r, z in outer[::-1]]
        prof = [(0, 0)] + outer + [(outer[-1][0] - t, outer[-1][1])] + inner[1:-1] + [(inner[-1][0], t), (0, t)]
        o = pc.lathe(f"v{k}", prof, 64)
        o.location = (x, y, 0); pc.apply_tf(o); P["body"].append(o)
    return P


def lamp_turquoise(H=0.64, shade_d=0.38, shade_h=0.26):
    """Persian table lamp: turquoise-glazed gourd body on a brass foot with brass neck, linen drum
    shade."""
    P = {"body": [], "metal": [], "shade": [], "bulb": []}
    P["metal"].append(pc.lathe("foot", [(0, 0), (0.075, 0), (0.075, 0.012), (0.06, 0.02), (0, 0.02)], 64))
    body = [(0, 0.02), (0.06, 0.02), (0.10, 0.06), (0.12, 0.13), (0.10, 0.20), (0.06, 0.25), (0.05, 0.30), (0.07, 0.34), (0.05, 0.37), (0, 0.37)]
    P["body"].append(pc.lathe("gourd", body, 96))
    P["metal"].append(pc.lathe("neck", [(0, 0.37), (0.022, 0.37), (0.022, 0.40), (0.012, 0.41), (0.008, H - shade_h * 0.6), (0, H - shade_h * 0.6)], 32))
    zs0 = H - shade_h
    P["shade"].append(pc.lathe("shade", [(shade_d / 2, zs0), (shade_d / 2 - 0.02, H), (shade_d / 2 - 0.0225, H), (shade_d / 2 - 0.0025, zs0), (shade_d / 2, zs0)], 96))
    P["bulb"].append(pc.sphere("bulb", 0.03, (0, 0, zs0 + 0.08), 16))
    for k in range(3):
        a = 2 * math.pi * k / 3
        P["metal"].append(pc.tube(f"spider{k}", [(0, 0, H - shade_h * 0.6), ((shade_d / 2 - 0.03) * math.cos(a), (shade_d / 2 - 0.03) * math.sin(a), H - 0.004)], [0.0016, 0.0016], 8))
    return P
