"""Procedural Modern Arabic pieces (batch 02, living room). Every function returns
{slot: [objects]} in metres, Z up, front -Y; build_item.py assigns materials and normalises.
Designs are original to this library; proportions follow typical Saudi retail products."""
import bpy, bmesh, math
import numpy as np
from mathutils import Vector
from shapely.geometry import Polygon, Point, box as sbox
from shapely.ops import unary_union
from shapely import affinity
import proc_common as pc


# ================================================================ FURNITURE
def majlis(W=2.40, D=0.80, plinth_h=0.10, seat_t=0.20, back_t=0.17, back_h=0.44, n_back=3):
    """Floor majlis seating unit: recessed walnut plinth, long welted seat mattress,
    upright back cushions leaning on the wall (back at +Y)."""
    P = {"base": [], "fabric": [], "cushion": []}
    P["base"].append(pc.box("plinth", (W - 0.06, D - 0.06, 0.03), (0, 0, 0.015), 0.002))
    P["base"].append(pc.box("plinth_top", (W, D, plinth_h - 0.03), (0, 0, 0.03 + (plinth_h - 0.03) / 2), 0.004, 3))
    c, ws = pc.soft_box("seat", (W - 0.004, D - 0.004, seat_t), (0, 0, plinth_h + seat_t / 2), 0.03, 8, 0.014, 0.008)
    P["fabric"] += [c] + ws
    bw = (W - 0.01) / n_back
    for i in range(n_back):
        x = -W / 2 + bw * (i + 0.5)
        c, ws = pc.soft_box(f"back{i}", (bw - 0.008, back_t, back_h), (0, 0, back_h / 2), 0.03, 7, 0.028, 0.007)
        for o in [c] + ws:
            o.rotation_euler = (math.radians(-6), 0, 0)
            o.location = (x, D / 2 - back_t / 2 - 0.012, plinth_h + seat_t - 0.03)
            pc.apply_tf(o)
        P["cushion"] += [c] + ws
    return P


def sofa_plinth(W=2.60, D=0.98, H=0.74, seats=3, seat_h=0.42):
    """Low modern Arabic sofa: the straight-sofa upholstery on a recessed walnut plinth."""
    import sofa_straight
    leg_h = 0.10
    P = sofa_straight.build(W=W, D=D, H=H, seats=seats, seat_h=seat_h, arm_w=0.15, arm_h=0.56, leg_h=leg_h)
    for o in P.pop("legs"): bpy.data.objects.remove(o, do_unlink=True)
    P["base"] = [pc.box("plinth", (W - 0.08, D - 0.08, leg_h + 0.01), (0, 0, (leg_h + 0.01) / 2), 0.004, 3)]
    return P


def pouf_round(R=0.275, H=0.40, gores=8):
    """Round leather pouf: crowned top, gently swollen sides, 8 stitched vertical gores,
    welt piping on the top and bottom seams."""
    P = {"leather": []}
    e = 0.03                                            # edge radius
    zs = [0.0, 0.004, 0.008]
    prof = [(0, 0.0)]
    for t in np.linspace(0, 1, 7)[1:]:                  # bottom face to bottom edge
        prof.append((R - e + e * math.sin(t * math.pi / 2), e - e * math.cos(t * math.pi / 2)))
    for z in np.linspace(e, H - e, 22)[1:-1]: prof.append((R, z))
    for t in np.linspace(0, 1, 7):
        prof.append((R - e + e * math.cos(t * math.pi / 2), H - e + e * math.sin(t * math.pi / 2)))
    for r in np.linspace(R - e, 0, 12)[1:]: prof.append((r, H))
    o = pc.lathe("pouf", prof, segs=96)
    co = np.array([v.co[:] for v in o.data.vertices])
    rho = np.hypot(co[:, 0], co[:, 1]); ang = np.arctan2(co[:, 1], co[:, 0])
    t = np.clip(co[:, 2] / H, 0, 1)
    side = 0.014 * np.sin(np.pi * t) * (rho > R - e)
    crown = 0.022 * np.clip(1 - (rho / R) ** 2, 0, 1) * (co[:, 2] > H - 0.001)
    seam = np.abs(((ang / (2 * np.pi / gores)) + 0.5) % 1 - 0.5) * (2 * np.pi / gores) * rho
    groove = 0.0025 * np.exp(-(seam / 0.004) ** 2) * (rho > R - e) * np.sin(np.pi * t)
    k = np.where(rho > 1e-6, (rho + side - groove) / np.maximum(rho, 1e-6), 1)
    co[:, 0] *= k; co[:, 1] *= k; co[:, 2] += crown
    o.data.vertices.foreach_set("co", co.ravel()); o.data.update()
    P["leather"].append(o)
    from sofa_straight import _welt
    for zl in (0.012, H - 0.012):
        w = _welt(f"welt{zl:.3f}", o, zl, radius=0.004); P["leather"].append(w)
    return P


def tray_table(D_tray=0.70, H=0.50, stand=0.48):
    """Moroccan-style tray table: engraved brass tray with raised rim on a walnut stand
    whose four aprons carry pointed (ogee) arch cut-outs."""
    P = {"metal": [], "frame": []}
    R = D_tray / 2; th = 0.0025; zt = H - 0.032
    prof = [(0, zt)]
    prof += [(R - 0.02, zt), (R - 0.006, zt + 0.010), (R, zt + 0.030), (R - 0.0025, zt + 0.031),
             (R - 0.0085, zt + 0.012), (R - 0.022, zt + th)]
    # engraved concentric rings on the tray face
    rr = np.linspace(R - 0.03, 0.02, 34)
    for i, r in enumerate(rr):
        prof.append((r, zt + th - (0.0006 if i % 3 == 1 else 0.0)))
    prof.append((0, zt + th))
    P["metal"].append(pc.lathe("tray", prof, segs=128))
    s = stand / 2; leg = 0.034; ap_h = 0.11; ap_t = 0.018; top = zt
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["frame"].append(pc.box(f"leg{sx}{sy}", (leg, leg, top), (sx * (s - leg / 2), sy * (s - leg / 2), top / 2), 0.003))
    # apron with ogee arch cut-out (u along the side, v up)
    L = stand - 2 * leg + 0.004
    def apron_shape():
        body = sbox(-L / 2, 0, L / 2, ap_h)
        w = L * 0.70; ha = ap_h - 0.032
        ell = affinity.scale(Point(0, 0).buffer(1.0, quad_segs=32), w / 2, ha)        # shallow elliptical arch
        cut = ell.intersection(sbox(-w, -0.01, w, ha + 0.01))
        for sx in (-1, 1):                                                              # side scallops
            cut = cut.union(Point(sx * (w / 2 + 0.018), 0).buffer(0.016, quad_segs=12))
        return body.difference(cut)
    for k, (plane, off, sgn) in enumerate((("XZ", -s + ap_t / 2 + 0.006, 1), ("XZ", s - ap_t / 2 - 0.006, 1),
                                           ("YZ", -s + ap_t / 2 + 0.006, 1), ("YZ", s - ap_t / 2 - 0.006, 1))):
        o = pc.extrude(f"apron{k}", apron_shape(), ap_t, plane, off)
        o.location.z += top - ap_h; pc.apply_tf(o)
        P["frame"].append(o)
    # lower stretchers
    for sy in (-1, 1):
        P["frame"].append(pc.box(f"str{sy}", (stand - 2 * leg, 0.02, 0.025), (0, sy * (s - leg / 2), 0.09), 0.002))
    P["frame"].append(pc.box("strx", (0.02, stand - 2 * leg, 0.025), (0, 0, 0.09), 0.002))
    return P


def screen3(pw=0.50, H=1.80, t=0.026, fold_deg=30):
    """Three-panel folding mashrabiya screen: framed panels with a round-headed lattice
    window, brass hinges. Outer panels fold back (+Y) by fold_deg."""
    P = {"panel": [], "metal": []}
    frame = 0.055
    inner = pc.arch(-pw / 2 + frame, pw / 2 - frame, H - frame - (pw / 2 - frame), True).intersection(
        sbox(-pw, 0.11, pw, H - frame))
    outer = sbox(-pw / 2, 0, pw / 2, H)
    holes = pc.lattice_holes(inner, 0.086, 0.011, 0.0, 0.11)
    shape = outer.difference(holes)
    a = math.radians(fold_deg)
    hx = pw / 2
    for k, sgn in enumerate((-1, 0, 1)):
        o = pc.extrude(f"panel{k}", shape, t, "XZ", 0.0, bevel=0.0012)
        if sgn:
            o.location.x = sgn * pw / 2; pc.apply_tf(o)              # hinge edge at x=0
            o.rotation_euler.z = sgn * a; pc.apply_tf(o)             # fold towards +Y
            o.location.x = sgn * hx; pc.apply_tf(o)
        P["panel"].append(o)
        for z in (0.22, H - 0.22):
            if sgn:
                P["metal"].append(pc.cyl(f"hinge{k}{z:.2f}", 0.0055, 0.07, (sgn * hx, t / 2 + 0.002, z - 0.035), 16, 0.0008))
    return P


def lattice_side_table(S=0.45, H=0.50, top_t=0.03):
    """Cube side table: four walnut mashrabiya side panels, travertine top slab."""
    P = {"body": [], "top": []}
    t = 0.018; ph = H - top_t
    for k, (plane, off) in enumerate((("XZ", -S / 2 + t / 2), ("XZ", S / 2 - t / 2))):
        P["body"].append(pc.lattice_panel(f"side{k}", S, ph, t, 0.075, 0.009, 0.035, plane=plane, offset=off))
    for k, (plane, off) in enumerate((("YZ", -S / 2 + t / 2), ("YZ", S / 2 - t / 2))):
        P["body"].append(pc.lattice_panel(f"end{k}", S - 2 * t - 0.002, ph, t, 0.075, 0.009, 0.035, plane=plane, offset=off))
    P["body"].append(pc.box("shelf", (S - 2 * t - 0.004, S - 2 * t - 0.004, 0.016), (0, 0, 0.06), 0.002))
    P["top"].append(pc.box("slab", (S + 0.01, S + 0.01, top_t), (0, 0, ph + top_t / 2), 0.004, 3))
    return P


def console_arch(W=1.40, D=0.38, H=0.80, top_t=0.03):
    """Console: walnut end panels with round-arch openings, scalloped front apron,
    lower shelf, travertine top."""
    P = {"body": [], "top": []}
    et = 0.045; ph = H - top_t
    end = sbox(-D / 2, 0, D / 2, ph).difference(pc.arch(-D / 2 + 0.07, D / 2 - 0.07, ph - 0.23, True))
    for sx in (-1, 1):
        P["body"].append(pc.extrude(f"end{sx}", end, et, "YZ", sx * (W / 2 - 0.03 - et / 2)))
    L = W - 0.06 - 2 * et
    ap = sbox(-L / 2, 0, L / 2, 0.11)
    for i in range(5):
        cx = -L / 2 + L * (i + 0.5) / 5
        ap = ap.difference(Point(cx, 0.0).buffer(L / 5 * 0.42, quad_segs=24))
    o = pc.extrude("apron", ap, 0.022, "XZ", -D / 2 + 0.03); o.location.z += ph - 0.11; pc.apply_tf(o)
    P["body"].append(o)
    o = pc.extrude("apron_b", sbox(-L / 2, 0, L / 2, 0.08), 0.02, "XZ", D / 2 - 0.03); o.location.z += ph - 0.08; pc.apply_tf(o)
    P["body"].append(o)
    P["body"].append(pc.box("shelf", (L + 0.004, D - 0.08, 0.025), (0, 0, 0.16), 0.002))
    P["top"].append(pc.box("slab", (W, D, top_t), (0, 0, ph + top_t / 2), 0.004, 3))
    return P


def bookcase_arch(W=0.90, D=0.35, H=2.00, t=0.028, shelves=(0.42, 0.78, 1.14, 1.50)):
    """Round-headed arched bookcase: one continuous walnut arch carcass, four shelves,
    plinth, lime-plaster back panel."""
    P = {"body": [], "panel": []}
    spring = H - W / 2
    outer = pc.arch(-W / 2, W / 2, spring)
    inner = pc.arch(-W / 2 + t, W / 2 - t, spring).intersection(sbox(-W, 0.085, W, H * 2))
    P["body"].append(pc.extrude("carcass", outer.difference(inner), D, "XZ", 0.0, bevel=0.0015))
    back = pc.arch(-W / 2 + t, W / 2 - t, spring).intersection(sbox(-W, 0.085, W, H * 2))
    P["panel"].append(pc.extrude("back", back, 0.012, "XZ", D / 2 - 0.006 - 0.002))
    for z in shelves:
        P["body"].append(pc.box(f"shelf{z}", (W - 2 * t - 0.002, D - 0.02, 0.025), (0, -0.01, z), 0.0015))
    return P


def tv_lattice(W=2.20, D=0.45, H=0.52, plinth=0.08):
    """Low TV unit: walnut carcass on recessed plinth; two mashrabiya lattice doors,
    two centre drawers, aged-brass bar pulls."""
    P = {"body": [], "door": [], "drawer": [], "handle": []}
    t = 0.022; ch = H - plinth
    P["body"].append(pc.box("plinth", (W - 0.08, D - 0.06, plinth), (0, 0.01, plinth / 2), 0.002))
    P["body"].append(pc.box("top", (W, D, t), (0, 0, H - t / 2), 0.003, 3))
    P["body"].append(pc.box("bottom", (W, D, t), (0, 0, plinth + t / 2), 0.002))
    for sx in (-1, 1):
        P["body"].append(pc.box(f"side{sx}", (t, D, ch - 2 * t), (sx * (W / 2 - t / 2), 0, plinth + ch / 2), 0.002))
    P["body"].append(pc.box("back", (W - 2 * t, 0.012, ch - 2 * t), (0, D / 2 - 0.006, plinth + ch / 2), 0.001))
    cw = 0.70
    for sx in (-1, 1):
        P["body"].append(pc.box(f"div{sx}", (t, D - 0.03, ch - 2 * t), (sx * cw / 2, 0.015, plinth + ch / 2), 0.002))
    dw = (W - 2 * t - cw - t) / 2 - 0.006; dh = ch - 2 * t - 0.006; y = -D / 2 + 0.011
    for sx in (-1, 1):
        cx = sx * (cw / 2 + t / 2 + (dw + 0.006) / 2)
        o = pc.lattice_panel(f"door{sx}", dw, dh, 0.02, 0.078, 0.009, 0.045, plane="XZ", offset=y)
        o.location = (cx, 0, plinth + t + 0.003); pc.apply_tf(o)
        P["door"].append(o)
        P["handle"].append(pc.box(f"pull{sx}", (0.012, 0.014, 0.16), (cx - sx * (dw / 2 - 0.05), y - 0.017, plinth + ch / 2), 0.004, 3))
        for z in (0.06, dh - 0.06):
            P["handle"].append(pc.box(f"post{sx}{z:.2f}", (0.006, 0.012, 0.006), (cx - sx * (dw / 2 - 0.05), y - 0.008, plinth + t + 0.003 + dh / 2 + (z - dh / 2) * 0.55), 0.001))
    gh = (dh - 0.004) / 2
    for k in range(2):
        z = plinth + t + 0.003 + k * (gh + 0.004)
        P["drawer"].append(pc.box(f"drawer{k}", (cw - t - 0.006, 0.02, gh), (0, y, z + gh / 2), 0.002))
        P["handle"].append(pc.box(f"dpull{k}", (0.18, 0.014, 0.012), (0, y - 0.017, z + gh / 2), 0.004, 3))
        for sx in (-1, 1):
            P["handle"].append(pc.box(f"dpost{k}{sx}", (0.006, 0.012, 0.006), (sx * 0.07, y - 0.008, z + gh / 2), 0.001))
    return P


def coffee_octagon(A=1.10, H=0.38, top_t=0.035, drum=0.68):
    """Octagonal coffee table: travertine octagon top with chamfered edge on a square walnut
    drum base whose four sides carry round-arch openings."""
    P = {"top": [], "base": []}
    r = A / 2 / math.cos(math.pi / 8)                    # circumradius from across-flats
    prof = [(0, H - top_t), (r - 0.006, H - top_t), (r, H - top_t + 0.006), (r, H - 0.008), (r - 0.008, H), (0, H)]
    P["top"].append(pc.lathe("top", prof, segs=8, rot_deg=22.5, smooth_angle=20))
    t = 0.04; bh = H - top_t
    side = sbox(-drum / 2, 0, drum / 2, bh).difference(pc.arch(-0.17, 0.17, bh - 0.27, True))
    for k, (plane, off) in enumerate((("XZ", -drum / 2 + t / 2), ("XZ", drum / 2 - t / 2))):
        P["base"].append(pc.extrude(f"side{k}", side, t, plane, off))
    side2 = sbox(-drum / 2 + t, 0, drum / 2 - t, bh).difference(pc.arch(-0.17, 0.17, bh - 0.27, True))
    for k, (plane, off) in enumerate((("YZ", -drum / 2 + t / 2), ("YZ", drum / 2 - t / 2))):
        P["base"].append(pc.extrude(f"end{k}", side2, t, plane, off))
    return P


# ================================================================ LIGHTING
def _pierced_sheet(w, h, cell):
    outer = sbox(-w / 2, 0, w / 2, h)
    inner = sbox(-w / 2 + 0.008, 0.012, w / 2 - 0.008, h - 0.012)
    return outer.difference(pc.lattice_holes(inner, cell, 0.0045, 0.0, 0.012))


def pendant_lantern(Ra=0.13, body_h=0.32, drop=0.55):
    """Pierced aged-brass octagonal lantern pendant: eight pierced star-lattice panels,
    corner posts, octagonal roof and base with finials, rod and ceiling canopy; warm bulb."""
    P = {"metal": [], "bulb": []}
    z0 = 0.075
    w = 2 * Ra * math.tan(math.pi / 8)
    sheet = _pierced_sheet(w, body_h, 0.042)
    for k in range(8):
        phi = k * math.pi / 4
        o = pc.extrude(f"pan{k}", sheet, 0.0018, "XZ", 0.0)
        o.rotation_euler.z = phi + math.pi / 2; o.location = (Ra * math.cos(phi), Ra * math.sin(phi), z0)
        pc.apply_tf(o); P["metal"].append(o)
    rc = Ra / math.cos(math.pi / 8)
    for k in range(8):
        phi = k * math.pi / 4 + math.pi / 8
        P["metal"].append(pc.cyl(f"post{k}", 0.0055, body_h + 0.01, (rc * math.cos(phi), rc * math.sin(phi), z0 - 0.005), 12, 0.0))
    base = [(0, 0.0), (0.012, 0.0), (0.018, 0.02), (0.03, 0.04), (rc * 0.7, z0 - 0.012), (rc + 0.012, z0 - 0.004),
            (rc + 0.012, z0 + 0.004), (0, z0 + 0.004)]
    P["metal"].append(pc.lathe("base", base, segs=8, rot_deg=22.5, smooth_angle=25))
    zt = z0 + body_h
    roof = [(0, zt - 0.004), (rc + 0.014, zt - 0.004), (rc + 0.014, zt + 0.006), (rc * 0.55, zt + 0.09),
            (0.03, zt + 0.12), (0.02, zt + 0.13), (0, zt + 0.13)]
    P["metal"].append(pc.lathe("roof", roof, segs=8, rot_deg=22.5, smooth_angle=25))
    fin = [(0, zt + 0.128), (0.012, zt + 0.13), (0.022, zt + 0.145), (0.012, zt + 0.165), (0.006, zt + 0.175), (0, zt + 0.18)]
    P["metal"].append(pc.lathe("finial", fin, segs=24))
    P["metal"].append(pc.cyl("rod", 0.006, drop, (0, 0, zt + 0.175), 16, 0.0))
    ztop = zt + 0.175 + drop
    can = [(0, ztop - 0.03), (0.02, ztop - 0.03), (0.06, ztop - 0.008), (0.06, ztop), (0, ztop)]
    P["metal"].append(pc.lathe("canopy", can, segs=48))
    P["metal"].append(pc.cyl("holder", 0.016, 0.05, (0, 0, zt - 0.06), 24, 0.001))
    bulb = [(0, zt - 0.17)] + [(0.032 * math.sin(a), zt - 0.135 - 0.033 * math.cos(a)) for a in np.linspace(0.15, math.pi - 0.4, 12)] + [(0.013, zt - 0.06), (0, zt - 0.06)]
    P["bulb"].append(pc.lathe("bulb", bulb, segs=32))
    return P


def floor_lantern(S=0.32, H=1.40):
    """Floor lantern: walnut frame with mashrabiya panels on four sides over a linen
    diffuser; stepped base and crown."""
    P = {"frame": [], "shade": []}
    post = 0.032; z0 = 0.20; z1 = H - 0.20
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["frame"].append(pc.box(f"post{sx}{sy}", (post, post, H - 0.06), (sx * (S / 2 - post / 2), sy * (S / 2 - post / 2), 0.04 + (H - 0.06) / 2), 0.002))
    P["frame"].append(pc.box("base", (S + 0.02, S + 0.02, 0.04), (0, 0, 0.02), 0.003, 3))
    P["frame"].append(pc.box("base2", (S - 0.02, S - 0.02, 0.025), (0, 0, z0 - 0.0125), 0.002))
    P["frame"].append(pc.box("crown", (S + 0.03, S + 0.03, 0.035), (0, 0, H - 0.04), 0.003, 3))
    P["frame"].append(pc.box("crown2", (S - 0.04, S - 0.04, 0.025), (0, 0, H - 0.01), 0.003, 3))
    P["frame"].append(pc.box("ring", (S, S, 0.03), (0, 0, z1 + 0.015), 0.002))
    pw = S - 2 * post + 0.004; ph = z1 - z0; t = 0.008
    for k, (plane, off) in enumerate((("XZ", -S / 2 + 0.012), ("XZ", S / 2 - 0.012), ("YZ", -S / 2 + 0.012), ("YZ", S / 2 - 0.012))):
        o = pc.lattice_panel(f"lat{k}", pw, ph, t, 0.064, 0.007, 0.014, plane=plane, offset=off)
        o.location.z += z0; pc.apply_tf(o); P["frame"].append(o)
    rr = S / 2 - post - 0.02
    shade = [(rr, z0 + 0.01), (rr, z1 - 0.01), (rr - 0.002, z1 - 0.01), (rr - 0.002, z0 + 0.01), (rr, z0 + 0.01)]
    P["shade"].append(pc.lathe("diffuser", shade, segs=64))
    return P


def table_lamp(H=0.66, shade_d=0.40, shade_h=0.27):
    """Table lamp: white glazed ceramic gourd base, aged-brass neck and finial, linen drum
    shade; warm bulb inside."""
    P = {"base": [], "metal": [], "shade": [], "bulb": []}
    body = [(0, 0), (0.07, 0), (0.075, 0.006), (0.09, 0.03), (0.115, 0.09), (0.122, 0.13), (0.115, 0.18),
            (0.085, 0.235), (0.05, 0.27), (0.034, 0.30), (0.032, 0.32), (0.034, 0.335), (0, 0.335)]
    P["base"].append(pc.lathe("gourd", body, segs=96))
    neck = [(0, 0.333), (0.026, 0.333), (0.026, 0.345), (0.012, 0.355), (0.009, 0.40), (0.013, 0.405), (0.013, 0.44), (0, 0.44)]
    P["metal"].append(pc.lathe("neck", neck, segs=48))
    zs0 = H - shade_h - 0.012; R = shade_d / 2
    sh = [(R, zs0), (R, zs0 + shade_h), (R - 0.0025, zs0 + shade_h), (R - 0.0025, zs0), (R, zs0)]
    P["shade"].append(pc.lathe("shade", sh, segs=96))
    for z in (zs0 + 0.004, zs0 + shade_h - 0.004):          # shade rings + spider
        P["metal"].append(pc.lathe(f"ring{z:.3f}", [(R - 0.0028, z - 0.002), (R - 0.0028, z + 0.002), (R - 0.0045, z + 0.002), (R - 0.0045, z - 0.002), (R - 0.0028, z - 0.002)], segs=96))
    for k in range(3):
        a = k * 2 * math.pi / 3
        P["metal"].append(pc.tube(f"spider{k}", [(0, 0, zs0 + shade_h - 0.004), ((R - 0.004) * math.cos(a), (R - 0.004) * math.sin(a), zs0 + shade_h - 0.004)], [0.0018, 0.0018], 8))
    P["metal"].append(pc.cyl("harp", 0.004, zs0 + shade_h - 0.44, (0, 0, 0.44), 12, 0.0))
    P["metal"].append(pc.lathe("finial", [(0, H - 0.012), (0.01, H - 0.012), (0.014, H - 0.004), (0.008, H), (0, H)], segs=24))
    P["metal"].append(pc.cyl("socket", 0.017, 0.045, (0, 0, 0.44), 24, 0.001))
    bulb = [(0, 0.488), (0.012, 0.49), (0.028, 0.51), (0.031, 0.53), (0.026, 0.55), (0.014, 0.56), (0.012, 0.582), (0, 0.582)]
    P["bulb"].append(pc.lathe("bulb", bulb, segs=32))
    return P


def wall_sconce(H=0.42, W=0.16, proj=0.15):
    """Wall sconce: aged-brass round-arch backplate, curved arm, opal glass cylinder.
    Wall side at +Y."""
    P = {"metal": [], "glass": []}
    plate = pc.arch(-W / 2, W / 2, H - W / 2)
    rim = plate.difference(pc.arch(-W / 2 + 0.012, W / 2 - 0.012, H - W / 2).intersection(sbox(-1, 0.012, 1, 2)))
    o = pc.extrude("plate", plate, 0.008, "XZ", proj / 2 - 0.004, bevel=0.0012); P["metal"].append(o)
    o = pc.extrude("rim", rim, 0.004, "XZ", proj / 2 - 0.010, bevel=0.0008); P["metal"].append(o)
    yb = proj / 2 - 0.012; yc = -proj / 2 + 0.045; zc = H * 0.46
    pts = [(0, yb, zc - 0.03)] + [(0, yb - (yb - yc) * math.sin(a), zc - 0.03 - 0.035 * math.sin(a) + 0.02 * (1 - math.cos(a))) for a in np.linspace(0.1, math.pi / 2, 10)]
    P["metal"].append(pc.tube("arm", pts, [0.007] * len(pts), 16))
    cup = [(0, zc - 0.06), (0.03, zc - 0.06), (0.042, zc - 0.045), (0.044, zc - 0.035), (0.04, zc - 0.035), (0, zc - 0.04)]
    o = pc.lathe("cup", cup, segs=48); o.location = (0, yc, 0); pc.apply_tf(o); P["metal"].append(o)
    gl = [(0.038, zc - 0.036), (0.038, zc + 0.15), (0.0345, zc + 0.15), (0.0345, zc - 0.036), (0.038, zc - 0.036)]
    o = pc.lathe("glass", gl, segs=64); o.location = (0, yc, 0); pc.apply_tf(o); P["glass"].append(o)
    return P


# ================================================================ TEXTILES
def rug(W=2.0, L=3.0, t=0.009, fringe=0.07, seed=3):
    """Flat-weave rug in the positive quadrant (x 0..W, y 0..L) so the non-tiling rug
    texture maps 1:1 through uv_world; knotted warp fringes on both short ends."""
    P = {"fabric": [], "fill": []}
    o = pc.box("rug", (W, L, t), (W / 2, L / 2, t / 2), 0.003, 2)
    P["fabric"].append(o)
    rng = np.random.default_rng(seed)
    n = int(W / 0.014)
    for end in (0, 1):
        for i in range(n):
            x = 0.012 + (W - 0.024) * i / (n - 1)
            y0 = 0.0 if end == 0 else L
            d = -1 if end == 0 else 1
            ln = fringe * (0.9 + 0.2 * rng.random())
            sway = rng.normal(0, 0.006)
            pts = [(x, y0 - d * 0.004, 0.0028), (x + sway * 0.3, y0 + d * ln * 0.35, 0.0022),
                   (x + sway * 0.7, y0 + d * ln * 0.7, 0.0017), (x + sway, y0 + d * ln, 0.0015)]
            P["fill"].append(pc.tube(f"fr{end}_{i}", pts, [0.0017, 0.0015, 0.0014, 0.0011], 6))
    return P


def floor_cushion(S=0.60, T=0.16):
    """Square floor cushion (tarraha style): welted, crowned, centre-tufted with a covered
    button on both faces."""
    P = {"fabric": []}
    c, ws = pc.soft_box("cushion", (S, S, T - 0.02), (0, 0, T / 2), 0.035, 10, 0.03, 0.012, welts=True, welt_r=0.005)
    co = np.array([v.co[:] for v in c.data.vertices]); zc = co[:, 2].mean()
    r2 = co[:, 0] ** 2 + co[:, 1] ** 2
    dent = 0.03 * np.exp(-r2 / (2 * 0.06 ** 2))
    co[:, 2] -= np.sign(co[:, 2] - zc) * dent
    c.data.vertices.foreach_set("co", co.ravel()); c.data.update()
    P["fabric"] += [c] + ws
    zt, zb = co[:, 2].max(), co[:, 2].min()
    for z, s in ((zt - 0.0255, 1), (zb + 0.0255, -1)):
        P["fabric"].append(pc.sphere(f"button{s}", 0.014, (0, 0, z), 16, (1, 1, 0.45)))
    return P


def curtain(W=1.40, H=2.60, wave=0.20, depth=0.11, seed=5):
    """Ripple-fold linen curtain panel with header tape and weighted hem; hangs from z=H."""
    P = {"fabric": []}
    nx, nz = 300, 140
    rng = np.random.default_rng(seed)
    xs = np.linspace(-W / 2, W / 2, nx); zs = np.linspace(0, H, nz)
    X, Z = np.meshgrid(xs, zs)
    t = 1 - Z / H                                       # 0 at top, 1 at hem
    ph = 2 * np.pi * (X + W / 2) / wave
    fold = np.floor((X + W / 2) / wave)                 # each fold slightly different
    fvar = rng.normal(0, 1, int(W / wave) + 3)
    amp = depth / 2 * (1 + 0.22 * t) * (1 + 0.12 * fvar[fold.astype(int)] * (0.4 + 0.6 * t))
    amp = amp * (1 + 0.06 * np.sin(X * 2.3 + 0.7))
    drift = 0.014 * t ** 1.5 * np.sin(X * 3.3 + rng.random() * 6) + 0.006 * np.sin(Z * 1.7 + X * 0.9)
    skew = 0.25 * t * np.sin(X * 4.1 + 2.0) + 0.12 * np.sin(Z * 2.2)
    Y = amp * np.sin(ph + skew) + drift
    Zd = Z - 0.004 * t * (1 + np.cos(ph))               # hem dips slightly between folds
    verts = np.dstack([X, Y, Zd]).reshape(-1, 3)
    faces = [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(nz - 1) for i in range(nx - 1)]
    me = bpy.data.meshes.new("curtain"); me.from_pydata([tuple(v) for v in verts], [], faces); me.update()
    o = pc.link("curtain", me)
    so = o.modifiers.new("sol", "SOLIDIFY"); so.thickness = 0.0025; so.offset = 0; so.use_even_offset = True
    pc.apply_mods(o); pc.clean(o)
    for p in o.data.polygons: p.use_smooth = True
    P["fabric"].append(o)
    # weighted hem: a thicker rolled band along the bottom edge
    hem = [(x, amp_y, z) for x, amp_y, z in zip(xs, Y[1], Zd[1] + 0.0)]
    P["fabric"].append(pc.tube("hem", [(p[0], p[1], 0.012) for p in hem], [0.006] * len(hem), 8))
    head = [(x, y, H - 0.04) for x, y in zip(xs, Y[-1])]
    P["fabric"].append(pc.tube("header", head, [0.004] * len(head), 8))
    return P


# ================================================================ DECOR
def mabkhara(S=0.15, H=0.25):
    """Traditional Saudi mabkhara (incense burner), modern proportions: square stepped walnut
    body with aged-brass bands, corner studs and a brass bowl insert."""
    P = {"wood": [], "metal": []}
    sq = lambda s: s / math.sqrt(2)
    body = [(0, 0), (sq(S * 0.9), 0), (sq(S * 0.9), 0.022), (sq(S * 0.78), 0.03), (sq(S * 0.78), 0.055),
            (sq(S * 0.5), 0.13), (sq(S * 0.5), 0.145), (sq(S * 0.9), 0.215), (sq(S), 0.218), (sq(S), 0.232),
            (sq(S * 0.62), 0.232), (sq(S * 0.62), 0.226), (0, 0.226)]
    P["wood"].append(pc.lathe("body", body, segs=4, rot_deg=45, smooth_angle=15))
    for z, s in ((0.026, 0.80), (0.137, 0.52), (0.212, 0.92)):
        band = [(sq(S * s) + 0.0008, z - 0.005), (sq(S * s) + 0.0016, z), (sq(S * s) + 0.0008, z + 0.005),
                (sq(S * s) - 0.002, z + 0.005), (sq(S * s) - 0.002, z - 0.005), (sq(S * s) + 0.0008, z - 0.005)]
        P["metal"].append(pc.lathe(f"band{z}", band, segs=4, rot_deg=45, smooth_angle=15))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.sphere(f"stud{sx}{sy}", 0.0045, (sx * S * 0.43, sy * S * 0.43, 0.236), 12, (1, 1, 0.8)))
    bowl = [(0, 0.20), (0.03, 0.20), (0.042, 0.215), (0.046, 0.234), (0.0435, 0.235), (0.04, 0.218), (0.028, 0.205), (0, 0.205)]
    P["metal"].append(pc.lathe("bowl", bowl, segs=48))
    return P


def dallah(H=0.30):
    """Brass dallah (Arabic coffee pot): footed body, waisted belly, tall neck, stepped lid
    with finial, crescent beak spout (-X) and handle (+X)."""
    P = {"metal": []}
    body = [(0, 0.0), (0.050, 0.0), (0.054, 0.004), (0.047, 0.012), (0.040, 0.022), (0.048, 0.035), (0.062, 0.06),
            (0.068, 0.085), (0.066, 0.11), (0.056, 0.128), (0.038, 0.142), (0.026, 0.152), (0.024, 0.19),
            (0.027, 0.205), (0.033, 0.212), (0.031, 0.214), (0.022, 0.208), (0.021, 0.15), (0.0, 0.15)]
    P["metal"].append(pc.lathe("body", body, segs=72))
    lid = [(0, 0.205), (0.029, 0.205), (0.033, 0.211), (0.03, 0.218), (0.022, 0.228), (0.02, 0.236), (0.024, 0.242),
           (0.016, 0.255), (0.008, 0.262), (0.009, 0.272), (0.004, 0.282), (0.006, 0.29), (0.0, H)]
    P["metal"].append(pc.lathe("lid", lid, segs=48))
    # spout: from the shoulder, rising and curving outwards, tapering to the beak
    sp = [(-0.05 - 0.06 * s - 0.025 * s * s, 0.0, 0.10 + 0.13 * s + 0.02 * s * s) for s in np.linspace(0, 1, 13)]
    rad = list(np.linspace(0.013, 0.0035, 13))
    P["metal"].append(pc.tube("spout", sp, rad, 16))
    # handle: loop from neck to belly on +X
    hp = [(0.024 + 0.06 * math.sin(a), 0.0, 0.135 + 0.06 * math.cos(a) * 0.9 + 0.01) for a in np.linspace(0.05, math.pi - 0.15, 18)]
    P["metal"].append(pc.tube("handle", hp, [0.0045] * len(hp), 12))
    return P


def wall_art(S=0.90, T=0.045):
    """Geometric wall panel: lime-plaster backing board with a raised walnut 8-point-star
    lattice and frame. Wall side at +Y."""
    P = {"panel": [], "wood": []}
    P["panel"].append(pc.box("board", (S - 0.04, 0.018, S - 0.04), (0, T / 2 - 0.009, S / 2), 0.002))
    frame = sbox(-S / 2, 0, S / 2, S).difference(sbox(-S / 2 + 0.035, 0.035, S / 2 - 0.035, S - 0.035))
    P["wood"].append(pc.extrude("frame", frame, T, "XZ", 0.0, bevel=0.0015))
    inner = sbox(-S / 2 + 0.033, 0.033, S / 2 - 0.033, S - 0.033)
    a = 0.1475 / (2 * math.sqrt(2))
    lines = []
    for i in range(-3, 3):
        for j in range(0, 6):
            lines.append(pc.star8((i + 0.5) * 0.1475, 0.0 + (j + 0.5) * 0.1475 + 0.0075, a).exterior)
    net = unary_union([l.buffer(0.007, cap_style=2, join_style=2) for l in lines]).intersection(inner)
    P["wood"].append(pc.extrude("relief", net, 0.02, "XZ", T / 2 - 0.018 - 0.01, bevel=0.001))
    return P
