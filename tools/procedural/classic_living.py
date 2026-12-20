import math
"""Procedural modern-classic living-room pieces (batch 15). Every function returns {slot: [objects]}
in metres, Z up, front -Y (seating: sitter faces -Y, back at +Y; wall pieces: wall at +Y;
ceiling pieces: ceiling at the top). build_item.py assigns materials and normalises. Designs
are original to this library; sizes follow upholstered, lacquered and marble living-room
furniture sold in Saudi Arabia (sofa seat height 450-480 mm, coffee tables 400-450 mm)."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity
import proc_common as pc
from bedroom import _sq_leg
from entrance import _turned, _turned_leg, _panel_door, _plinth_moulding, _top_moulding, _fluted_column_xs, _tufted_top
from warm_living import _soft, _ext, _sector
from classic_bed import _upright, _tufted_panel, _bun, _sabot_leg, _marble_top, _chapeau, _shade_drum, _bulb, _spider, _ring_pull
from boho_bed import _ring_tube


# ================================================================ helpers
def _pleated(name, rb, rt, z0, h, pleats=40, t=0.003, amp=0.03):
    """Knife-pleated fabric shade (open shell) from radius rb at z0 to rt at z0 + h."""
    prof = [(rb + (rt - rb) * (z - z0) / h, z) for z in np.linspace(z0, z0 + h, 10)]
    prof += [(rb + (rt - rb) * (z - z0) / h - t, z) for z in np.linspace(z0 + h, z0, 10)]
    sh = pc.lathe(name, prof, segs=pleats * 4, smooth_angle=70)
    co = np.array([v.co[:] for v in sh.data.vertices]); a = np.arctan2(co[:, 1], co[:, 0])
    k = 1 + amp * np.abs(np.sin(pleats * a / 2)); co[:, 0] *= k; co[:, 1] *= k
    sh.data.vertices.foreach_set("co", co.ravel()); sh.data.update()
    for p in sh.data.polygons: p.use_smooth = True
    return sh


def _shade_rings(P, name, rb, rt, z0, h, slot="metal"):
    """Wire rings at the top and bottom of a shade and a three-arm spider at the top."""
    for z, r in ((z0 + 0.004, rb - 0.004), (z0 + h - 0.004, rt - 0.004)):
        P[slot].append(_ring_tube(f"{name}_ring{z:.3f}", r, z, 0.0018, n=96))
    _spider(P, f"{name}_sp", rt, z0 + h - 0.004, slot)


def _tpanel(name, W, H, T, x, y_back, z0, nx, ny, dimple, cuts):
    """Upright diamond-tufted panel like classic_bed._tufted_panel, but with an explicit mesh
    density and no decimation (decimating long thin panels folds the pleats over)."""
    objs = _tufted_top(name, W, H, T, 0.0, nx, ny, dimple, cuts=cuts, max_faces=None, pleat_w=0.016)
    c = objs[0]   # dissolve the flat hidden faces (sides/back) only; the tufted face keeps its grid
    import bmesh
    bm = bmesh.new(); bm.from_mesh(c.data)
    zt = max(v.co.z for v in bm.verts)
    def _keep(f):
        cc = f.calc_center_median()
        return cc.z > zt - 0.05 and abs(cc.x) < W / 2 - 0.03 and abs(cc.y) < H / 2 - 0.03
    low = [f for f in bm.faces if not _keep(f)]
    low_set = set(low)
    eds = [e for e in bm.edges if all(lf in low_set for lf in e.link_faces)]
    vs = [v for v in bm.verts if all(lf in low_set for lf in v.link_faces)]
    bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(1.0), verts=vs, edges=eds)
    bmesh.ops.triangulate(bm, faces=bm.faces[:])   # planar tris: dimpled quads are non-planar
    bm.to_mesh(c.data); bm.free(); c.data.update()
    for p_ in c.data.polygons: p_.use_smooth = True
    return _upright(objs, x, y_back, z0 + H / 2)


def _rot(objs, ax, deg, about=(0, 0, 0)):
    """Rotate objects about an axis through `about` (and bake)."""
    for o in objs:
        pc.apply_tf(o)                                            # bake any location the primitive kept
        o.location = (-about[0], -about[1], -about[2]); pc.apply_tf(o)
        r = [0, 0, 0]; r["xyz".index(ax)] = math.radians(deg); o.rotation_euler = r; pc.apply_tf(o)
        o.location = about; pc.apply_tf(o)
    return objs


def _move(objs, d):
    for o in objs:
        pc.apply_tf(o); o.location = d; pc.apply_tf(o)
    return objs


def _scroll_face(name, x_in, x_out, x_roll, z0, z_roll, r, y, t=0.03):
    """Front face of a scroll (rolled) arm: arm panel outline and the round end of the roll."""
    sh = unary_union([sbox(min(x_in, x_out), z0, max(x_in, x_out), z_roll), Point(x_roll, z_roll).buffer(r, quad_segs=16)])
    return pc.extrude(name, _soft(sh, 0.006), t, "XZ", y, bevel=0.01)


# ================================================================ SEATING
def sofa_classic(W=2.40, D=0.94, H=0.86, seats=3, seat_h=0.47, arm_h=0.66, leg_h=0.13, roll=0.075):
    """Classic sofa: flared scroll arms over recessed arm panels, upholstered back frame with
    loose welted back cushions, loose welted seat cushions, turned front legs with aged-brass
    toe caps and splayed square back legs."""
    P = {"fabric": [], "cushion": [], "legs": [], "metal": []}
    yb, yf = D / 2, -D / 2
    aw = 0.19; iw = W - 2 * aw
    zd = seat_h - 0.13                                            # top of the sprung deck
    c, ws = pc.soft_box("base", (W - 0.03, D - 0.03, zd - leg_h), (0, 0, leg_h + (zd - leg_h) / 2), 0.02, 10, 0.003, 0.004, welts=True)
    P["fabric"] += [c] + ws
    bk = _soft(sbox(-W / 2 + 0.01, leg_h, W / 2 - 0.01, H - 0.01), 0.06)
    P["fabric"].append(pc.extrude("backframe", bk, 0.16, "XZ", yb - 0.08, bevel=0.03))
    zr = arm_h - roll
    for s in (-1, 1):
        xin, xout, xr = s * (W / 2 - aw), s * (W / 2 - 0.03), s * (W / 2 - roll)
        P["fabric"].append(pc.box(f"armpanel{s}", (aw - 0.03, D - 0.12, zr - leg_h), ((xin + xout) / 2, -0.06, leg_h + (zr - leg_h) / 2), 0.02, 3))
        P["fabric"].append(pc.tube(f"roll{s}", [(xr, yf + 0.012, zr), (xr, yb - 0.14, zr)], [roll, roll], 32))
        P["fabric"].append(_scroll_face(f"scroll{s}", xin, xout, xr, leg_h + 0.01, zr, roll + 0.004, yf + 0.006))
    sd = D - 0.30; cw = iw / seats
    for k in range(seats):
        cx = -iw / 2 + cw * (k + 0.5)
        c, ws = pc.soft_box(f"seat{k}", (cw - 0.014, sd, seat_h - zd), (cx, yf + 0.012 + sd / 2, zd + (seat_h - zd) / 2), 0.035, 10, 0.018, 0.008, welts=True)
        P["cushion"] += [c] + ws
        bh = H - seat_h - 0.03
        b, wb = pc.soft_box(f"back{k}", (cw - 0.04, 0.18, bh), (0, 0, 0), 0.04, 8, 0.03, 0.01, welts=True)
        for o in [b] + wb:
            o.rotation_euler = (math.radians(-12), 0, 0); o.location = (cx, yb - 0.25, seat_h + bh / 2 - 0.005); pc.apply_tf(o)
        P["cushion"] += [b] + wb
    xs = [-(W / 2 - 0.09), W / 2 - 0.09] + ([0.0] if W > 2.0 else [])
    for x in xs:
        parts = _turned_leg(f"legf{x:.2f}", x, yf + 0.07, leg_h + 0.002, 0.026, 0.0, ferrule=0.026)
        P["legs"].append(parts[0]); P["metal"].append(parts[1])
        bl = _sq_leg(f"legb{x:.2f}", 0, 0, leg_h + 0.006, 0.04, 0.026)
        bl.rotation_euler = (math.radians(-10), 0, 0); bl.location = (x, yb - 0.07, 0.0); pc.apply_tf(bl); P["legs"].append(bl)
    return P


def sofa_chesterfield(W=2.20, D=0.92, H=0.76, seat_h=0.46, leg_h=0.09):
    """Chesterfield-style sofa: back and arms at one height, deep diamond button tufting on
    the inner back and inner arms, continuous rolled top edge, two loose welted seat
    cushions, turned bun feet."""
    P = {"fabric": [], "cushion": [], "legs": []}
    yb, yf = D / 2, -D / 2
    zd = seat_h - 0.12
    c, ws = pc.soft_box("base", (W - 0.02, D - 0.02, zd - leg_h), (0, 0, leg_h + (zd - leg_h) / 2), 0.02, 10, 0.003, 0.004, welts=True)
    P["fabric"] += [c] + ws
    r = 0.068; zr = H - r
    # back shell and tufted inner back
    P["fabric"].append(pc.box("backshell", (W - 0.02, 0.08, zr - leg_h), (0, yb - 0.04, leg_h + (zr - leg_h) / 2), 0.02, 3))
    P["fabric"] += _tpanel("iback", W - 0.36, zr - zd + 0.02, 0.12, 0, yb - 0.075, zd - 0.01, 12, 2, 0.026, 150)
    P["fabric"].append(pc.tube("broll", [(-W / 2 + 0.09, yb - 0.075, zr), (W / 2 - 0.09, yb - 0.075, zr)], [r, r], 32))
    for s in (-1, 1):
        P["fabric"].append(pc.box(f"armshell{s}", (0.07, D - 0.03, zr - leg_h), (s * (W / 2 - 0.035), -0.005, leg_h + (zr - leg_h) / 2), 0.02, 3))
        arm = _tpanel(f"iarm{s}", D - 0.20, zr - zd + 0.02, 0.11, 0, 0, zd - 0.01, 4, 2, 0.026, 64)
        _rot(arm, "z", 90 if s < 0 else -90)
        _move(arm, (s * (W / 2 - 0.07), -0.045, 0))
        P["fabric"] += arm
        P["fabric"].append(pc.tube(f"aroll{s}", [(s * (W / 2 - 0.09), yf + 0.014, zr), (s * (W / 2 - 0.09), yb - 0.06, zr)], [r, r], 32))
        P["fabric"].append(_scroll_face(f"scroll{s}", s * (W / 2 - 0.18), s * (W / 2 - 0.005), s * (W / 2 - 0.09), leg_h + 0.01, zr, r + 0.004, yf + 0.008))
    iw = W - 0.36; sd = D - 0.22
    for k in range(2):
        cx = -iw / 2 + iw / 2 * (k + 0.5)
        c, ws = pc.soft_box(f"seat{k}", (iw / 2 - 0.006, sd, seat_h - zd), (cx, yf + 0.015 + sd / 2, zd + (seat_h - zd) / 2), 0.035, 10, 0.016, 0.008, welts=True)
        P["cushion"] += [c] + ws
    for x in (-(W / 2 - 0.08), 0.0, W / 2 - 0.08):
        for y in (yf + 0.08, yb - 0.08):
            P["legs"].append(_bun(f"foot{x:.2f}{y:.2f}", x, y, leg_h + 0.002, 0.038))
    return P


def chair_slipper(W=0.62, D=0.74, H=0.94, seat_h=0.46, leg_h=0.16):
    """Armless slipper chair: tall tight back with a raised-centre top and welted edge, loose
    welted seat cushion, turned front legs with brass caps, splayed square back legs."""
    P = {"fabric": [], "cushion": [], "legs": [], "metal": []}
    yb, yf = D / 2, -D / 2
    zb = seat_h - 0.09
    c, ws = pc.soft_box("base", (W - 0.01, D - 0.04, zb - leg_h), (0, -0.01, leg_h + (zb - leg_h) / 2), 0.02, 8, 0.003, 0.004, welts=True)
    P["fabric"] += [c] + ws
    out = _soft(_chapeau(W, H - 0.05 - (zb - 0.04), 0.05, 0.0), 0.03)
    bk = pc.extrude("back", out, 0.13, "XZ", 0.0, bevel=0.035)
    bk.location = (0, 0, zb - 0.04); pc.apply_tf(bk)
    _rot([bk], "x", -8, (0, 0, zb)); _move([bk], (0, yb - 0.12, 0)); P["fabric"].append(bk)
    c, ws = pc.soft_box("seat", (W - 0.03, D - 0.17, 0.10), (0, -0.07, zb + 0.05), 0.035, 10, 0.016, 0.008, welts=True)
    P["cushion"] += [c] + ws
    for s in (-1, 1):
        parts = _turned_leg(f"legf{s}", s * (W / 2 - 0.06), yf + 0.06, leg_h + 0.002, 0.024, 0.0, ferrule=0.024)
        P["legs"].append(parts[0]); P["metal"].append(parts[1])
        bl = _sq_leg(f"legb{s}", 0, 0, leg_h + 0.006, 0.038, 0.024)
        bl.rotation_euler = (math.radians(-12), 0, 0); bl.location = (s * (W / 2 - 0.06), yb - 0.08, 0.0); pc.apply_tf(bl); P["legs"].append(bl)
    return P


def chair_barrel(R=0.38, H=0.78, seat_h=0.46, arm_h=0.64, leg_h=0.15, n_ch=13):
    """Barrel (tub) chair: curved shell whose height falls from the back to the arms, vertical
    channel tufting on the inside, round welted seat cushion, four turned legs with brass caps."""
    P = {"fabric": [], "cushion": [], "legs": [], "metal": []}
    a0, a1 = math.radians(-25), math.radians(205)                 # shell wraps 230 degrees round the back
    pm = (a1 - a0) / 2

    def ht(a):
        f = abs(a - math.pi / 2) / pm
        return arm_h + (H - arm_h) * (1 - f ** 2)
    shell = pc.extrude("shell", _sector(R - 0.07, R, a0, a1, 96), H - leg_h, "XY", leg_h + (H - leg_h) / 2, bevel=0.02)
    co = np.array([v.co[:] for v in shell.data.vertices])
    for i, (x, y, z) in enumerate(co):
        a = math.atan2(y, x)
        if a < -math.pi / 2: a += 2 * math.pi
        a = min(max(a, a0), a1)
        co[i, 2] = leg_h + (z - leg_h) * (ht(a) - leg_h) / (H - leg_h)
    shell.data.vertices.foreach_set("co", co.ravel()); shell.data.update(); P["fabric"].append(shell)
    base = pc.lathe("base", [(0, leg_h), (R - 0.02, leg_h), (R - 0.01, leg_h + 0.01), (R - 0.01, seat_h - 0.11), (R - 0.025, seat_h - 0.10), (0, seat_h - 0.10)], segs=96)
    P["fabric"].append(base)
    rc = R - 0.11; zc = seat_h - 0.10
    seat = pc.lathe("seat", [(0, zc), (rc - 0.03, zc), (rc, zc + 0.02), (rc + 0.004, zc + 0.05), (rc, zc + 0.08), (rc - 0.03, zc + 0.10), (0, zc + 0.108)], segs=96)
    seat.location = (0, -0.07, 0); pc.apply_tf(seat); P["cushion"].append(seat)
    P["cushion"].append(_ring_tube("seatwelt", rc + 0.003, zc + 0.05, 0.0045, n=96)); P["cushion"][-1].location = (0, -0.07, 0); pc.apply_tf(P["cushion"][-1])
    rr = R - 0.07 - 0.03
    for k in range(n_ch):
        a = a0 + 0.06 + (a1 - a0 - 0.12) * k / (n_ch - 1)
        x, y = rr * math.cos(a), rr * math.sin(a)
        zt = ht(a) - 0.03
        pts = [(x, y, seat_h - 0.04), (x, y, zt - 0.03), (x * 1.01, y * 1.01, zt), (x * 1.04, y * 1.04, zt + 0.012)]
        P["fabric"].append(pc.tube(f"ch{k}", pts, [0.038, 0.038, 0.03, 0.012], 16))
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        parts = _turned_leg(f"leg{k}", (R - 0.08) * math.cos(a), (R - 0.08) * math.sin(a), leg_h + 0.002, 0.024, 0.0, ferrule=0.024)
        P["legs"].append(parts[0]); P["metal"].append(parts[1])
    return P


def ottoman_cocktail(W=1.10, D=0.70, H=0.44, T=0.14, leg_h=0.20):
    """Rectangular cocktail ottoman: diamond button-tufted top, welted upholstered apron,
    turned legs on aged-brass cup castors."""
    P = {"fabric": [], "legs": [], "metal": []}
    za = H - T
    c, ws = pc.soft_box("apron", (W, D, za - leg_h + 0.012), (0, 0, leg_h + (za - leg_h + 0.012) / 2), 0.02, 8, 0.003, 0.004, welts=True)
    P["fabric"] += [c] + ws
    P["fabric"] += _tufted_top("top", W, D, T, za, 5, 3, 0.024, cuts=80, max_faces=70000)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * (W / 2 - 0.06), sy * (D / 2 - 0.06)
            P["legs"] += _turned_leg(f"leg{sx}{sy}", x, y, leg_h - 0.03 + 0.002, 0.026, 0.03)
            P["metal"].append(_turned(f"cup{sx}{sy}", [(0, 0.022), (0.02, 0.022), (0.02, 0.034), (0, 0.034)], x, y, 24))
            w = pc.cyl(f"wheel{sx}{sy}", 0.018, 0.012, (0, 0, 0), 24, 0.002)
            w.rotation_euler = (0, math.radians(90), 0); w.location = (x - 0.006, y, 0.018); pc.apply_tf(w); P["metal"].append(w)
    return P


def bench_scroll(W=1.30, D=0.48, H=0.64, seat_h=0.46, leg_h=0.17):
    """Window bench with outward-scrolled upholstered ends, loose welted seat cushion and
    turned legs with brass caps."""
    P = {"fabric": [], "cushion": [], "legs": [], "metal": []}
    zb = seat_h - 0.08
    c, ws = pc.soft_box("base", (W - 0.06, D - 0.02, zb - leg_h), (0, 0, leg_h + (zb - leg_h) / 2), 0.02, 8, 0.003, 0.004, welts=True)
    P["fabric"] += [c] + ws
    r = 0.065
    for s in (-1, 1):
        xi, xo = s * (W / 2 - 0.13), s * (W / 2 - 0.05)
        sh = unary_union([sbox(min(xi, xo), leg_h + 0.01, max(xi, xo), H - r - 0.01),
                          Point(s * (W / 2 - r), H - r).buffer(r, quad_segs=16),
                          Polygon([(xi, H - r - 0.04), (s * (W / 2 - r), H - 0.005), (s * (W / 2 - r), H - r), (xo, H - r - 0.06)]).buffer(0)])
        P["fabric"].append(pc.extrude(f"end{s}", _soft(sh, 0.008), D - 0.02, "XZ", 0.0, bevel=0.02))
    c, ws = pc.soft_box("seat", (W - 0.27, D - 0.04, 0.09), (0, 0, zb + 0.045), 0.03, 10, 0.014, 0.007, welts=True)
    P["cushion"] += [c] + ws
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts = _turned_leg(f"leg{sx}{sy}", sx * (W / 2 - 0.08), sy * (D / 2 - 0.07), leg_h + 0.002, 0.024, 0.0, ferrule=0.024)
            P["legs"].append(parts[0]); P["metal"].append(parts[1])
    return P


# ================================================================ TABLES
def coffee_brass_marble(W=1.20, D=0.70, H=0.42, top_t=0.025, tb=0.022, shelf_z=0.10):
    """Coffee table: aged-brass square-tube frame with a lower glass shelf, marble top with a
    small eased edge resting in the frame."""
    P = {"metal": [], "stone": [], "glass": []}
    zt = H - top_t
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.box(f"leg{sx}{sy}", (tb, tb, zt), (sx * (W / 2 - tb / 2), sy * (D / 2 - tb / 2), zt / 2), 0.0015))
    for z in (zt - tb / 2, shelf_z):
        for sy in (-1, 1):
            P["metal"].append(pc.box(f"rx{z:.2f}{sy}", (W - 2 * tb, tb, tb), (0, sy * (D / 2 - tb / 2), z), 0.0015))
        for sx in (-1, 1):
            P["metal"].append(pc.box(f"ry{z:.2f}{sx}", (tb, D - 2 * tb, tb), (sx * (W / 2 - tb / 2), 0, z), 0.0015))
    P["glass"].append(pc.box("shelf", (W - 2 * tb + 0.012, D - 2 * tb + 0.012, 0.008), (0, 0, shelf_z + tb / 2 + 0.004), 0.001))
    P["stone"].append(pc.box("top", (W + 0.004, D + 0.004, top_t), (0, 0, zt + top_t / 2), 0.004, 3))
    return P


def coffee_fluted_drum(Dm=1.00, H=0.40, top_t=0.03, base_d=0.64, n=40):
    """Round coffee table: fluted lacquered drum base on a recessed aged-brass toe ring,
    marble top with a moulded edge."""
    P = {"body": [], "stone": [], "metal": []}
    R, rb = Dm / 2, base_d / 2
    P["metal"].append(pc.lathe("toe", [(0, 0), (rb - 0.025, 0), (rb - 0.02, 0.025), (0, 0.025)], segs=96))
    P["body"].append(_ext("drum", _fluted_column_xs(rb, n, 0.013), 0.024, H - top_t))
    zt = H - top_t
    prof = [(0, zt), (R - 0.012, zt), (R - 0.004, zt + 0.004), (R, zt + 0.012), (R, zt + top_t - 0.01), (R - 0.006, zt + top_t - 0.002),
            (R - 0.014, zt + top_t), (0, zt + top_t)]
    P["stone"].append(pc.lathe("top", prof, segs=128, smooth_angle=40))
    return P


def side_brass_tripod(Dm=0.50, H=0.56, top_t=0.022):
    """Gueridon side table: marble top in an aged-brass gallery, three slim tapered legs that
    curve outward to small ball feet, brass ring stretcher."""
    P = {"metal": [], "stone": []}
    R = Dm / 2; zt = H - top_t
    P["stone"].append(pc.lathe("top", [(0, zt), (R - 0.006, zt), (R, zt + 0.006), (R, zt + top_t - 0.004), (R - 0.004, zt + top_t), (0, zt + top_t)], segs=96))
    P["metal"].append(pc.lathe("gallery", [(R + 0.001, zt - 0.006), (R + 0.006, zt - 0.006), (R + 0.006, zt + top_t + 0.012), (R + 0.002, zt + top_t + 0.012), (R + 0.001, zt - 0.006)], segs=96))
    P["metal"].append(_ring_tube("collar", R - 0.06, zt - 0.012, 0.009))
    for k in range(3):
        a = math.radians(90 + 120 * k); ca, sa = math.cos(a), math.sin(a)
        pts = []
        for t in np.linspace(0, 1, 14):
            r = (R - 0.06) + 0.035 * math.sin(math.pi * t) * 0.6 + (0.02 * t)
            pts.append((r * ca, r * sa, zt - 0.012 - (zt - 0.03) * t))
        P["metal"].append(pc.tube(f"leg{k}", pts, list(np.linspace(0.012, 0.007, 14)), 16))
        x, y, _ = pts[-1]
        P["metal"].append(pc.sphere(f"ball{k}", 0.016, (x, y, 0.016), 20))
    P["metal"].append(_ring_tube("stretcher", R - 0.04, 0.17, 0.006))
    return P


def side_pedestal_marble(Dm=0.45, H=0.55, top_t=0.025):
    """Marble pedestal side table: round top with a moulded edge on a turned baluster column
    with an aged-brass collar, stepped round foot."""
    P = {"stone": [], "metal": []}
    R = Dm / 2; zt = H - top_t
    foot = [(0, 0), (0.17, 0), (0.17, 0.02), (0.155, 0.03), (0.15, 0.045), (0.12, 0.055), (0.11, 0.07), (0, 0.07)]
    P["stone"].append(pc.lathe("foot", foot, segs=96, smooth_angle=35))
    col = [(0, 0.07), (0.08, 0.07), (0.085, 0.09), (0.07, 0.12), (0.058, 0.17), (0.05, 0.25), (0.046, zt - 0.10), (0.052, zt - 0.06), (0.075, zt - 0.03),
           (0.09, zt - 0.01), (0.09, zt), (0, zt)]
    P["stone"].append(pc.lathe("column", col, segs=64))
    P["metal"].append(pc.lathe("collar", [(0, zt - 0.13), (0.052, zt - 0.13), (0.054, zt - 0.12), (0.052, zt - 0.11), (0, zt - 0.11)], segs=64))
    P["stone"].append(pc.lathe("top", [(0, zt), (R - 0.012, zt), (R - 0.004, zt + 0.005), (R, zt + 0.012), (R - 0.004, zt + top_t - 0.002), (R - 0.01, zt + top_t), (0, zt + top_t)], segs=128))
    return P


def _nest_table(P, name, W, D, H, cx, cy):
    zt = H - 0.012
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.cyl(f"{name}l{sx}{sy}", 0.009, zt, (cx + sx * (W / 2 - 0.012), cy + sy * (D / 2 - 0.012), 0), 20, 0.0))
        P["metal"].append(pc.tube(f"{name}s{sx}", [(cx + sx * (W / 2 - 0.012), cy - D / 2 + 0.012, 0.05), (cx + sx * (W / 2 - 0.012), cy + D / 2 - 0.012, 0.05)], [0.006, 0.006], 12))
    rim = sbox(cx - W / 2, cy - D / 2, cx + W / 2, cy + D / 2).difference(sbox(cx - W / 2 + 0.006, cy - D / 2 + 0.006, cx + W / 2 - 0.006, cy + D / 2 - 0.006))
    P["metal"].append(_ext(f"{name}rim", rim, zt - 0.006, H + 0.006, 0.001))
    P["metal"].append(_ext(f"{name}tray", sbox(cx - W / 2 + 0.004, cy - D / 2 + 0.004, cx + W / 2 - 0.004, cy + D / 2 - 0.004), zt - 0.006, zt, 0.0))
    P["glass"].append(_ext(f"{name}glass", sbox(cx - W / 2 + 0.007, cy - D / 2 + 0.007, cx + W / 2 - 0.007, cy + D / 2 - 0.007), zt + 0.0005, zt + 0.0085, 0.0))


def side_nest_brass(W1=0.56, D1=0.42, H1=0.55, W2=0.46, D2=0.38, H2=0.47, pull=0.20):
    """Pair of nesting side tables: slim aged-brass round-rod frames with side runners and
    bronze-glass tops in brass trays; the smaller one is shown half pulled out."""
    P = {"metal": [], "glass": []}
    _nest_table(P, "a", W1, D1, H1, 0, 0)
    _nest_table(P, "b", W2, D2, H2, 0, -pull)
    return P


def console_brass_x(W=1.50, D=0.40, H=0.80, top_t=0.025, tb=0.02):
    """Console table: aged-brass square-tube frame with X-braced ends and a low rail carrying a
    bronze-glass shelf, marble top."""
    P = {"metal": [], "stone": [], "glass": []}
    zt = H - top_t; xe = W / 2 - tb / 2
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.box(f"leg{sx}{sy}", (tb, tb, zt), (sx * xe, sy * (D / 2 - tb / 2), zt / 2), 0.0015))
        L = math.hypot(D - 2 * tb, zt - 0.16 - tb)
        for d_ in (-1, 1):                                          # X brace in the end frame
            b = pc.box(f"x{sx}{d_}", (tb * 0.8, L, tb * 0.8), (0, 0, 0), 0.0012)
            b.rotation_euler = (d_ * math.atan2(zt - 0.16 - tb, D - 2 * tb), 0, 0); b.location = (sx * xe, 0, 0.16 + (zt - tb - 0.16) / 2); pc.apply_tf(b)
            P["metal"].append(b)
        P["metal"].append(pc.box(f"ey{sx}", (tb, D - 2 * tb, tb), (sx * xe, 0, 0.16), 0.0015))
        P["metal"].append(pc.box(f"ty{sx}", (tb, D - 2 * tb, tb), (sx * xe, 0, zt - tb / 2), 0.0015))
    for sy in (-1, 1):
        P["metal"].append(pc.box(f"tx{sy}", (W - 2 * tb, tb, tb), (0, sy * (D / 2 - tb / 2), zt - tb / 2), 0.0015))
        P["metal"].append(pc.box(f"bx{sy}", (W - 2 * tb, tb, tb), (0, sy * (D / 2 - tb / 2), 0.16), 0.0015))
    P["glass"].append(pc.box("shelf", (W - 2 * tb + 0.01, D - 2 * tb + 0.01, 0.008), (0, 0, 0.16 + tb / 2 + 0.004), 0.001))
    P["stone"].append(pc.box("top", (W + 0.004, D + 0.004, top_t), (0, 0, zt + top_t / 2), 0.004, 3))
    return P


def media_panelled(W=2.00, D=0.45, H=0.62, plinth=0.08, top_t=0.025):
    """Media unit: lacquered case on a moulded plinth, four raised-panel doors with aged-brass
    ring pulls, fluted pilaster strips at both ends, marble top with an eased edge."""
    P = {"body": [], "door": [], "top": [], "handle": []}
    zc, zt = plinth + 0.012, H - top_t
    P["body"].append(pc.box("case", (W - 0.02, D - 0.04, zt - zc), (0, 0.01, zc + (zt - zc) / 2), 0.002))
    _plinth_moulding(P, "body", W - 0.02, D - 0.04, 0.0, plinth, 0.010)
    P["body"][-2].location = (0, 0.01, 0); pc.apply_tf(P["body"][-2]); P["body"][-1].location = (0, 0.01, 0); pc.apply_tf(P["body"][-1])
    yfc = -D / 2 + 0.03
    pw = 0.08; dw = (W - 0.02 - 2 * pw) / 4
    for s in (-1, 1):
        P["body"].append(pc.box(f"pilbase{s}", (pw, 0.022, zt - zc), (s * (W / 2 - 0.01 - pw / 2), yfc - 0.011, zc + (zt - zc) / 2), 0.002))
        fl = pc.extrude(f"flutes{s}", _fluted_strip(pw - 0.016, 0.01, 4), zt - zc - 0.06, "XY", 0.0)
        fl.location = (s * (W / 2 - 0.01 - pw / 2), yfc - 0.022, zc + (zt - zc) / 2); pc.apply_tf(fl); P["body"].append(fl)
    for k in range(4):
        cx = -W / 2 + 0.01 + pw + dw * (k + 0.5)
        _panel_door(P, dw - 0.004, zt - zc - 0.012, cx, zc + 0.006, yfc - 0.02, 0.02, "door", rail=0.06)
        xp = cx + (dw / 2 - 0.06) * (1 if k % 2 == 0 else -1)
        P["handle"] += _ring_pull(f"pull{k}", xp, yfc - 0.024, zc + (zt - zc) / 2 + 0.02)
    P["top"] += _marble_top("top", W + 0.01, D + 0.004, zt, top_t)
    return P


def _fluted_strip(w, depth, n):
    """Plan section (XY, y toward -Y is the face) of a flat strip of width w with n flutes."""
    s = sbox(-w / 2, -depth, w / 2, 0)
    p = w / n
    r = min(p * 0.38, depth * 0.85)
    return s.difference(unary_union([Point(-w / 2 + p * (k + 0.5), -depth).buffer(r, quad_segs=8) for k in range(n)]))


# ================================================================ STORAGE
def bookcase_arched(W=1.00, D=0.38, H=2.10, plinth=0.09, base_h=0.78):
    """Lacquered bookcase: arched opening in a moulded face frame, four shelves, contrasting
    back panel, lower cupboard with two raised-panel doors and ring pulls, cornice and plinth
    mouldings."""
    P = {"body": [], "back": [], "door": [], "handle": []}
    t = 0.022; zc = plinth + 0.012; yf = -D / 2 + 0.02
    zt = H - 0.05
    P["body"].append(pc.box("sideL", (t, D - 0.04, zt - zc - t), (-W / 2 + t / 2, 0.0, zc + (zt - zc - t) / 2), 0.0015))
    P["body"].append(pc.box("sideR", (t, D - 0.04, zt - zc - t), (W / 2 - t / 2, 0.0, zc + (zt - zc - t) / 2), 0.0015))
    P["body"].append(pc.box("ctop", (W, D - 0.04, t), (0, 0.0, zt - t / 2), 0.0015))
    P["back"].append(pc.box("backp", (W - 2 * t, 0.008, zt - zc - t), (0, D / 2 - 0.024, zc + (zt - zc - t) / 2), 0.0))
    _plinth_moulding(P, "body", W, D - 0.04, 0.0, plinth, 0.012)
    P["body"].append(pc.box("cor1", (W + 0.03, D - 0.025, 0.03), (0, -0.0075, zt + 0.015), 0.006, 3))
    P["body"].append(pc.box("cor2", (W + 0.06, D - 0.01, 0.02), (0, -0.015, zt + 0.04), 0.005, 3))
    # lower cupboard: deck and doors
    zd = zc + base_h
    P["body"].append(pc.box("deck", (W + 0.012, D - 0.016, 0.03), (0, -0.01, zd + 0.015), 0.004, 3))
    dw = (W - 0.012) / 2
    for s in (-1, 1):
        cx = s * (dw / 2 + 0.002)
        _panel_door(P, dw, base_h - 0.006, cx, zc + 0.003, yf - 0.02, 0.02, "door", rail=0.065)
        P["handle"] += _ring_pull(f"pull{s}", s * 0.05, yf - 0.024, zc + base_h * 0.72)
    # arched face frame over the open shelving
    fh = zt - (zd + 0.03); ow = W - 0.14
    frame = sbox(-W / 2, 0, W / 2, fh).difference(pc.arch(-ow / 2, ow / 2, fh - 0.07 - ow / 2))
    ff = pc.extrude("face", frame, 0.022, "XZ", 0.0, bevel=0.003); ff.location = (0, yf - 0.011, zd + 0.03); pc.apply_tf(ff); P["body"].append(ff)
    bead = pc.arch(-ow / 2 - 0.012, ow / 2 + 0.012, fh - 0.07 - ow / 2).difference(pc.arch(-ow / 2, ow / 2, fh - 0.07 - ow / 2))
    bb = pc.extrude("bead", bead.intersection(sbox(-W, 0.0, W, fh)), 0.01, "XZ", 0.0, bevel=0.003)
    bb.location = (0, yf - 0.026, zd + 0.03); pc.apply_tf(bb); P["body"].append(bb)
    for k in range(4):
        z = zd + 0.03 + (fh - 0.07 - ow / 2) * (k + 1) / 5 + 0.0
        P["body"].append(pc.box(f"shelf{k}", (W - 2 * t, D - 0.06, 0.022), (0, -0.002, z), 0.0015))
    return P


def screen_panelled(pw=0.50, H=1.80, n=3, t=0.03, ang=28.0, foot=0.04):
    """Three-panel folding screen: lacquered moulded frames with a raised-centre top,
    upholstered fields edged by a bead, aged-brass hinges, small turned feet. Shown open
    in a zigzag."""
    P = {"frame": [], "fabric": [], "metal": []}
    out = _chapeau(pw, H - 0.05, 0.05, foot)
    inner = _soft(out.buffer(-0.055, join_style=2), 0.006)
    p = np.array([0.0, 0.0])
    for k in range(n):
        a = math.radians(ang if k % 2 == 0 else -ang)
        objs = [pc.extrude(f"fr{k}", out.difference(inner), t, "XZ", 0.0, bevel=0.006)]
        bead = inner.buffer(0.007).difference(inner)
        objs.append(pc.extrude(f"bd{k}", bead, t + 0.008, "XZ", 0.0, bevel=0.002))
        fab = pc.extrude(f"fb{k}", inner.buffer(-0.0005), t - 0.008, "XZ", 0.0, bevel=0.003)
        for s in (-1, 1):
            objs.append(_bun(f"ft{k}{s}", s * (pw / 2 - 0.05), 0, foot + 0.002, 0.018))
        allo = objs + [fab]
        _move(allo, (pw / 2, 0, 0)); _rot(allo, "z", math.degrees(a)); _move(allo, (p[0], p[1], 0))
        P["frame"] += objs[:2]; P["frame"] += objs[2:]; P["fabric"].append(fab)
        if k:
            for z in (foot + 0.18, foot + (H - foot) / 2, H - 0.22):
                P["metal"].append(pc.cyl(f"hg{k}{z:.2f}", 0.007, 0.07, (p[0], p[1], z - 0.035), 16, 0.001))
        p = p + pw * np.array([math.cos(a), math.sin(a)])
    allp = P["frame"] + P["fabric"] + P["metal"]
    _move(allp, (-p[0] / 2, 0, 0))
    return P


def cabinet_glazed(W=0.90, D=0.40, H=1.85, leg_h=0.16):
    """Display cabinet: lacquered case on tapered legs with aged-brass sabots, two glazed doors
    with astragal glazing bars, three glass shelves, cornice moulding, brass knob pulls."""
    P = {"body": [], "legs": [], "metal": [], "glass": []}
    t = 0.02; zc = leg_h; zt = H - 0.05; yf = -D / 2 + 0.02
    P["body"].append(pc.box("bottom", (W + 0.008, D - 0.036, 0.05), (0, 0, zc + 0.025), 0.003))
    for s in (-1, 1):
        P["body"].append(pc.box(f"side{s}", (t, D - 0.04, zt - zc - t), (s * (W / 2 - t / 2), 0, zc + (zt - zc - t) / 2), 0.0015))
    P["body"].append(pc.box("back", (W - 2 * t, 0.01, zt - zc), (0, D / 2 - 0.025, zc + (zt - zc) / 2), 0.0))
    P["body"].append(pc.box("ctop", (W, D - 0.04, t), (0, 0, zt - t / 2), 0.0015))
    P["body"].append(pc.box("cor1", (W + 0.03, D - 0.025, 0.03), (0, -0.0075, zt + 0.015), 0.006, 3))
    P["body"].append(pc.box("cor2", (W + 0.06, D - 0.01, 0.02), (0, -0.015, zt + 0.04), 0.005, 3))
    for k in range(3):
        P["glass"].append(pc.box(f"shelf{k}", (W - 2 * t - 0.004, D - 0.08, 0.008), (0, 0.0, zc + 0.05 + (zt - zc - 0.07) * (k + 1) / 4), 0.001))
    dw = (W - 0.006) / 2; dh = zt - t - (zc + 0.05) - 0.006
    for s in (-1, 1):
        cx = s * (dw / 2 + 0.0015); z0 = zc + 0.05 + 0.003
        fr = sbox(-dw / 2, 0, dw / 2, dh).difference(sbox(-dw / 2 + 0.05, 0.06, dw / 2 - 0.05, dh - 0.05))
        bars = [sbox(-0.006, 0.06, 0.006, dh - 0.05)] + [sbox(-dw / 2 + 0.05, 0.06 + (dh - 0.11) * j / 3 - 0.006, dw / 2 - 0.05, 0.06 + (dh - 0.11) * j / 3 + 0.006) for j in (1, 2)]
        d = pc.extrude(f"door{s}", unary_union([fr] + bars), 0.022, "XZ", 0.0, bevel=0.003); d.location = (cx, yf - 0.011, z0); pc.apply_tf(d); P["body"].append(d)
        g = pc.box(f"pane{s}", (dw - 0.09, 0.004, dh - 0.1), (cx, yf - 0.006, z0 + 0.06 + (dh - 0.11) / 2), 0.0)
        P["glass"].append(g)
        kb = _turned(f"knob{s}", [(0, 0), (0.008, 0), (0.007, 0.012), (0.014, 0.022), (0.012, 0.03), (0, 0.032)], 0, 0, 24)
        kb.rotation_euler = (math.radians(90), 0, 0); kb.location = (s * 0.03, yf - 0.022, z0 + dh * 0.5); pc.apply_tf(kb); P["metal"].append(kb)
    for sx in (-1, 1):
        for sy in (-1, 1):
            _sabot_leg(P, f"leg{sx}{sy}", sx * (W / 2 - 0.035), sy * (D / 2 - 0.055), leg_h + 0.001, 0.04, 0.024, 0.045)
    return P


# ================================================================ LIGHTING
def pendant_globe_bar(L=1.20, n=5, drop=0.75, g=0.16):
    """Linear pendant: aged-brass bar on two rods from a long canopy, five opal glass globes
    held in brass galleries. Ceiling at the top (z = drop)."""
    P = {"metal": [], "glass": [], "bulb": []}
    zb = g + 0.07
    P["metal"].append(pc.box("canopy", (0.36, 0.07, 0.025), (0, 0, drop - 0.0125), 0.004, 2))
    for s in (-1, 1):
        P["metal"].append(pc.cyl(f"rod{s}", 0.004, drop - 0.025 - zb, (s * 0.15, 0, zb), 12, 0.0))
    P["metal"].append(pc.tube("bar", [(-L / 2, 0, zb), (L / 2, 0, zb)], [0.012, 0.012], 24))
    for s in (-1, 1):
        P["metal"].append(pc.sphere(f"end{s}", 0.016, (s * L / 2, 0, zb), 20))
    for k in range(n):
        x = -L / 2 + 0.08 + (L - 0.16) * k / (n - 1)
        P["metal"].append(pc.cyl(f"stem{k}", 0.006, zb - g - 0.035, (x, 0, g + 0.035), 16, 0.0))
        P["metal"].append(_turned(f"gal{k}", [(0, g + 0.005), (0.032, g + 0.005), (0.036, g - 0.006), (0.04, g - 0.006), (0.04, g + 0.012), (0.018, g + 0.035), (0, g + 0.035)], x, 0, 48))
        P["glass"].append(pc.sphere(f"globe{k}", g / 2, (x, 0, g / 2), 48))
        P["bulb"].append(pc.sphere(f"bulb{k}", 0.025, (x, 0, g / 2 + 0.01), 16, (1, 1, 1.3)))
    return P


def chandelier_ring(D=0.80, H=0.52, drop=0.45, n=8):
    """Two-tier ring chandelier: two aged-brass hoops on three rods from a central turned stem,
    candle sleeves with bobeche cups and E14 candle bulbs on both tiers. Ceiling at the top."""
    P = {"metal": [], "candle": [], "bulb": []}
    T = H + drop
    P["metal"].append(_turned("canopy", [(0, T), (0.07, T), (0.07, T - 0.018), (0.03, T - 0.045), (0, T - 0.045)], 0, 0, 48))
    P["metal"].append(pc.cyl("rod", 0.008, T - 0.045 - (H - 0.02), (0, 0, H - 0.02), 16, 0.0))
    stem = [(0, 0.0), (0.02, 0.0), (0.035, 0.03), (0.022, 0.06), (0.012, 0.08), (0.012, H - 0.06), (0.03, H - 0.04), (0.012, H - 0.02), (0, H - 0.02)]
    P["metal"].append(pc.lathe("stem", stem, segs=48))
    for tier, (R, z, m) in enumerate(((D / 2 - 0.02, 0.10, n), (D / 2 * 0.52, 0.27, n // 2 + 1))):
        P["metal"].append(_ring_tube(f"hoop{tier}", R, z, 0.008))
        for k in range(3):
            a = math.radians(90 + 120 * k + 60 * tier)
            P["metal"].append(pc.tube(f"spoke{tier}{k}", [(0.012 * math.cos(a), 0.012 * math.sin(a), z + 0.06), (R * math.cos(a), R * math.sin(a), z)], [0.005, 0.005], 10))
        for k in range(m):
            a = 2 * math.pi * (k + 0.5 * tier) / m
            x, y = R * math.cos(a), R * math.sin(a)
            P["metal"].append(_turned(f"cup{tier}{k}", [(0, z), (0.012, z), (0.034, z + 0.012), (0.032, z + 0.018), (0, z + 0.018)], x, y, 32))
            P["candle"].append(_turned(f"slv{tier}{k}", [(0, z + 0.018), (0.012, z + 0.018), (0.012, z + 0.115), (0, z + 0.115)], x, y, 24))
            P["bulb"].append(_bulb(f"b{tier}{k}", x, y, z + 0.115, 1.0, candle=True))
    return P


def floor_lamp_tray(H=1.60, base_d=0.32, tray_d=0.32, tray_z=0.64, shade_top=0.30, shade_bot=0.44, shade_h=0.32):
    """Floor lamp with a side tray: round marble base, aged-brass stem with a marble tray in a
    brass gallery at side-table height, pleated linen shade, E27 LED."""
    P = {"stone": [], "metal": [], "shade": [], "bulb": []}
    rb = base_d / 2
    P["stone"].append(pc.lathe("base", [(0, 0), (rb - 0.006, 0), (rb, 0.006), (rb, 0.03), (rb - 0.012, 0.04), (0, 0.04)], segs=96))
    zs = H - shade_h
    P["metal"].append(pc.cyl("stem", 0.011, zs + 0.05 - 0.04, (0, 0, 0.04), 24, 0.0))
    rt_ = tray_d / 2
    P["stone"].append(pc.lathe("tray", [(0.012, tray_z), (rt_ - 0.004, tray_z), (rt_, tray_z + 0.004), (rt_, tray_z + 0.018), (0.012, tray_z + 0.018)], segs=96))
    P["metal"].append(pc.lathe("gal", [(rt_ + 0.001, tray_z - 0.004), (rt_ + 0.005, tray_z - 0.004), (rt_ + 0.005, tray_z + 0.03), (rt_ + 0.001, tray_z + 0.03), (rt_ + 0.001, tray_z - 0.004)], segs=96))
    P["metal"].append(pc.lathe("hub", [(0, tray_z - 0.03), (0.03, tray_z - 0.03), (0.016, tray_z), (0, tray_z)], segs=32))
    P["metal"].append(pc.cyl("holder", 0.02, 0.05, (0, 0, zs + 0.02), 24, 0.002))
    rt, rbt = shade_top / 2, shade_bot / 2
    P["shade"].append(_pleated("shade", rbt, rt, zs, shade_h, 44))
    _shade_rings(P, "sh", rbt, rt, zs, shade_h)
    P["metal"].append(pc.cyl("hubs", 0.012, 0.012, (0, 0, H - 0.01), 16, 0.0))
    P["metal"].append(pc.cyl("rods", 0.004, H - 0.01 - (zs + 0.07), (0, 0, zs + 0.07), 12, 0.0))
    P["bulb"].append(pc.sphere("bulb", 0.03, (0, 0, zs + 0.11), 24, (1, 1, 1.3)))
    return P


def lamp_urn(H=0.72, shade_top=0.26, shade_bot=0.40, shade_h=0.27):
    """Table lamp: glazed ceramic urn with two loop handles on a square marble plinth,
    aged-brass neck and finial, pleated shade, E27 LED."""
    P = {"ceramic": [], "stone": [], "metal": [], "shade": [], "bulb": []}
    P["stone"].append(pc.box("plinth", (0.17, 0.17, 0.035), (0, 0, 0.0175), 0.004, 2))
    z0 = 0.035
    urn = [(0, z0), (0.05, z0), (0.055, z0 + 0.01), (0.035, z0 + 0.03), (0.032, z0 + 0.05), (0.06, z0 + 0.07), (0.11, z0 + 0.13), (0.125, z0 + 0.19),
           (0.12, z0 + 0.23), (0.09, z0 + 0.28), (0.06, z0 + 0.31), (0.058, z0 + 0.33), (0.07, z0 + 0.34), (0.07, z0 + 0.35), (0, z0 + 0.35)]
    P["ceramic"].append(pc.lathe("urn", urn, segs=96))
    for s in (-1, 1):
        pts = [(s * 0.075, 0, z0 + 0.315), (s * 0.12, 0, z0 + 0.32), (s * 0.15, 0, z0 + 0.29), (s * 0.145, 0, z0 + 0.25), (s * 0.12, 0, z0 + 0.225)]
        P["ceramic"].append(pc.tube(f"handle{s}", pts, [0.009] * 5, 16))
    zn = z0 + 0.35
    zs = H - shade_h
    P["metal"].append(pc.lathe("neck", [(0, zn), (0.04, zn), (0.04, zn + 0.012), (0.018, zn + 0.03), (0.012, zn + 0.03), (0, zn + 0.03)], segs=48))
    P["metal"].append(pc.cyl("rod", 0.006, zs + 0.06 - (zn + 0.03), (0, 0, zn + 0.03), 16, 0.0))
    rt, rb = shade_top / 2, shade_bot / 2
    P["shade"].append(_pleated("shade", rb, rt, zs, shade_h, 36))
    _shade_rings(P, "sh", rb, rt, zs, shade_h)
    P["metal"].append(_turned("finial", [(0, H - 0.004), (0.012, H - 0.004), (0.014, H + 0.01), (0.006, H + 0.025), (0, H + 0.028)], 0, 0, 24))
    P["bulb"].append(pc.sphere("bulb", 0.03, (0, 0, zs + 0.1), 24, (1, 1, 1.3)))
    return P


def lamp_candlestick(H=0.64, shade_top=0.22, shade_bot=0.34, shade_h=0.22):
    """Table lamp: tall turned aged-brass candlestick column on a stepped square marble base,
    tapered linen drum shade, E27 LED."""
    P = {"stone": [], "metal": [], "shade": [], "bulb": []}
    P["stone"].append(pc.box("base1", (0.16, 0.16, 0.025), (0, 0, 0.0125), 0.004, 2))
    P["stone"].append(pc.box("base2", (0.12, 0.12, 0.02), (0, 0, 0.035), 0.004, 2))
    zs = H - shade_h; z0 = 0.045
    col = [(0, z0), (0.045, z0), (0.048, z0 + 0.01), (0.03, z0 + 0.03), (0.026, z0 + 0.05), (0.034, z0 + 0.065), (0.02, z0 + 0.08), (0.016, zs - 0.12),
           (0.024, zs - 0.10), (0.016, zs - 0.085), (0.016, zs - 0.02), (0.04, zs - 0.01), (0.042, zs - 0.002), (0.014, zs), (0, zs)]
    P["metal"].append(pc.lathe("column", col, segs=48))
    P["metal"].append(pc.cyl("holder", 0.018, 0.05, (0, 0, zs), 24, 0.002))
    rt, rb = shade_top / 2, shade_bot / 2
    P["shade"].append(_shade_drum("shade", rb, rt, zs, shade_h))
    _shade_rings(P, "sh", rb, rt, zs, shade_h)
    P["metal"].append(pc.cyl("rod", 0.004, H - 0.006 - (zs + 0.05), (0, 0, zs + 0.05), 12, 0.0))
    P["metal"].append(_turned("finial", [(0, H - 0.006), (0.01, H - 0.006), (0.012, H + 0.006), (0, H + 0.016)], 0, 0, 24))
    P["bulb"].append(pc.sphere("bulb", 0.03, (0, 0, zs + 0.09), 24, (1, 1, 1.3)))
    return P


def picture_light(L=0.60, reach=0.20, rise=0.10):
    """Picture light: round aged-brass wall plate, swan-neck arm, hooded half-round shade with
    an LED strip, end caps. Wall at +Y; fixed above a frame."""
    P = {"metal": [], "bulb": []}
    yw = 0.0
    bp = pc.cyl("plate", 0.04, 0.012, (0, 0, 0), 48, 0.002); bp.rotation_euler = (math.radians(90), 0, 0); bp.location = (0, yw - 0.0, 0.04); pc.apply_tf(bp); P["metal"].append(bp)
    pts = [(0, yw - 0.012, 0.04), (0, yw - 0.06, 0.05), (0, yw - 0.12, 0.08), (0, yw - reach + 0.03, 0.04 + rise), (0, yw - reach, 0.04 + rise - 0.01)]
    P["metal"].append(pc.tube("arm", pts, [0.006] * 5, 12))
    zc = 0.04 + rise - 0.03; yc = yw - reach - 0.02
    hood = _sector(0.034, 0.037, math.radians(-20), math.radians(200), 32)
    h = pc.extrude("hood", hood, L, "YZ", 0.0); h.location = (0, yc, zc); pc.apply_tf(h); P["metal"].append(h)
    for s in (-1, 1):
        c = pc.extrude(f"cap{s}", Point(0, 0).buffer(0.037, quad_segs=16).intersection(sbox(-0.05, -0.013, 0.05, 0.05)), 0.004, "YZ", 0.0)
        c.location = (s * L / 2, yc, zc); pc.apply_tf(c); P["metal"].append(c)
    P["bulb"].append(pc.box("led", (L - 0.02, 0.012, 0.004), (0, yc, zc + 0.012), 0.0))
    return P


def sconce_globe(H=0.34, reach=0.24, g=0.15):
    """Wall sconce: round aged-brass backplate, curved arm rising to a gallery that holds an
    opal glass globe, E14 LED. Wall at +Y."""
    P = {"metal": [], "glass": [], "bulb": []}
    bp = _turned("plate", [(0, 0), (0.055, 0), (0.06, 0.006), (0.05, 0.016), (0.02, 0.022), (0, 0.022)], 0, 0, 48)
    bp.rotation_euler = (math.radians(90), 0, 0); bp.location = (0, 0.0, 0.09); pc.apply_tf(bp); P["metal"].append(bp)
    yg = -reach; zg = H - g - 0.02
    pts = [(0, -0.02, 0.09), (0, -0.08, 0.085), (0, -0.16, 0.1), (0, yg + 0.01, zg - 0.05), (0, yg, zg - 0.03)]
    P["metal"].append(pc.tube("arm", pts, [0.008] * 5, 16))
    P["metal"].append(_turned("gal", [(0, zg - 0.035), (0.02, zg - 0.035), (0.045, zg), (0.05, zg + 0.014), (0.044, zg + 0.016), (0, zg + 0.004)], 0, yg, 48))
    P["glass"].append(pc.sphere("globe", g / 2, (0, yg, zg + g / 2 + 0.004), 48))
    P["bulb"].append(pc.sphere("bulb", 0.022, (0, yg, zg + g / 2), 16, (1, 1, 1.3)))
    return P


# ================================================================ TEXTILES
def cushions_flange(S=0.55, flange=0.05):
    """Cushion trio: two Oxford (flanged) square cushions standing and a lumbar cushion with a
    covered centre button in front."""
    P = {"cushion": [], "fabric": []}
    for s in (-1, 1):
        body, _ = pc.soft_box(f"sq{s}", (S - 2 * flange + 0.01, S - 2 * flange + 0.01, 0.15), (0, 0, 0.075), 0.06, 14, 0.07, 0.02, welts=False)
        fl = pc.box(f"fl{s}", (S, S, 0.008), (0, 0, 0.075), 0.0035, 2)
        for o in (body, fl):
            o.rotation_euler = (math.radians(74), 0, math.radians(s * 4)); o.location = (s * 0.28, 0.10, S / 2 + 0.01); pc.apply_tf(o)
        P["cushion"] += [body, fl]
    c, ws = pc.soft_box("lumbar", (0.50, 0.30, 0.11), (0, 0, 0.055), 0.04, 12, 0.045, 0.012, welts=True, welt_r=0.0045)
    for o in [c] + ws:
        o.rotation_euler = (math.radians(70), 0, 0); o.location = (0, -0.13, 0.17); pc.apply_tf(o)
    P["fabric"] += [c] + ws
    co = np.array([v.co[:] for v in c.data.vertices]); nrm = np.array([0, -math.sin(math.radians(70)), math.cos(math.radians(70))])
    i = np.argmax((co - np.array([0, -0.13, 0.17])) @ nrm - 2.0 * np.abs(co[:, 0]))
    P["fabric"].append(pc.sphere("btn", 0.014, tuple(co[i] + np.array([0, -0.004, 0])), 16, (1, 0.55, 1)))
    return P


PLEAT = 0.28


def cushions_round_pleated(Dm=0.45, n=24, t=0.10):
    """Pair of round cushions with radial pleats gathered to a covered centre button and a
    piped edge, one standing and one lying."""
    P = {"cushion": []}
    R = Dm / 2
    for k, (loc, rx) in enumerate((((-0.14, 0.06, 0.0), 72), ((0.16, -0.10, 0.0), 0))):
        c = pc.sphere(f"rc{k}", R, (0, 0, 0), n * 6, (1, 1, t / (2 * R)))
        co = np.array([v.co[:] for v in c.data.vertices]); a = np.arctan2(co[:, 1], co[:, 0]); rr = np.hypot(co[:, 0], co[:, 1])
        u = np.clip(rr / R, 0, 1)                                     # pleats: inward dents, proportional to the thickness so they never cross
        co[:, 2] *= 1 - PLEAT * (0.5 + 0.5 * np.sin(n * a)) * np.clip(u / 0.15, 0, 1) * (1 - u ** 3)
        c.data.vertices.foreach_set("co", co.ravel()); c.data.update()
        tri = c.modifiers.new("tri", "TRIANGULATE"); pc.apply_mods(c)        # pleated quads are not planar
        for p in c.data.polygons: p.use_smooth = True
        objs = [c, _ring_tube(f"pipe{k}", R + 0.003, 0.0, 0.0045, n=96)]
        for sz in (-1, 1):
            objs.append(pc.sphere(f"btn{k}{sz}", 0.016, (0, 0, sz * (t / 2 - 0.004)), 16, (1, 1, 0.55)))
        if rx:
            _rot(objs, "x", rx); _move(objs, (loc[0], loc[1], R + 0.005))
        else:
            _move(objs, (loc[0], loc[1], t / 2))
        P["cushion"] += objs
    return P


def throw_fringed(W=0.50, D=0.36, n=3, t=0.02, fringe=0.07):
    """Folded wool-blend throw (130 x 170 cm, folded) with a knotted fringe hanging over the
    front edge."""
    P = {"fabric": []}
    rng = np.random.default_rng(15)
    z = 0.0
    for k in range(n):
        dx, dy = rng.uniform(-0.005, 0.005, 2)
        c, _ = pc.soft_box(f"fold{k}", (W - 0.004 * k, D - 0.003 * k, t), (dx, dy, z + t / 2), 0.009, 14, 0.003, 0.004, welts=False)
        P["fabric"].append(c); z += t * 0.92
    zt = z; nf = int(W / 0.009)
    for j in range(nf):
        x = -W / 2 + 0.01 + (W - 0.02) * j / (nf - 1)
        L = fringe * rng.uniform(0.9, 1.05); sw = rng.uniform(-0.004, 0.004)
        pts = [(x, -D / 2 + 0.006, zt - 0.006), (x + sw * 0.3, -D / 2 - 0.006, zt - 0.014), (x + sw, -D / 2 - 0.009, zt - 0.03), (x + sw * 1.4, -D / 2 - 0.008, zt - L)]
        P["fabric"].append(pc.tube(f"fr{j}", pts, [0.0022, 0.0022, 0.0018, 0.0014], 6))
    return P


# ================================================================ DECOR
def mirror_oval_beaded(W=0.80, H=1.10, frame=0.06):
    """Oval wall mirror: moulded aged-brass frame with an inner bead row and a small turned
    crest finial. Wall at +Y."""
    P = {"frame": [], "glass": []}
    zc = H / 2 - 0.02
    ell = affinity.scale(Point(0, 0).buffer(1.0, quad_segs=64), W / 2, (H - 0.04) / 2)
    ell = affinity.translate(ell, 0, zc)
    inner = ell.buffer(-frame)
    P["frame"].append(pc.extrude("frame", ell.difference(inner), 0.035, "XZ", 0.0, bevel=0.012))
    P["frame"].append(pc.extrude("lip", inner.buffer(0.006).difference(inner.buffer(-0.003)), 0.01, "XZ", -0.016, bevel=0.003))
    P["glass"].append(pc.extrude("glass", inner.buffer(0.004), 0.005, "XZ", 0.006, bevel=0.002))
    P["frame"].append(pc.extrude("back", inner.buffer(0.006), 0.006, "XZ", 0.012))
    ring = inner.buffer(0.016).exterior; Ln = ring.length; nb = int(Ln / 0.016)
    for k in range(nb):
        x, z = ring.interpolate(Ln * k / nb).coords[0]
        P["frame"].append(pc.sphere(f"bead{k}", 0.0055, (x, -0.02, z), 10))
    P["frame"].append(_turned("crest", [(0, 0), (0.02, 0), (0.026, 0.012), (0.014, 0.03), (0.018, 0.04), (0, 0.06)], 0, -0.004, 24))
    o = P["frame"][-1]; o.location = (0, 0, zc + (H - 0.04) / 2 - 0.006); pc.apply_tf(o)
    return P


def urn_campana(H=0.46, R=0.16):
    """Campana (bell) urn in marble on a square plinth, with aged-brass ring handles."""
    P = {"stone": [], "metal": []}
    P["stone"].append(pc.box("plinth", (0.17, 0.17, 0.05), (0, 0, 0.025), 0.004, 2))
    z0 = 0.05
    prof = [(0, z0), (0.06, z0), (0.065, z0 + 0.012), (0.04, z0 + 0.03), (0.034, z0 + 0.06), (0.05, z0 + 0.075), (0.11, z0 + 0.10), (0.13, z0 + 0.13),
            (0.115, z0 + 0.15), (0.13, z0 + 0.25), (R, z0 + 0.36), (R + 0.012, z0 + 0.375), (R + 0.012, z0 + 0.39), (R - 0.008, z0 + 0.39),
            (R - 0.008, z0 + 0.30), (0.10, z0 + 0.17), (0, z0 + 0.16)]
    P["stone"].append(pc.lathe("urn", prof, segs=96))
    for s in (-1, 1):
        rg = _ring_tube(f"ring{s}", 0.03, 0.0, 0.004, n=32)
        rg.rotation_euler = (0, math.radians(90), 0); rg.location = (s * 0.13, 0, z0 + 0.16); pc.apply_tf(rg); P["metal"].append(rg)
        m = pc.sphere(f"mask{s}", 0.013, (s * 0.118, 0, z0 + 0.19), 16, (0.6, 1, 1)); P["metal"].append(m)
    return P


def hurricanes(h1=0.42, h2=0.32, gap=0.20):
    """Pair of hurricane candle holders: turned aged-brass bases, clear glass chimneys,
    ivory pillar candles."""
    P = {"metal": [], "glass": [], "candle": []}
    for k, (h, x) in enumerate(((h1, -gap / 2), (h2, gap / 2))):
        s = h / 0.42; rb = 0.075 * s
        base = [(0, 0), (rb, 0), (rb + 0.004, 0.008), (rb * 0.7, 0.02 * s), (rb * 0.5, 0.05 * s), (rb * 0.6, 0.065 * s), (rb * 1.05, 0.075 * s), (rb * 1.05, 0.085 * s), (0, 0.085 * s)]
        P["metal"].append(_turned(f"base{k}", base, x, 0, 64))
        zb = 0.085 * s; rg = 0.068 * s; hg = h - zb
        outer = [(rg * 0.9, zb), (rg, zb + hg * 0.1), (rg * 1.08, zb + hg * 0.55), (rg * 0.95, zb + hg)]
        inner = [(rg * 0.95 - 0.003, zb + hg), (rg * 1.08 - 0.003, zb + hg * 0.55), (rg - 0.003, zb + hg * 0.1), (rg * 0.9 - 0.003, zb + 0.002)]
        g = pc.lathe(f"glass{k}", outer + inner + [outer[0]], segs=64); g.location = (x, 0, 0); pc.apply_tf(g); P["glass"].append(g)
        rc = 0.035 * s
        P["candle"].append(_turned(f"cdl{k}", [(0, zb), (rc, zb), (rc, zb + 0.12 * s), (rc * 0.9, zb + 0.125 * s), (0, zb + 0.12 * s)], x, 0, 48))
        P["candle"].append(pc.cyl(f"wick{k}", 0.0012, 0.01, (x, 0, zb + 0.12 * s - 0.002), 8, 0.0))
    return P


def books_stack(seed=5):
    """Three hardcover coffee-table books stacked slightly askew, with an aged-brass sphere on
    a small stand on top."""
    P = {"cover": [], "paper": [], "metal": []}
    rng = np.random.default_rng(seed)
    z = 0.0
    for k, (w, d, h) in enumerate(((0.34, 0.27, 0.035), (0.31, 0.25, 0.03), (0.28, 0.23, 0.026))):
        rot = rng.uniform(-6, 6); ox, oy = rng.uniform(-0.01, 0.01, 2)
        c = 0.0025
        objs = [pc.box(f"cb{k}", (w, d, c), (0, 0, z + c / 2), 0.0008), pc.box(f"ct{k}", (w, d, c), (0, 0, z + h - c / 2), 0.0008),
                pc.box(f"sp{k}", (c * 1.6, d, h), (-w / 2 + c * 0.8, 0, z + h / 2), 0.0012)]
        pg = pc.box(f"pg{k}", (w - 0.008, d - 0.008, h - 2 * c - 0.0004), (0.0, 0, z + h / 2), 0.0005)
        _rot(objs + [pg], "z", rot); _move(objs + [pg], (ox, oy, 0))
        P["cover"] += objs; P["paper"].append(pg); z += h
    P["metal"].append(_turned("stand", [(0, z), (0.028, z), (0.03, z + 0.006), (0.012, z + 0.02), (0.02, z + 0.03), (0, z + 0.03)], 0.03, 0.0, 32))
    P["metal"].append(pc.sphere("sphere", 0.05, (0.03, 0.0, z + 0.03 + 0.047), 48))
    return P


def orbs_stand():
    """Pair of polished marble spheres (120 and 90 mm) on turned aged-brass cup stands."""
    P = {"stone": [], "metal": []}
    for k, (r, x) in enumerate(((0.06, -0.07), (0.045, 0.08))):
        P["metal"].append(_turned(f"stand{k}", [(0, 0), (r * 0.7, 0), (r * 0.72, 0.006), (r * 0.3, 0.02), (r * 0.25, 0.04), (r * 0.6, 0.05), (0, 0.05)], x, 0, 48))
        P["stone"].append(pc.sphere(f"orb{k}", r, (x, 0, 0.05 + r * 0.92), 64))
    return P


def tray_marble(W=0.50, D=0.30, H=0.04):
    """Rectangular marble tray with a carved well and aged-brass loop handles."""
    P = {"stone": [], "metal": []}
    out = _soft(sbox(-W / 2, -D / 2, W / 2, D / 2), 0.02)
    P["stone"].append(_ext("rim", out.difference(out.buffer(-0.018)), 0.0, H, 0.003))
    P["stone"].append(_ext("floor", out.buffer(-0.017), 0.0, 0.014, 0.0))
    for s in (-1, 1):
        pts = [(s * (W / 2 - 0.002), -0.05, H - 0.012), (s * (W / 2 + 0.024), -0.045, H - 0.004), (s * (W / 2 + 0.024), 0.045, H - 0.004), (s * (W / 2 - 0.002), 0.05, H - 0.012)]
        P["metal"].append(pc.tube(f"h{s}", pts, [0.005] * 4, 12))
        for y in (-0.05, 0.05):
            P["metal"].append(pc.sphere(f"r{s}{y}", 0.008, (s * (W / 2 + 0.001), y, H - 0.012), 12, (0.5, 1, 1)))
    return P


# ================================================================ ARCHITECTURAL
def fireplace_surround(W=1.60, H=1.20, D=0.30, ow=0.92, oh=0.72, hearth=0.04):
    """Marble fireplace surround: fluted pilaster jambs on plinths, plain frieze with a raised
    centre tablet, moulded mantel shelf, hearth slab; a black electric firebox with a smoked
    glass front fills the opening. Wall at +Y."""
    P = {"stone": [], "firebox": [], "glass": []}
    yw = D / 2; pw = (W - ow) / 2 - 0.02
    P["stone"].append(pc.box("hearth", (W + 0.10, D + 0.12, hearth), (0, yw - (D + 0.12) / 2, hearth / 2), 0.004, 2))
    z0 = hearth; zf = z0 + oh + 0.03; zs = H - 0.07
    dj = 0.16
    for s in (-1, 1):
        x = s * (ow / 2 + pw / 2 + 0.02)
        P["stone"].append(pc.box(f"plinth{s}", (pw + 0.03, dj + 0.03, 0.14), (x, yw - (dj + 0.03) / 2, z0 + 0.07), 0.004, 2))
        P["stone"].append(pc.box(f"jamb{s}", (pw, dj - 0.02, zf - z0 - 0.14), (x, yw - dj / 2 + 0.01, z0 + 0.14 + (zf - z0 - 0.14) / 2), 0.003))
        fl = pc.extrude(f"fl{s}", _fluted_strip(pw - 0.05, 0.02, 5), zf - z0 - 0.26, "XY", 0.0)
        fl.location = (x, yw - dj + 0.0005, z0 + 0.14 + (zf - z0 - 0.14) / 2); pc.apply_tf(fl); P["stone"].append(fl)
        P["stone"].append(pc.box(f"cap{s}", (pw + 0.03, dj + 0.03, 0.04), (x, yw - (dj + 0.03) / 2, zf - 0.02), 0.004, 2))
    P["stone"].append(pc.box("frieze", (W - 0.02, dj - 0.01, zs - zf), (0, yw - (dj - 0.01) / 2, zf + (zs - zf) / 2), 0.003))
    P["stone"].append(pc.box("tablet", (0.40, 0.012, zs - zf - 0.06), (0, yw - dj + 0.004, zf + (zs - zf) / 2), 0.003))
    P["stone"].append(pc.box("bed", (W + 0.02, dj + 0.03, 0.025), (0, yw - (dj + 0.03) / 2, zs + 0.0125), 0.006, 3))
    P["stone"].append(pc.box("shelf", (W + 0.10, D, 0.045), (0, yw - D / 2, H - 0.0225), 0.006, 3))
    P["firebox"].append(pc.box("box", (ow + 0.02, dj - 0.02, oh + 0.02), (0, yw - (dj - 0.02) / 2 + 0.0, z0 + oh / 2 + 0.01), 0.002))
    P["glass"].append(pc.box("glassf", (ow - 0.02, 0.006, oh - 0.03), (0, yw - dj + 0.016, z0 + oh / 2 + 0.01), 0.0))
    return P


def pilaster_fluted(W=0.30, H=2.80, proj=0.05):
    """Wall pilaster: moulded base, fluted shaft, and a simple moulded capital, in primed MDF
    for painting. Wall at +Y; floor to ceiling."""
    P = {"panel": []}
    yw = proj / 2 + 0.03
    P["panel"].append(pc.box("plinth", (W + 0.04, proj + 0.03, 0.16), (0, yw - (proj + 0.03) / 2, 0.08), 0.003))
    P["panel"].append(pc.box("torus", (W + 0.03, proj + 0.022, 0.03), (0, yw - (proj + 0.022) / 2, 0.175), 0.012, 4))
    P["panel"].append(pc.box("fillet", (W + 0.01, proj + 0.01, 0.015), (0, yw - (proj + 0.01) / 2, 0.1975), 0.003))
    zc = H - 0.24
    shaft = sbox(-W / 2, -proj, W / 2, 0).difference(unary_union([Point(-W / 2 + 0.03 + (W - 0.06) * (k + 0.5) / 5, -proj).buffer(0.016, quad_segs=8) for k in range(5)]))
    sh = pc.extrude("shaft", shaft, zc - 0.205, "XY", 0.0)
    sh.location = (0, yw, 0.205 + (zc - 0.205) / 2); pc.apply_tf(sh); P["panel"].append(sh)
    z = zc
    for k, (w, d, h) in enumerate(((W + 0.01, proj + 0.01, 0.02), (W + 0.03, proj + 0.02, 0.03), (W + 0.05, proj + 0.03, 0.05), (W + 0.07, proj + 0.04, 0.05), (W + 0.08, proj + 0.045, 0.09))):
        P["panel"].append(pc.box(f"cap{k}", (w, d, h), (0, yw - d / 2, z + h / 2), 0.004 if k % 2 else 0.008, 3)); z += h
    return P


def wall_arch_moulding(W=1.20, H=2.40, mw=0.06, md=0.025):
    """Applied arched wall panel moulding: a moulded arch frame with an inner bead, a keystone
    and two impost blocks, for paint-finish feature walls. Wall at +Y."""
    P = {"panel": []}
    yw = 0.0
    z0 = 0.15; spring = H - W / 2 - 0.05
    outer = pc.arch(-W / 2, W / 2, spring - z0)
    inner = pc.arch(-W / 2 + mw, W / 2 - mw, spring - z0)
    ring = outer.difference(inner).difference(sbox(-W, -1.0, W, 0.0))
    f = pc.extrude("frame", ring, md, "XZ", 0.0, bevel=0.008); f.location = (0, yw - md / 2, z0); pc.apply_tf(f); P["panel"].append(f)
    ib = pc.arch(-W / 2 + mw + 0.012, W / 2 - mw - 0.012, spring - z0).difference(pc.arch(-W / 2 + mw + 0.024, W / 2 - mw - 0.024, spring - z0)).difference(sbox(-W, -1.0, W, 0.0))
    b = pc.extrude("bead", ib, 0.012, "XZ", 0.0, bevel=0.004); b.location = (0, yw - 0.006, z0); pc.apply_tf(b); P["panel"].append(b)
    ztop = z0 + spring - z0 + W / 2
    key = Polygon([(-0.05, -0.02), (0.05, -0.02), (0.065, 0.11), (-0.065, 0.11)])
    k = pc.extrude("key", key, md + 0.012, "XZ", 0.0, bevel=0.004); k.location = (0, yw - (md + 0.012) / 2, ztop - 0.07); pc.apply_tf(k); P["panel"].append(k)
    for s in (-1, 1):
        P["panel"].append(pc.box(f"impost{s}", (mw + 0.03, md + 0.01, 0.05), (s * (W / 2 - mw / 2), yw - (md + 0.01) / 2, spring - 0.025), 0.004, 2))
    return P
