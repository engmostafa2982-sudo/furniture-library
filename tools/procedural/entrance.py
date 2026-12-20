"""Procedural modern-classic entrance pieces (batch 06). Every function returns
{slot: [objects]} in metres, Z up, front -Y, wall (back) at +Y; build_item.py assigns
materials and normalises. Designs are original to this library; proportions follow typical
Saudi villa-entrance products (Home Centre, Pan Home, Riyadh joinery workshops)."""
import bpy, bmesh, math
import numpy as np
from mathutils import Vector
from shapely.geometry import Polygon, Point, box as sbox
from shapely.ops import unary_union
from shapely import affinity
import proc_common as pc
from bedroom import _leg, _knob, _bar_pull, _fluted_panel, _rrect


# ================================================================ helpers
def _turned(name, prof, x=0.0, y=0.0, segs=48):
    o = pc.lathe(name, prof, segs=segs); o.location = (x, y, 0); pc.apply_tf(o); return o


def _turned_leg(name, x, y, h, r=0.024, z0=0.0, ferrule=0.0):
    """Classic turned leg: bun foot, tapered shaft with a ring and a collar below the apron."""
    p = [(0, z0), (r * 0.62, z0), (r * 0.70, z0 + 0.012), (r * 0.62, z0 + 0.03), (r * 0.52, z0 + 0.045),
         (r * 0.66, z0 + h * 0.30), (r * 0.82, z0 + h * 0.34), (r * 0.82, z0 + h * 0.37), (r * 0.66, z0 + h * 0.41),
         (r * 0.86, z0 + h * 0.86), (r, z0 + h * 0.90), (r, z0 + h), (0, z0 + h)]
    legs = [_turned(name, p, x, y, 32)]
    if ferrule:
        legs.append(_turned(name + "_f", [(0, z0 - 0.0005), (r * 0.66, z0 - 0.0005), (r * 0.66, z0 + ferrule), (0, z0 + ferrule)], x, y, 32))
    return legs


def _panel_door(P, w, h, cx, z0, y_front, t=0.020, slot="door", rail=0.06, field_t=0.006):
    """Door with a raised moulded panel: slab, applied frame moulding and a chamfered raised field."""
    P[slot].append(pc.box(f"{slot}_{cx:.3f}_{z0:.3f}", (w, t, h), (cx, y_front + t / 2, z0 + h / 2), 0.0015))
    ow, oh = w - 2 * rail, h - 2 * rail
    if ow > 0.06 and oh > 0.06:
        ring = sbox(-ow / 2, 0, ow / 2, oh).difference(sbox(-ow / 2 + 0.012, 0.012, ow / 2 - 0.012, oh - 0.012))
        m = pc.extrude(f"{slot}_mould_{cx:.3f}_{z0:.3f}", ring, 0.008, "XZ", 0.0, bevel=0.0035)
        m.location = (cx, y_front - 0.004 + 0.0005, z0 + rail); pc.apply_tf(m); P[slot].append(m)
        f = pc.box(f"{slot}_field_{cx:.3f}_{z0:.3f}", (ow - 0.05, field_t, oh - 0.05),
                   (cx, y_front - field_t / 2 + 0.0005, z0 + rail + oh / 2), 0.004, 1)
        P[slot].append(f)


def _profile_run(name, prof, L, plane="YZ"):
    """Straight run of a moulding profile [(y, z), ...] (y: + toward the wall), length L along X."""
    return pc.extrude(name, Polygon(prof).buffer(0), L, plane, 0.0)


def _plinth_moulding(P, slot, W, D, z0, h=0.06, proj=0.012):
    """Stepped base moulding around three sides of a case (front, left, right)."""
    P[slot].append(pc.box("plinth", (W + 2 * proj, D + proj, h), (0, -proj / 2, z0 + h / 2), 0.004, 2))
    P[slot].append(pc.box("plinth_cap", (W + 2 * proj + 0.008, D + proj + 0.004, 0.012), (0, -proj / 2 - 0.002, z0 + h + 0.006), 0.004, 2))


def _top_moulding(P, slot, W, D, z, t=0.03, proj=0.02):
    """Ogee-like top: wide thin slab over a narrower thicker slab (two-step overhang)."""
    P[slot].append(pc.box("top_lo", (W + proj, D + proj / 2, t * 0.55), (0, -proj / 4, z + t * 0.275), 0.006, 3))
    P[slot].append(pc.box("top_hi", (W + 2 * proj, D + proj, t * 0.45), (0, -proj / 2, z + t * 0.55 + t * 0.225), 0.004, 3))


def _fluted_column_xs(R, n=16, depth=0.006):
    """Cross-section of a fluted column (circle with n semicircular flutes)."""
    c = Point(0, 0).buffer(R, quad_segs=32)
    fl = [Point(R * math.cos(2 * math.pi * k / n), R * math.sin(2 * math.pi * k / n)).buffer(depth, quad_segs=6) for k in range(n)]
    return c.difference(unary_union(fl))


# ================================================================ FURNITURE
def console_fluted(W=1.40, D=0.40, H=0.80, top_t=0.03):
    """Console: two fluted pedestal ends (semicircular flutes on all three faces), lower shelf,
    black-marble top, aged-brass plinth caps."""
    P = {"top": [], "body": [], "metal": []}
    pw, pd = 0.24, D - 0.06; zt = H - top_t
    for sx in (-1, 1):
        x = sx * (W / 2 - 0.05 - pw / 2)
        P["metal"].append(pc.box(f"cap{sx}", (pw + 0.012, pd + 0.012, 0.018), (x, 0, 0.009), 0.002))
        P["body"].append(pc.box(f"core{sx}", (pw - 0.016, pd - 0.016, zt - 0.018), (x, 0, 0.018 + (zt - 0.018) / 2), 0.002))
        P["body"].append(_fluted_panel(f"fl_front{sx}", pw, zt - 0.018, 0.012, x, -pd / 2 + 0.010, 0.018, pitch=0.024, depth=0.006))
        for side in (-1, 1):   # side faces: build on XZ then turn 90 deg about the pedestal axis
            o = _fluted_panel(f"fl_side{sx}{side}", pd - 0.004, zt - 0.018, 0.012, 0, -0.0, 0.018, pitch=0.024, depth=0.006)
            o.rotation_euler = (0, 0, math.radians(90 * side)); o.location = (x + side * (pw / 2 - 0.010), 0, 0); pc.apply_tf(o)
            P["body"].append(o)
    P["body"].append(pc.box("shelf", (W - 0.10 - 2 * pw + 0.004, pd - 0.04, 0.025), (0, 0, 0.16), 0.003))
    P["body"].append(pc.box("apron", (W - 0.10 - 2 * pw + 0.004, 0.022, 0.07), (0, -pd / 2 + 0.03, zt - 0.035), 0.002))
    P["top"].append(pc.box("top", (W, D, top_t), (0, 0, zt + top_t / 2), 0.004, 3))
    return P


def console_floating(W=1.00, D=0.35, H=0.22):
    """Wall-hung console (fixed to the wall at +Y, mounted with its top at about 0.85 m):
    walnut case with a fluted full-width drawer front and two brass knobs."""
    P = {"body": [], "front": [], "handle": []}
    P["body"].append(pc.box("case", (W, D - 0.02, H - 0.022), (0, 0.01, (H - 0.022) / 2), 0.003, 2))
    P["body"].append(pc.box("top", (W + 0.01, D + 0.004, 0.022), (0, 0.0, H - 0.011), 0.003, 3))
    P["front"].append(_fluted_panel("drawer", W - 0.03, H - 0.05, 0.018, 0, -D / 2 + 0.012, 0.012, pitch=0.022, depth=0.005))
    for sx in (-1, 1):
        P["handle"].append(_knob(f"knob{sx}", sx * W * 0.25, -D / 2 - 0.006 + 0.012 - 0.018, 0.012 + (H - 0.05) / 2))
    return P


def _tufted_top(name, W, D, T, z0, nx=6, ny=2, dimple=0.032, seed=3, cuts=26, max_faces=None, pleat_w=0.008):
    """Diamond-tufted cushion: soft box with buttons on a diamond grid, dimples and pleats."""
    c, ws = pc.soft_box(name, (W, D, T), (0, 0, z0 + T / 2), 0.03, cuts, 0.022, 0.006, welts=True, welt_r=0.005)
    me = c.data
    co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", co); co = co.reshape(-1, 3)
    ztop = co[:, 2].max()
    btn = []
    for j in range(ny + 1):
        for i in range(nx + 1 if j % 2 == 0 else nx):
            x = -W / 2 + W * ((i + (0.5 if j % 2 else 0.0)) + 0.5) / (nx + 1)
            y = -D / 2 + D * (j + 0.5) / (ny + 1)
            btn.append((x, y))
    btn = np.array(btn)
    top = np.clip((co[:, 2] - (ztop - T * 0.45)) / (T * 0.45), 0, 1)
    d = np.zeros(len(co))
    for bx, by in btn:
        r2 = ((co[:, 0] - bx) ** 2 + (co[:, 1] - by) ** 2) / 0.022 ** 2
        d -= dimple * np.exp(-r2)
    # pleats between diagonal neighbours (diamond lines)
    for a in btn:
        for b in btn:
            v = b - a; L = np.hypot(*v)
            if a[0] < b[0] and 0.01 < L < 1.6 * max(W / (nx + 1), D / (ny + 1)) and abs(v[1]) > 1e-3:
                u = v / L; rel = co[:, :2] - a
                al = rel @ u; ac = rel @ np.array([-u[1], u[0]])
                m = (al > 0) & (al < L)
                d -= np.where(m, dimple * 0.5 * np.exp(-(ac / pleat_w) ** 2) * np.sin(np.pi * np.clip(al / L, 0, 1)) ** 0.5, 0)
    co[:, 2] += d * top
    me.vertices.foreach_set("co", co.ravel()); me.update()
    if max_faces and len(me.polygons) > max_faces:      # dense grid only needed to shape the dimples
        dm = c.modifiers.new("dec", "DECIMATE"); dm.ratio = max_faces / len(me.polygons); pc.apply_mods(c)
        for p_ in c.data.polygons: p_.use_smooth = True
    buttons = [pc.sphere(f"{name}_btn{k}", 0.011, (bx, by, ztop - dimple + 0.004), 16, (1, 1, 0.55)) for k, (bx, by) in enumerate(btn)]
    return [c] + ws + buttons


def bench_tufted(W=1.20, D=0.45, H=0.47, T=0.12):
    """Entrance bench: diamond button-tufted velvet top on a walnut apron frame, four turned
    legs with aged-brass ferrules."""
    P = {"fabric": [], "wood": [], "metal": []}
    leg_h = H - T
    P["fabric"] += _tufted_top("seat", W, D, T, leg_h, cuts=max(26, int(W / 0.014)), max_faces=60000)
    P["wood"].append(pc.box("apron", (W - 0.02, D - 0.02, 0.07), (0, 0, leg_h - 0.035), 0.003, 2))
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts = _turned_leg(f"leg{sx}{sy}", sx * (W / 2 - 0.05), sy * (D / 2 - 0.05), leg_h - 0.002, 0.026, 0.0, ferrule=0.03)
            P["wood"].append(parts[0]); P["metal"].append(parts[1])
    return P


def bench_shoe(W=1.00, D=0.38, H=0.48, pad=0.06):
    """Shoe bench: oak frame with two open slatted shoe shelves and a boxed seat pad."""
    P = {"wood": [], "cushion": []}
    t = 0.022; zt = H - pad
    for sx in (-1, 1):
        P["wood"].append(pc.box(f"end{sx}", (t, D, zt - t), (sx * (W / 2 - t / 2), 0, (zt - t) / 2), 0.002))
    P["wood"].append(pc.box("top", (W, D, t), (0, 0, zt - t / 2), 0.002))
    P["wood"].append(pc.box("back", (W - 2 * t, 0.012, zt - 0.06), (0, D / 2 - 0.006, (zt - 0.06) / 2 + 0.04), 0.001))
    P["wood"].append(pc.box("kick", (W - 2 * t, 0.02, 0.04), (0, -D / 2 + 0.03, 0.02), 0.001))
    for z in (0.05, 0.20):
        n = 9; sw = (D - 0.03) / n
        for k in range(n):
            P["wood"].append(pc.box(f"slat{z}{k}", (W - 2 * t, sw - 0.012, 0.016), (0, -D / 2 + 0.015 + sw * (k + 0.5), z), 0.002))
    c, ws = pc.soft_box("pad", (W - 0.01, D - 0.01, pad), (0, 0, zt + pad / 2), 0.02, 10, 0.012, 0.004, welts=True)
    P["cushion"] += [c] + ws
    return P


def shoe_cabinet_panel(W=0.90, D=0.38, H=1.10):
    """Shoe cabinet: two doors with raised moulded panels, stepped plinth and top, brass knobs;
    four adjustable shelves inside (not modelled)."""
    P = {"body": [], "door": [], "handle": []}
    pl = 0.07; zt = H - 0.03
    _plinth_moulding(P, "body", W - 0.03, D - 0.02, 0.0, pl - 0.012)
    P["body"].append(pc.box("case", (W - 0.03, D - 0.03, zt - pl), (0, 0.005, pl + (zt - pl) / 2), 0.002))
    _top_moulding(P, "body", W - 0.03, D - 0.03, zt, 0.03, 0.02)
    dw = (W - 0.03 - 0.009) / 2; dh = zt - pl - 0.01
    for sx in (-1, 1):
        cx = sx * (dw / 2 + 0.0015)
        _panel_door(P, dw, dh, cx, pl + 0.005, -(D - 0.03) / 2 + 0.005 - 0.020)
        P["handle"].append(_knob(f"knob{sx}", sx * 0.035, -(D - 0.03) / 2 - 0.016, pl + dh * 0.62))
    return P


def shoe_cabinet_tilt(W=0.80, D=0.24, H=1.20, leg_h=0.12):
    """Slim tilt-out shoe cabinet: three tilting compartments with moulded fronts and brass bar
    pulls, on four tapered legs."""
    P = {"body": [], "drawer": [], "handle": []}
    zt = H - 0.025
    P["body"].append(pc.box("case", (W, D, zt - leg_h), (0, 0, leg_h + (zt - leg_h) / 2), 0.003))
    P["body"].append(pc.box("top", (W + 0.016, D + 0.012, 0.025), (0, -0.004, zt + 0.0125), 0.005, 3))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["body"].append(_leg(f"leg{sx}{sy}", sx * (W / 2 - 0.04), sy * (D / 2 - 0.04), leg_h - 0.0005, 0.018, 0.012))
    n = 3; fh = (zt - leg_h - 0.012) / n
    for k in range(n):
        z0 = leg_h + 0.006 + k * fh
        _panel_door(P, W - 0.012, fh - 0.006, 0, z0, -D / 2 - 0.019, 0.018, "drawer", rail=0.05)    # 1 mm reveal to the case
        pl = _bar_pull(f"pull{k}", 0, -D / 2 - 0.019, -0.09, 0.09, 0.005, 0.024)   # horizontal: built upright, turned
        pl.rotation_euler = (0, math.radians(90), 0); pl.location = (0, 0, z0 + fh - 0.006 - 0.025); pc.apply_tf(pl)   # in the top rail
        P["handle"].append(pl)
    return P


def hall_cabinet(W=1.60, D=0.42, H=0.85, top_t=0.03):
    """Hall sideboard: four doors with raised moulded panels, white-marble top, turned bun feet,
    brass knobs."""
    P = {"body": [], "door": [], "top": [], "handle": []}
    ft = 0.10; zt = H - top_t
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["body"].append(_turned(f"foot{sx}{sy}", [(0, 0), (0.024, 0), (0.032, 0.03), (0.034, 0.055), (0.026, 0.08), (0.03, ft), (0, ft)],
                                     sx * (W / 2 - 0.06), sy * (D / 2 - 0.06), 32))
    P["body"].append(pc.box("case", (W - 0.02, D - 0.02, zt - ft), (0, 0.005, ft + (zt - ft) / 2), 0.003))
    P["body"].append(pc.box("base_mould", (W, D, 0.03), (0, 0, ft + 0.015), 0.006, 3))
    n = 4; dw = (W - 0.04 - 0.003 * (n - 1)) / n; dh = zt - ft - 0.05
    for k in range(n):
        cx = -W / 2 + 0.02 + dw / 2 + k * (dw + 0.003)
        _panel_door(P, dw, dh, cx, ft + 0.038, -(D - 0.02) / 2 + 0.005 - 0.020)
        P["handle"].append(_knob(f"knob{k}", cx + (dw / 2 - 0.04) * (1 if k % 2 == 0 else -1), -(D - 0.02) / 2 - 0.016, ft + 0.038 + dh * 0.55))
    P["top"].append(pc.box("top", (W + 0.02, D + 0.02, top_t), (0, -0.004, zt + top_t / 2), 0.004, 3))
    return P


def hall_tree(W=1.00, D=0.40, H=1.95, seat_h=0.46):
    """Hall tree: bench with storage shelf and seat pad, tall back with an arched mirror,
    five aged-brass double coat hooks and a cornice."""
    P = {"wood": [], "cushion": [], "mirror": [], "metal": []}
    t = 0.03; pad = 0.06; zs = seat_h - pad
    for sx in (-1, 1):
        P["wood"].append(pc.box(f"post{sx}", (0.06, 0.06, H - 0.05), (sx * (W / 2 - 0.03), D / 2 - 0.05, (H - 0.05) / 2), 0.003))
        P["wood"].append(pc.box(f"side{sx}", (t, D, zs - 0.025), (sx * (W / 2 - t / 2), 0, (zs - 0.025) / 2), 0.003))
    P["wood"].append(pc.box("seatbd", (W, D, 0.025), (0, 0, zs - 0.0125), 0.003))
    P["wood"].append(pc.box("shelf", (W - 2 * t, D - 0.04, 0.02), (0, 0, 0.10), 0.002))
    back_t = 0.022; yb = D / 2 - 0.05
    P["wood"].append(pc.box("backpanel", (W - 0.12, back_t, H - 0.05 - zs - 0.02), (0, yb, zs + (H - 0.05 - zs) / 2 + 0.01), 0.002))
    # arched mirror inset with a moulded frame
    mw, mz0, mh = 0.50, seat_h + 0.30, 0.78
    outer = pc.arch(-mw / 2 - 0.035, mw / 2 + 0.035, mh - mw / 2).intersection(sbox(-1, -0.035, 1, 3))
    inner = pc.arch(-mw / 2, mw / 2, mh - mw / 2).intersection(sbox(-1, 0, 1, 3))
    fr = pc.extrude("mframe", outer.difference(inner), 0.02, "XZ", 0.0, bevel=0.004); fr.location = (0, yb - back_t / 2 - 0.009, mz0); pc.apply_tf(fr)
    gl = pc.extrude("mglass", inner.buffer(0.003), 0.005, "XZ", 0.0); gl.location = (0, yb - back_t / 2 - 0.002, mz0); pc.apply_tf(gl)
    P["wood"].append(fr); P["mirror"].append(gl)
    zc = H - 0.05
    P["wood"].append(pc.box("crown_lo", (W + 0.02, 0.10, 0.04), (0, D / 2 - 0.05, zc + 0.02), 0.006, 3))
    P["wood"].append(pc.box("crown_hi", (W + 0.05, 0.12, 0.02), (0, D / 2 - 0.05, zc + 0.04 + 0.01 - 0.01), 0.004, 3))
    P["wood"].append(pc.box("hookrail", (W - 0.12, 0.02, 0.09), (0, yb - back_t / 2 - 0.01, mz0 + mh + 0.12), 0.003, 2))
    for k in range(5):
        x = -0.36 + k * 0.18; y0 = yb - back_t / 2 - 0.02; z = mz0 + mh + 0.12
        P["metal"].append(pc.tube(f"hook{k}", [(x, y0, z + 0.02), (x, y0 - 0.03, z + 0.02), (x, y0 - 0.075, z + 0.05), (x, y0 - 0.085, z + 0.07)], [0.005] * 4, 12))
        P["metal"].append(pc.tube(f"hookl{k}", [(x, y0, z - 0.02), (x, y0 - 0.05, z - 0.03), (x, y0 - 0.06, z - 0.01)], [0.0045] * 3, 12))
        P["metal"].append(pc.cyl(f"rose{k}", 0.014, 0.006, (0, 0, 0), 24, 0.001))
        r = P["metal"][-1]; r.rotation_euler = (math.radians(90), 0, 0); r.location = (x, y0 + 0.006, z); pc.apply_tf(r)
    c, ws = pc.soft_box("pad", (W - 0.14, D - 0.04, pad), (0, -0.01, zs + pad / 2), 0.02, 10, 0.012, 0.004, welts=True)
    P["cushion"] += [c] + ws
    return P


def coat_stand(H=1.80, spread=0.46):
    """Free-standing coat stand: turned walnut pole, four curved legs, eight aged-brass hooks in
    two tiers and a turned finial."""
    P = {"wood": [], "metal": []}
    P["wood"].append(_turned("pole", [(0, 0.12), (0.026, 0.12), (0.03, 0.16), (0.022, 0.22), (0.02, 0.9), (0.017, H - 0.12),
                                      (0.024, H - 0.1), (0.024, H - 0.08), (0.016, H - 0.07), (0.022, H - 0.035), (0.012, H - 0.008), (0, H)], 0, 0, 40))
    for k in range(4):
        a = k * math.pi / 2 + math.pi / 4
        c, s = math.cos(a), math.sin(a)
        pts = [(0.015 * c, 0.015 * s, 0.24), (0.08 * c, 0.08 * s, 0.17), (0.16 * c, 0.16 * s, 0.08), (spread / 2 * c, spread / 2 * s, 0.018)]
        P["wood"].append(pc.tube(f"leg{k}", pts, [0.020, 0.018, 0.015, 0.012], 16))
        P["metal"].append(pc.sphere(f"foot{k}", 0.016, (spread / 2 * c, spread / 2 * s, 0.016), 16, (1, 1, 0.7)))
    for tier, (z, L) in enumerate(((H - 0.14, 0.13), (H - 0.34, 0.11))):
        for k in range(4):
            a = k * math.pi / 2 + (math.pi / 4 if tier else 0)
            c, s = math.cos(a), math.sin(a)
            pts = [(0.012 * c, 0.012 * s, z - 0.03), (0.05 * c, 0.05 * s, z - 0.015), (L * 0.8 * c, L * 0.8 * s, z + 0.02), (L * c, L * s, z + 0.055)]
            P["metal"].append(pc.tube(f"hook{tier}{k}", pts, [0.006, 0.006, 0.0055, 0.005], 12))
            P["metal"].append(pc.sphere(f"tip{tier}{k}", 0.009, (L * c, L * s, z + 0.058), 12))
    return P


def pouf_drum(Dm=0.45, H=0.42, base_h=0.05):
    """Round drum ottoman: velvet-look upholstery with piping top and bottom on a recessed
    aged-brass base ring."""
    P = {"fabric": [], "metal": []}
    R = Dm / 2; z0 = base_h
    prof = [(0, z0), (R - 0.02, z0), (R - 0.004, z0 + 0.006), (R, z0 + 0.03), (R + 0.002, (z0 + H) / 2), (R, H - 0.03),
            (R - 0.006, H - 0.008), (R * 0.7, H + 0.006), (0, H + 0.010)]
    P["fabric"].append(pc.lathe("body", prof, segs=96))
    for z, rr in ((z0 + 0.008, R - 0.006), (H - 0.009, R - 0.008)):
        P["fabric"].append(pc.lathe(f"welt{z:.3f}", [(rr - 0.004, z), (rr + 0.001, z - 0.0045), (rr + 0.006, z), (rr + 0.001, z + 0.0045), (rr - 0.004, z)], segs=96))
    P["metal"].append(pc.lathe("base", [(0, 0), (R - 0.03, 0), (R - 0.03, base_h + 0.004), (R - 0.045, base_h + 0.004), (0, base_h + 0.004)], segs=96))
    return P


def pedestal_column(S=0.32, H=1.00):
    """Display pedestal: square stepped base, fluted column shaft and square cap, solid
    white marble."""
    P = {"stone": []}
    P["stone"].append(pc.box("base", (S, S, 0.06), (0, 0, 0.03), 0.004, 2))
    P["stone"].append(pc.box("base2", (S - 0.04, S - 0.04, 0.03), (0, 0, 0.075), 0.004, 2))
    R = S * 0.33; zs0, zs1 = 0.09, H - 0.09
    P["stone"].append(_turned("torus", [(0, zs0), (R + 0.02, zs0), (R + 0.024, zs0 + 0.012), (R + 0.02, zs0 + 0.024), (R + 0.004, zs0 + 0.03), (0, zs0 + 0.03)], 0, 0, 64))
    shaft = pc.extrude("shaft", _fluted_column_xs(R, 20, 0.007), zs1 - zs0 - 0.06, "XY", (zs0 + zs1) / 2)
    P["stone"].append(shaft)
    P["stone"].append(_turned("neck", [(0, zs1 - 0.032), (R + 0.004, zs1 - 0.032), (R + 0.02, zs1 - 0.012), (R + 0.024, zs1), (0, zs1)], 0, 0, 64))
    P["stone"].append(pc.box("cap", (S - 0.02, S - 0.02, 0.05), (0, 0, zs1 + 0.025), 0.004, 2))
    P["stone"].append(pc.box("cap2", (S, S, 0.04), (0, 0, H - 0.02), 0.004, 2))
    return P


# ================================================================ LIGHTING
def lantern_hall(W=0.45, H=0.70, drop=0.55):
    """Hall lantern pendant: four-sided aged-brass frame with clear glass panes, three candle
    bulbs, onion top, chain and ceiling rose. Hangs from z = H + drop (ceiling)."""
    P = {"metal": [], "glass": [], "bulb": []}
    a = W / 2; z0 = 0.06; z1 = H - 0.12
    P["metal"].append(_turned("finial", [(0, 0), (0.008, 0), (0.02, 0.03), (0.012, 0.05), (0.03, z0 - 0.004), (0.05, z0), (0, z0)], 0, 0, 32))
    P["metal"].append(pc.box("bottom", (W, W, 0.012), (0, 0, z0 + 0.006), 0.002))
    P["metal"].append(pc.box("ring", (W, W, 0.016), (0, 0, z1 - 0.008), 0.002))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["metal"].append(pc.box(f"post{sx}{sy}", (0.014, 0.014, z1 - z0), (sx * (a - 0.007), sy * (a - 0.007), (z0 + z1) / 2), 0.001))
    for k, (sz, rot) in enumerate((((W - 0.02, 0.004, z1 - z0 - 0.02), 0), ((W - 0.02, 0.004, z1 - z0 - 0.02), 90))):
        for s in (-1, 1):
            g = pc.box(f"pane{k}{s}", sz, (0, s * (a - 0.007), (z0 + z1) / 2), 0.0)
            if rot: g.rotation_euler = (0, 0, math.radians(90)); pc.apply_tf(g)
            P["glass"].append(g)
    P["metal"].append(_turned("roof", [(0, z1), (a * 1.15, z1), (a * 1.1, z1 + 0.02), (a * 0.55, z1 + 0.07), (0.05, z1 + 0.10), (0.03, z1 + 0.12), (0, z1 + 0.12)], 0, 0, 4))
    P["metal"][-1].rotation_euler = (0, 0, math.radians(45)); pc.apply_tf(P["metal"][-1])
    P["metal"].append(pc.cyl("loop", 0.012, 0.02, (0, 0, H - 0.005), 16, 0.001))
    for k in range(int(drop / 0.035)):
        z = H + 0.02 + k * 0.035
        lk = pc.lathe(f"link{k}", [(0.0075, z - 0.012), (0.0105, z - 0.012), (0.0105, z + 0.012), (0.0075, z + 0.012), (0.0075, z - 0.012)], segs=12)
        lk.scale = (1, 0.35, 1); lk.rotation_euler = (0, 0, math.radians(90 * (k % 2))); pc.apply_tf(lk); P["metal"].append(lk)
    P["metal"].append(pc.cyl("rose", 0.06, 0.025, (0, 0, H + drop - 0.025), 32, 0.002))
    for k in range(3):
        an = k * 2 * math.pi / 3; x, y = 0.08 * math.cos(an), 0.08 * math.sin(an)
        P["metal"].append(pc.tube(f"arm{k}", [(0, 0, z0 + 0.03), (x, y, z0 + 0.06), (x, y, z0 + 0.12)], [0.004] * 3, 10))
        P["metal"].append(pc.cyl(f"sleeve{k}", 0.012, 0.08, (x, y, z0 + 0.12), 20, 0.001))
        zb = z0 + 0.20
        P["bulb"].append(pc.lathe(f"flame{k}", [(0, zb), (0.012, zb + 0.008), (0.017, zb + 0.03), (0.01, zb + 0.06), (0, zb + 0.08)], segs=24))
        P["bulb"][-1].location = (x, y, 0); pc.apply_tf(P["bulb"][-1])
    return P


def sconce_shade(H=0.36, reach=0.22, shade_d=0.18):
    """Wall sconce: round aged-brass backplate, curved arm, candle sleeve and a small pleated
    linen empire shade. Wall at +Y."""
    P = {"metal": [], "shade": [], "bulb": []}
    yb = 0.0
    bp = pc.lathe("plate", [(0, 0), (0.055, 0), (0.06, 0.006), (0.05, 0.014), (0, 0.016)], segs=48)
    bp.rotation_euler = (math.radians(-90), 0, 0); bp.location = (0, yb, 0.13); pc.apply_tf(bp); P["metal"].append(bp)
    pts = [(0, yb - 0.014, 0.13), (0, -0.06, 0.12), (0, -reach * 0.7, 0.09), (0, -reach, 0.11), (0, -reach, 0.14)]
    P["metal"].append(pc.tube("arm", pts, [0.006] * len(pts), 12))
    P["metal"].append(_turned("cup", [(0, 0.13), (0.02, 0.13), (0.026, 0.15), (0, 0.15)], 0, -reach, 32))
    P["metal"].append(pc.cyl("sleeve", 0.011, 0.05, (0, -reach, 0.15), 20, 0.001))
    zb = 0.20
    fl = pc.lathe("flame", [(0, zb), (0.011, zb + 0.007), (0.015, zb + 0.025), (0.009, zb + 0.05), (0, zb + 0.065)], segs=24)
    fl.location = (0, -reach, 0); pc.apply_tf(fl); P["bulb"].append(fl)
    zs0 = 0.185; sh = shade_d / 2
    n = 36; prof_b, prof_t = sh, sh * 0.55
    verts, faces = [], []
    for k in range(n * 2):            # pleated (zig-zag) empire shade
        a = math.pi * k / n; r_b = prof_b * (1 + (0.03 if k % 2 else -0.03)); r_t = prof_t * (1 + (0.03 if k % 2 else -0.03))
        verts += [(r_b * math.cos(a), r_b * math.sin(a), zs0), (r_t * math.cos(a), r_t * math.sin(a), H)]
    for k in range(n * 2):
        k1 = (k + 1) % (n * 2); faces.append((2 * k, 2 * k1, 2 * k1 + 1, 2 * k + 1))
    me = bpy.data.meshes.new("shade"); me.from_pydata(verts, [], faces); me.update()
    s = pc.link("shade", me); m = s.modifiers.new("sol", "SOLIDIFY"); m.thickness = 0.002; pc.apply_mods(s); pc.clean(s)
    s.location = (0, -reach, 0); pc.apply_tf(s); P["shade"].append(s)
    return P


def sconce_candle(W=0.38, H=0.40, reach=0.16):
    """Two-arm candle sconce: oval aged-brass backplate, two scrolled arms with drip pans,
    white candle sleeves and flame bulbs. Wall at +Y."""
    P = {"metal": [], "candle": [], "bulb": []}
    bp = pc.lathe("plate", [(0, 0), (0.05, 0), (0.054, 0.005), (0.045, 0.012), (0, 0.014)], segs=48)
    bp.scale = (1, 2.4, 1); bp.rotation_euler = (math.radians(-90), 0, 0); bp.location = (0, 0, 0.20); pc.apply_tf(bp); P["metal"].append(bp)
    P["metal"].append(_turned("drop", [(0, 0.0), (0.006, 0.0), (0.014, 0.03), (0.01, 0.06), (0, 0.065)], 0, -0.02, 24))
    for sx in (-1, 1):
        x1 = sx * W / 2 * 0.82
        pts = [(0, -0.012, 0.16), (sx * 0.04, -0.06, 0.12), (sx * 0.10, -reach, 0.10), (x1, -reach, 0.13), (x1, -reach, 0.19)]
        P["metal"].append(pc.tube(f"arm{sx}", pts, [0.007, 0.007, 0.0065, 0.006, 0.006], 12))
        P["metal"].append(_turned(f"pan{sx}", [(0, 0.19), (0.04, 0.19), (0.045, 0.198), (0.012, 0.2), (0, 0.2)], x1, -reach, 40))
        P["candle"].append(pc.cyl(f"sleeve{sx}", 0.013, 0.12, (x1, -reach, 0.2), 24, 0.001))
        zb = 0.322
        fl = pc.lathe(f"flame{sx}", [(0, zb), (0.011, zb + 0.007), (0.015, zb + 0.025), (0.009, zb + 0.05), (0, zb + 0.065)], segs=24)
        fl.location = (x1, -reach, 0); pc.apply_tf(fl); P["bulb"].append(fl)
    return P


def lamp_ginger_jar(H=0.70, jar_d=0.30, shade_top=0.30, shade_bot=0.42, shade_h=0.28):
    """Table lamp: glazed ceramic ginger-jar body on an aged-brass plinth, brass neck and a
    tapered linen drum shade."""
    P = {"ceramic": [], "metal": [], "shade": [], "bulb": []}
    R = jar_d / 2
    P["metal"].append(_turned("plinth", [(0, 0), (R * 0.72, 0), (R * 0.72, 0.03), (R * 0.62, 0.034), (0, 0.034)], 0, 0, 64))
    jar = [(0, 0.034), (R * 0.55, 0.034), (R * 0.85, 0.08), (R, 0.15), (R * 0.97, 0.22), (R * 0.75, 0.30), (R * 0.45, 0.335),
           (R * 0.42, 0.35), (R * 0.5, 0.355), (R * 0.52, 0.37), (R * 0.4, 0.39), (R * 0.12, 0.40), (0, 0.405)]
    P["ceramic"].append(pc.lathe("jar", jar, segs=96))
    P["metal"].append(_turned("lidknob", [(0, 0.40), (0.02, 0.40), (0.024, 0.415), (0.012, 0.43), (0, 0.432)], 0, 0, 32))
    zs0 = H - shade_h - 0.005
    P["metal"].append(pc.cyl("stem", 0.006, zs0 + 0.03 - 0.43, (0, 0, 0.43), 16, 0.0))
    rb, rt = shade_bot / 2, shade_top / 2
    P["shade"].append(pc.lathe("shade", [(rb, zs0), (rt, zs0 + shade_h), (rt - 0.0025, zs0 + shade_h), (rb - 0.0025, zs0), (rb, zs0)], segs=96))
    P["metal"].append(pc.cyl("socket", 0.016, 0.045, (0, 0, zs0 + 0.02), 24, 0.001))
    zb = zs0 + 0.065
    P["bulb"].append(pc.lathe("bulb", [(0, zb), (0.012, zb + 0.002), (0.028, zb + 0.022), (0.031, zb + 0.042), (0.026, zb + 0.062), (0.012, zb + 0.072), (0, zb + 0.074)], segs=32))
    for k in range(3):
        a = k * 2 * math.pi / 3 + 0.3
        P["metal"].append(pc.tube(f"spider{k}", [(0, 0, zs0 + shade_h - 0.004), ((rt - 0.004) * math.cos(a), (rt - 0.004) * math.sin(a), zs0 + shade_h - 0.004)], [0.0016] * 2, 8))
    P["metal"].append(_turned("finial", [(0, zs0 + shade_h - 0.004), (0.009, zs0 + shade_h - 0.004), (0.012, zs0 + shade_h + 0.008), (0, zs0 + shade_h + 0.016)], 0, 0, 24))
    return P


def floor_lamp_column(H=1.62, base_d=0.32, shade_top=0.30, shade_bot=0.46, shade_h=0.32):
    """Floor lamp: black-marble disc base, fluted aged-brass column, linen empire shade."""
    P = {"base": [], "metal": [], "shade": [], "bulb": []}
    R = base_d / 2
    P["base"].append(_turned("disc", [(0, 0), (R - 0.004, 0), (R, 0.006), (R, 0.032), (R - 0.006, 0.038), (0, 0.038)], 0, 0, 96))
    P["metal"].append(_turned("collar", [(0, 0.038), (0.04, 0.038), (0.034, 0.06), (0.022, 0.075), (0, 0.075)], 0, 0, 48))
    zs0 = H - shade_h - 0.01
    P["metal"].append(pc.extrude("column", _fluted_column_xs(0.016, 12, 0.003), zs0 + 0.03 - 0.075, "XY", (0.075 + zs0 + 0.03) / 2))
    rb, rt = shade_bot / 2, shade_top / 2
    P["shade"].append(pc.lathe("shade", [(rb, zs0), (rt, zs0 + shade_h), (rt - 0.0025, zs0 + shade_h), (rb - 0.0025, zs0), (rb, zs0)], segs=96))
    P["metal"].append(pc.cyl("socket", 0.018, 0.05, (0, 0, zs0 + 0.02), 24, 0.001))
    zb = zs0 + 0.07
    P["bulb"].append(pc.lathe("bulb", [(0, zb), (0.012, zb + 0.002), (0.03, zb + 0.024), (0.033, zb + 0.045), (0.028, zb + 0.066), (0.012, zb + 0.076), (0, zb + 0.078)], segs=32))
    for k in range(3):
        a = k * 2 * math.pi / 3 + 0.3
        P["metal"].append(pc.tube(f"spider{k}", [(0, 0, zs0 + shade_h - 0.004), ((rt - 0.004) * math.cos(a), (rt - 0.004) * math.sin(a), zs0 + shade_h - 0.004)], [0.0018] * 2, 8))
    P["metal"].append(_turned("finial", [(0, zs0 + shade_h - 0.004), (0.01, zs0 + shade_h - 0.004), (0.013, zs0 + shade_h + 0.01), (0, zs0 + shade_h + 0.02)], 0, 0, 24))
    return P


# ================================================================ DECOR
def mirror_arch(W=0.90, H=1.50, rim=0.022, depth=0.03):
    """Arched wall mirror, slim aged-brass frame with a fine inner bead, bevelled glass. Wall at +Y."""
    P = {"metal": [], "mirror": []}
    outer = pc.arch(-W / 2, W / 2, H - W / 2)
    inner = pc.arch(-W / 2 + rim, W / 2 - rim, H - W / 2).intersection(sbox(-1, rim, 1, 3))
    P["metal"].append(pc.extrude("rim", outer.difference(inner), depth, "XZ", 0.0, bevel=0.003))
    bead = inner.buffer(0.004).difference(inner.buffer(-0.002))
    P["metal"].append(pc.extrude("bead", bead, 0.008, "XZ", -depth / 2 + 0.004 + 0.0005, bevel=0.0025))
    P["mirror"].append(pc.extrude("glass", inner.buffer(0.004), 0.006, "XZ", depth / 2 - 0.012, bevel=0.0025))
    P["metal"].append(pc.extrude("back", inner.buffer(0.006), 0.006, "XZ", depth / 2 - 0.004))
    return P


def mirror_round_moulded(Dm=0.80, frame=0.07, depth=0.045):
    """Round wall mirror with a classic stepped (cushion) moulding frame and bevelled glass. Wall at +Y."""
    P = {"frame": [], "mirror": []}
    R = Dm / 2; zc = R
    prof = [(R - frame, 0.0), (R - frame + 0.004, -0.012), (R - frame * 0.6, -0.022), (R - frame * 0.35, -depth + 0.006),
            (R - 0.012, -depth), (R - 0.002, -depth + 0.01), (R, -0.004), (R - 0.004, 0.0)]
    verts, faces, segs = [], [], 128
    for k in range(segs):
        a = 2 * math.pi * k / segs
        for r, y in prof: verts.append((r * math.cos(a), y + depth / 2, zc + r * math.sin(a)))
    n = len(prof)
    for k in range(segs):
        k1 = (k + 1) % segs
        for i in range(n):
            i1 = (i + 1) % n; faces.append((k * n + i, k * n + i1, k1 * n + i1, k1 * n + i))
    me = bpy.data.meshes.new("frame"); me.from_pydata(verts, [], faces); me.update()
    fr = pc.link("frame", me); pc.clean(fr); pc.smooth(fr, 40); P["frame"].append(fr)
    P["mirror"].append(pc.extrude("glass", Point(0, zc).buffer(R - frame + 0.006, quad_segs=48), 0.006, "XZ", 0.004 - 0.003, bevel=0.0025))
    P["frame"].append(pc.extrude("back", Point(0, zc).buffer(R - frame + 0.01, quad_segs=48), 0.006, "XZ", depth / 2 - 0.004))
    return P


def mirror_leaner(W=0.80, H=1.90, frame=0.075, depth=0.04, lean=7.0):
    """Full-length leaner mirror with a classic moulded frame (ogee section, inner bead),
    leaning back against the wall (+Y)."""
    P = {"frame": [], "mirror": []}
    outer = sbox(-W / 2, 0, W / 2, H); inner = sbox(-W / 2 + frame, frame, W / 2 - frame, H - frame)
    parts = [pc.extrude("frame", outer.difference(inner), depth, "XZ", 0.0, bevel=0.006)]
    mid = outer.buffer(-frame * 0.35, join_style=2).difference(outer.buffer(-frame * 0.55, join_style=2))
    parts.append(pc.extrude("ridge", mid, 0.01, "XZ", -depth / 2 - 0.002, bevel=0.004))
    bead = inner.buffer(0.006, join_style=2).difference(inner)
    parts.append(pc.extrude("bead", bead, 0.01, "XZ", -depth / 2 + 0.003, bevel=0.003))
    gl = pc.extrude("glass", inner.buffer(0.004, join_style=2), 0.006, "XZ", depth / 2 - 0.012, bevel=0.0025)
    back = pc.extrude("back", inner.buffer(0.006, join_style=2), 0.006, "XZ", depth / 2 - 0.004)
    for o in parts + [gl, back]:
        o.rotation_euler = (math.radians(-lean), 0, 0); pc.apply_tf(o)
    P["frame"] += parts + [back]; P["mirror"].append(gl)
    return P


def vase_amphora(H=0.60, Dm=0.34):
    """Tall floor vase, amphora profile with a rolled lip, glazed ceramic (open top)."""
    P = {"ceramic": []}
    R = Dm / 2; t = 0.008
    out = [(R * 0.45, 0), (R * 0.55, 0.01), (R * 0.85, H * 0.18), (R, H * 0.42), (R * 0.9, H * 0.62), (R * 0.48, H * 0.82),
           (R * 0.40, H * 0.92), (R * 0.46, H * 0.985), (R * 0.49, H)]
    inn = [(r - t, z) for r, z in out[::-1][1:]] + [(R * 0.45 - t, 0.012)]
    prof = [(0, 0)] + out + [(R * 0.49 - t * 0.9, H)] + inn + [(0, 0.012)]
    P["ceramic"].append(pc.lathe("vase", prof, segs=96))
    return P


def candlesticks(h1=0.30, h2=0.24, gap=0.14):
    """Pair of turned aged-brass candlesticks (30 and 24 cm) with ivory pillar-taper candles."""
    P = {"metal": [], "candle": []}
    for k, (x, h) in enumerate(((-gap / 2, h1), (gap / 2, h2))):
        s = h / 0.30
        prof = [(0, 0), (0.045, 0), (0.046, 0.006), (0.04, 0.012), (0.02, 0.03), (0.012, 0.05), (0.018, 0.06), (0.011, 0.07),
                (0.009, 0.16 * s), (0.016, 0.17 * s), (0.009, 0.18 * s), (0.008, h - 0.035), (0.016, h - 0.025), (0.022, h - 0.012),
                (0.014, h - 0.008), (0.014, h), (0, h)]
        P["metal"].append(_turned(f"stick{k}", prof, x, 0, 48))
        P["candle"].append(_turned(f"candle{k}", [(0, h - 0.004), (0.011, h - 0.004), (0.011, h + 0.20), (0.008, h + 0.205), (0, h + 0.207)], x, 0, 32))
        P["candle"].append(pc.cyl(f"wick{k}", 0.0012, 0.01, (x, 0, h + 0.205), 8, 0.0))
    return P


def bowl_footed_brass(Dm=0.30, H=0.14):
    """Footed decorative bowl, spun aged brass with a rolled rim."""
    P = {"metal": []}
    R = Dm / 2; t = 0.003
    prof = [(0, 0), (0.06, 0), (0.062, 0.006), (0.05, 0.012), (0.03, 0.03), (0.032, 0.04), (R * 0.6, 0.06), (R * 0.92, H - 0.02),
            (R, H - 0.004), (R + 0.003, H), (R - 0.004, H + 0.001), (R - t - 0.002, H - 0.006), (R * 0.92 - t, H - 0.022),
            (R * 0.6 - t, 0.06 + t), (0, 0.045)]
    P["metal"].append(pc.lathe("bowl", prof, segs=96))
    return P


def umbrella_stand(Dm=0.25, H=0.50):
    """Umbrella stand: aged-brass cylinder with rolled rim, two reeded bands and a drip tray."""
    P = {"metal": []}
    R = Dm / 2; t = 0.003
    prof = [(0, 0), (R, 0), (R + 0.004, 0.006), (R, 0.012), (R, H - 0.012), (R + 0.004, H - 0.005), (R, H), (R - t, H),
            (R - t, 0.02), (0, 0.02)]
    P["metal"].append(pc.lathe("body", prof, segs=96))
    for z in (0.08, H - 0.08):
        for dz in (-0.008, 0.0, 0.008):
            P["metal"].append(pc.lathe(f"reed{z}{dz}", [(R - 0.001, z + dz - 0.003), (R + 0.003, z + dz), (R - 0.001, z + dz + 0.003), (R - 0.001, z + dz - 0.003)], segs=96))
    return P


# ================================================================ ARCHITECTURAL
def door_panel(W=0.90, H=2.20, t=0.045, wall=0.15, arch_w=0.08):
    """Interior door set: solid-core door leaf with six raised moulded panels (both faces shown
    on the front), moulded architrave on the front face, lining through a 150 mm wall, brass
    lever handle. Leaf width W, height H (structural opening W + 0.06 x H + 0.03)."""
    P = {"door": [], "frame": [], "handle": []}
    yf = -wall / 2
    P["door"].append(pc.box("leaf", (W, t, H), (0, yf + 0.04 + t / 2, H / 2 + 0.008), 0.002))
    rail, mid = 0.12, 0.12
    cw = (W - 2 * rail - mid) / 2
    rows = [(0.13, 0.62), (0.13 + 0.62 + 0.12, 0.42), (0.13 + 0.62 + 0.12 + 0.42 + 0.12, H - (0.13 + 0.62 + 0.12 + 0.42 + 0.12) - 0.13)]
    for z0, hh in rows:
        for sx in (-1, 1):
            ox = sx * (mid / 2 + cw / 2)
            ring = sbox(-cw / 2, 0, cw / 2, hh).difference(sbox(-cw / 2 + 0.014, 0.014, cw / 2 - 0.014, hh - 0.014))
            m = pc.extrude(f"mould{z0}{sx}", ring, 0.010, "XZ", 0.0, bevel=0.004); m.location = (ox, yf + 0.04 - 0.004, z0 + 0.008); pc.apply_tf(m)
            f = pc.box(f"field{z0}{sx}", (cw - 0.05, 0.008, hh - 0.05), (ox, yf + 0.04 - 0.003, z0 + 0.008 + hh / 2), 0.005, 1)
            P["door"] += [m, f]
    # lining (jambs + head) through the wall and architrave on the front face
    P["frame"].append(pc.box("jambL", (0.03, wall, H + 0.015), (-W / 2 - 0.018, 0, (H + 0.015) / 2), 0.001))
    P["frame"].append(pc.box("jambR", (0.03, wall, H + 0.015), (W / 2 + 0.018, 0, (H + 0.015) / 2), 0.001))
    P["frame"].append(pc.box("head", (W + 0.066, wall, 0.03), (0, 0, H + 0.015 + 0.015), 0.001))
    # lever handle + rose on the front face
    P["handle"].append(_turned("rose", [(0, 0), (0.026, 0), (0.026, 0.004), (0.02, 0.01), (0, 0.011)], 0, 0, 32))
    r = P["handle"][-1]; r.rotation_euler = (math.radians(90), 0, 0); r.location = (W / 2 - 0.065, yf + 0.04, 1.05); pc.apply_tf(r)
    P["handle"].append(pc.tube("lever", [(W / 2 - 0.065, yf + 0.03, 1.05), (W / 2 - 0.065, yf - 0.02, 1.05), (W / 2 - 0.085, yf - 0.05, 1.05), (W / 2 - 0.20, yf - 0.055, 1.045)], [0.009, 0.009, 0.0085, 0.008], 16))
    _architrave(P, W, H, yf, arch_w)
    return P


def _architrave(P, W, H, yf, aw):
    """Moulded architrave on the front face: two legs with an inner bead, a head that stands
    proud of the legs, and a cap. Parts meet without overlapping faces."""
    zh0 = H + 0.03 - 0.012                      # underside of the head
    for sx in (-1, 1):
        x = sx * (W / 2 + 0.033 + aw / 2 - 0.012)
        P["frame"].append(pc.box(f"archleg{sx}", (aw, 0.022, zh0), (x, yf - 0.011, zh0 / 2), 0.004, 3))
        P["frame"].append(pc.box(f"archbead{sx}", (0.012, 0.03, zh0), (x - sx * (aw / 2 - 0.006), yf - 0.015, zh0 / 2), 0.005, 3))
    hw = W + 0.066 + 2 * aw - 0.024
    P["frame"].append(pc.box("archhead", (hw, 0.026, aw), (0, yf - 0.013, zh0 + aw / 2), 0.004, 3))
    P["frame"].append(pc.box("archcap", (hw + 0.03, 0.04, 0.02), (0, yf - 0.02, zh0 + aw + 0.01), 0.004, 3))


def door_double(W=1.80, H=2.80, t=0.065, wall=0.25):
    """Main entrance double door set: solid walnut leaves with three-tier raised moulded panels,
    tall aged-brass pull handles, stone-look threshold and moulded frame. W = overall leaf width."""
    P = {"door": [], "frame": [], "handle": [], "threshold": []}
    yf = -wall / 2; lw = W / 2 - 0.002
    for sx in (-1, 1):
        cx = sx * (lw / 2 + 0.002)
        P["door"].append(pc.box(f"leaf{sx}", (lw, t, H), (cx, yf + 0.05 + t / 2, H / 2 + 0.01), 0.003))
        rows = [(0.16, 0.70), (0.16 + 0.70 + 0.13, 0.55), (0.16 + 0.70 + 0.13 + 0.55 + 0.13, H - (0.16 + 0.70 + 0.13 + 0.55 + 0.13) - 0.16)]
        pw = lw - 0.30
        for z0, hh in rows:
            ring = sbox(-pw / 2, 0, pw / 2, hh).difference(sbox(-pw / 2 + 0.02, 0.02, pw / 2 - 0.02, hh - 0.02))
            m = pc.extrude(f"mould{sx}{z0}", ring, 0.014, "XZ", 0.0, bevel=0.006); m.location = (cx, yf + 0.05 - 0.006, z0 + 0.01); pc.apply_tf(m)
            f = pc.box(f"field{sx}{z0}", (pw - 0.07, 0.012, hh - 0.07), (cx, yf + 0.05 - 0.005, z0 + 0.01 + hh / 2), 0.008, 1)
            P["door"] += [m, f]
        x = sx * 0.07
        P["handle"].append(_bar_pull(f"pull{sx}", x, yf + 0.05, 0.80, 1.60, 0.014, 0.06))
    P["threshold"].append(pc.box("threshold", (W + 0.10, wall, 0.02), (0, 0, 0.01), 0.003))
    for sx in (-1, 1):
        P["frame"].append(pc.box(f"jamb{sx}", (0.06, wall, H + 0.04), (sx * (W / 2 + 0.03), 0, (H + 0.04) / 2), 0.002))
        P["frame"].append(pc.box(f"arch{sx}", (0.14, 0.03, H + 0.04), (sx * (W / 2 + 0.06 + 0.07 - 0.03), yf - 0.015, (H + 0.04) / 2), 0.006, 3))
    P["frame"].append(pc.box("head", (W + 0.12, wall, 0.04), (0, 0, H + 0.02 + 0.02), 0.002))
    P["frame"].append(pc.box("archhead", (W + 0.12 + 2 * 0.14 - 0.06, 0.036, 0.14), (0, yf - 0.018, H + 0.04 + 0.07), 0.006, 3))
    P["frame"].append(pc.box("cornice", (W + 0.12 + 2 * 0.14 + 0.04, 0.07, 0.05), (0, yf - 0.035, H + 0.18 + 0.025), 0.008, 3))
    return P


def boiserie_panel(W=1.20, H=2.60, t=0.012, dado=0.90):
    """Boiserie wall panelling module (one bay): MDF backing with a moulded dado rail, a
    low moulded panel below and a tall moulded panel above. Bays repeat side by side. Wall at +Y."""
    P = {"panel": []}
    P["panel"].append(pc.box("back", (W, t, H), (0, 0, H / 2), 0.0))
    P["panel"].append(pc.box("dado", (W, 0.03, 0.06), (0, -t / 2 - 0.015, dado), 0.006, 3))
    P["panel"].append(pc.box("dado_cap", (W, 0.04, 0.014), (0, -t / 2 - 0.02, dado + 0.034), 0.004, 2))
    P["panel"].append(pc.box("skirt", (W, 0.02, 0.12), (0, -t / 2 - 0.01, 0.06), 0.003, 2))
    for z0, z1 in ((0.20, dado - 0.10), (dado + 0.15, H - 0.20)):
        w = W - 0.24; h = z1 - z0
        ring = sbox(-w / 2, 0, w / 2, h).difference(sbox(-w / 2 + 0.03, 0.03, w / 2 - 0.03, h - 0.03))
        m = pc.extrude(f"mould{z0}", ring, 0.018, "XZ", 0.0, bevel=0.007); m.location = (0, -t / 2 - 0.009, z0); pc.apply_tf(m)
        P["panel"].append(m)
    return P


def cornice(L=2.40):
    """Classic cove-and-step cornice (crown moulding), 120 mm projection x 150 mm drop, one
    2.4 m length. Wall at +Y; the top of the run sits at the ceiling (z = 0.15)."""
    a = [(0.0, 0.0), (0.0, 0.15), (-0.12, 0.15), (-0.12, 0.135), (-0.105, 0.135), (-0.105, 0.12)]
    for k in range(1, 9):   # cove (quarter circle) from (-0.105,0.12) to (-0.02,0.035)
        t = k / 8 * math.pi / 2
        a.append((-0.105 + 0.085 * math.sin(t) * 1.0 - 0.0 + 0.0 * t, 0.12 - 0.085 * (1 - math.cos(t)) - 0.0))
    a += [(-0.02, 0.02), (-0.012, 0.02), (-0.012, 0.008), (0.0, 0.008)]
    poly = Polygon([(y + 0.06, z) for y, z in a]).buffer(0)
    o = pc.extrude("cornice", poly, L, "YZ", 0.0)
    return {"panel": [o]}


def skirting(L=2.40, H=0.15, t=0.018):
    """Classic skirting board, 150 mm high with a torus-and-ogee top, one 2.4 m length. Wall at +Y."""
    prof = [(0, 0), (0, H), (-0.006, H), (-0.01, H - 0.006), (-0.012, H - 0.016), (-0.008, H - 0.024), (-0.012, H - 0.03),
            (-t, H - 0.045), (-t, 0)]
    poly = Polygon(prof).buffer(0)
    o = pc.extrude("skirting", poly, L, "YZ", 0.0)
    return {"panel": [o]}
