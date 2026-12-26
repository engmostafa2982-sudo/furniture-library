"""Parametric sofa kit (batches 22-24: one sofa for each of the site's 101 styles).

One composer, sofa(), builds an upholstered sofa from named parts, so each style is a recipe:
  arm   : none | track | slope | roll | scroll | flare | pad | shelter | bolster | wood | cane | block | round
  back  : loose | tight | tufted | channel | camel | scatter | cane | slat | spindle | low | wing | buttoned
  seat  : cushions | bench | tufted
  base  : legs | plinth | skirt | floor | frame (exposed wood rail frame on legs)
  leg   : taper | splay | square | turned | bun | cabriole | sabre | hairpin | block | sled | castor |
          spindle | metal | bracket | xframe | ball
  extras: pillows, bolsters, nailheads, fringe, tassels, piping, wings, camel hump, kick pleat skirt
Slots: upholstery (body, arms, back, seat and back cushions), accent (scatter pillows, bolsters,
contrast welts, fringe), wood (legs, plinths, exposed frames), metal (metal legs, studs, ferrules,
castors), cane (woven panels). Metres, Z up, sitter faces -Y, back at +Y. Designs are original.
Sizes follow sofas sold in Saudi Arabia: seat 400-480 mm (floor styles 360-400 mm), depth 850-1050 mm."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
import proc_common as pc
from bedroom import _sq_leg, _pillow
from entrance import _turned_leg, _turned
from classic_bed import _bun
from classic_family import _cabriole, _sabre
from classic_living import _tpanel, _scroll_face, _rot, _move
from warm_living import _soft
from boho import _tassel


# ------------------------------------------------------------------ legs
def _legs(P, kind, W, D, h, inset=0.07, mid=None, r=0.022):
    """Four (or six) legs of one kind under a frame W x D whose underside is at z = h."""
    if h <= 0.004 or kind in (None, "none"): return
    yf, yb = -D / 2 + inset, D / 2 - inset
    xs = [-(W / 2 - inset), W / 2 - inset] + ([0.0] if (mid if mid is not None else W > 2.0) else [])
    if kind == "sled":                                            # bent-tube runner each side
        for s in (-1, 1):
            x = s * (W / 2 - inset)
            pts = [(x, yb, h), (x, yb, 0.012), (x, yb - 0.02, 0.008), (x, yf + 0.02, 0.008), (x, yf, 0.012), (x, yf, h)]
            P["metal"].append(pc.tube(f"sled{s}", pts, [0.011] * len(pts), 14))
        return
    if kind == "xframe":                                          # crossed wood X legs at each end
        for s in (-1, 1):
            x = s * (W / 2 - inset)
            for k, (a, b) in enumerate(((yf, yb), (yb, yf))):
                P["wood"].append(pc.tube(f"x{s}{k}", [(x, a, 0.01), (x, b, h)], [0.018, 0.018], 12))
            P["wood"].append(pc.tube(f"xs{s}", [(x, yf, 0.012), (x, yb, 0.012)], [0.014, 0.014], 10))
        return
    for x in xs:
        for y in (yf, yb):
            n = f"leg{x:.2f}{y:.2f}"
            if kind == "taper":
                P["wood"].append(pc.lathe(n, [(0, 0), (r * 0.62, 0), (r, h), (0, h)], 24)); P["wood"][-1].location = (x, y, 0); pc.apply_tf(P["wood"][-1])
            elif kind == "splay":                                 # mid-century: tapered, splayed outward
                sx, sy = (1 if x > 0 else -1 if x < 0 else 0), (1 if y > 0 else -1)
                P["wood"].append(pc.tube(n, [(x, y, h), (x + sx * 0.05, y + sy * 0.045, 0.004)], [r, r * 0.55], 16))
            elif kind == "square":
                P["wood"].append(_sq_leg(n, x, y, h, r * 1.8, r * 1.2))
            elif kind == "turned":
                P["wood"] += _turned_leg(n, x, y, h, r * 1.1)
            elif kind == "spindle":
                p = [(0, 0), (r * 0.5, 0), (r * 0.55, h * 0.2), (r * 0.8, h * 0.25), (r * 0.5, h * 0.3), (r * 0.7, h * 0.85), (r * 0.9, h * 0.9), (r * 0.9, h), (0, h)]
                P["wood"].append(_turned(n, p, x, y, 24))
            elif kind == "bun":
                P["wood"].append(_bun(n, x, y, h, max(0.032, h * 0.45)))
            elif kind == "ball":
                o = pc.sphere(n, h / 2, (x, y, h / 2), 24); P["wood"].append(o)
            elif kind == "cabriole":
                ox = 0.6 * (1 if x > 0 else -1 if x < 0 else 0); oy = -1.0 if y < 0 else 1.0
                P["wood"] += _cabriole(n, x, y, h, r, 0.03, ox, oy)
            elif kind == "sabre":
                P["wood"].append(_sabre(n, x, y, h, r * 0.8, 0.07, 1 if y > 0 else -1))
            elif kind == "hairpin":
                for dx in (-0.025, 0.025):
                    P["metal"].append(pc.tube(n + f"h{dx}", [(x + dx, y, h), (x, y, 0.004)], [0.005, 0.005], 8))
            elif kind == "metal":
                P["metal"].append(pc.box(n, (0.022, 0.022, h), (x, y, h / 2), 0.002, 2))
            elif kind == "block":
                P["wood"].append(pc.box(n, (0.07, 0.07, h), (x, y, h / 2), 0.004, 2))
            elif kind == "bracket":                                # Georgian / Chippendale ogee bracket foot
                P["wood"].append(pc.box(n, (0.09, 0.09, h), (x, y, h / 2), 0.012, 3))
            elif kind == "castor":
                P["wood"] += _turned_leg(n, x, y + 0.0, h, r * 1.1, z0=0.03)
                P["metal"].append(pc.sphere(n + "c", 0.022, (x, y, 0.022), 16))
                P["metal"].append(pc.cyl(n + "k", r * 0.75, 0.012, (x, y, 0.036), 20))


# ------------------------------------------------------------------ arms
def _arm(P, kind, s, W, D, aw, ah, zb, zd, soft, r=0.07):
    """One arm (s = -1 left, +1 right) occupying x in [s*(W/2-aw), s*W/2]."""
    xc = s * (W / 2 - aw / 2); xo, xi = s * W / 2, s * (W / 2 - aw)
    yf, yb = -D / 2, D / 2
    U = P["upholstery"]
    if kind in (None, "none"): return
    if kind in ("track", "shelter", "block"):
        U.append(pc.box(f"arm{s}", (aw, D, ah - zb), (xc, 0, zb + (ah - zb) / 2), min(soft, aw * 0.4), 5))
    elif kind == "round":                                         # fully radiused arm (pill end)
        prof = _soft(sbox(-D / 2, zb, D / 2, ah), min(0.10, (ah - zb) * 0.35))
        U.append(pc.extrude(f"arm{s}", prof, aw, "YZ", xc, bevel=min(aw * 0.45, 0.06)))
    elif kind == "slope":                                         # top rises toward the back
        prof = Polygon([(yf, zb), (yb, zb), (yb, ah + 0.06), (yf + 0.05, ah - 0.05), (yf, ah - 0.06)])
        U.append(pc.extrude(f"arm{s}", _soft(prof, 0.03), aw, "YZ", xc, bevel=min(soft, 0.03)))
    elif kind == "flare":                                         # widens outward at the top
        prof = Polygon([(xi, zb), (xi + s * aw * 0.55, zb), (xo + s * 0.03, ah), (xi - s * 0.01, ah)])
        U.append(pc.extrude(f"arm{s}", _soft(prof, 0.025), D - 0.01, "XZ", 0.0, bevel=0.02))
    elif kind == "pad":                                           # slim slab arm
        U.append(pc.box(f"arm{s}", (aw, D - 0.02, ah - zb), (xc, 0, zb + (ah - zb) / 2), min(0.012, aw * 0.3), 3))
    elif kind == "roll":                                          # English roll: low arm, roll turns outward
        rr = r * 0.8; zr = ah - rr
        U.append(pc.box(f"armp{s}", (aw - 0.02, D - 0.04, zr - zb), (xc - s * 0.01, -0.0, zb + (zr - zb) / 2), 0.02, 3))
        U.append(pc.tube(f"roll{s}", [(xo - s * rr, yf + 0.02, zr), (xo - s * rr, yb - 0.04, zr)], [rr, rr], 28))
        U.append(pc.sphere(f"rolle{s}", rr * 0.98, (xo - s * rr, yf + 0.02, zr), 20, (1, 0.35, 1)))
    elif kind == "scroll":                                        # classic scroll arm with front scroll face
        zr = ah - r
        U.append(pc.box(f"armp{s}", (aw - 0.03, D - 0.12, zr - zb), (xc - s * 0.01, -0.06, zb + (zr - zb) / 2), 0.02, 3))
        U.append(pc.tube(f"roll{s}", [(xo - s * r, yf + 0.012, zr), (xo - s * r, yb - 0.14, zr)], [r, r], 30))
        U.append(_scroll_face(f"scroll{s}", xi, xo - s * 0.03, xo - s * r, zb + 0.01, zr, r + 0.004, yf + 0.006))
    elif kind == "bolster":                                       # cylinder arm along the depth
        rr = aw / 2
        U.append(pc.box(f"armb{s}", (aw * 0.9, D - 0.04, zd - zb + 0.02), (xc, 0, zb + (zd - zb + 0.02) / 2), 0.02, 3))
        U.append(pc.tube(f"bol{s}", [(xc, yf + 0.03, zd + rr), (xc, yb - 0.05, zd + rr)], [rr, rr], 28))
        for y in (yf + 0.03, yb - 0.05):
            P["upholstery"].append(pc.sphere(f"bolc{s}{y:.2f}", rr * 0.98, (xc, y, zd + rr), 20, (1, 0.25, 1)))
    elif kind in ("wood", "cane"):                                # open wood arm: posts, rail, optional cane panel
        t = min(aw, 0.05)
        for y in (yf + 0.04, yb - 0.06):
            P["wood"].append(pc.box(f"post{s}{y:.2f}", (t, 0.05, ah - zb + 0.02), (xo - s * t / 2, y, zb - 0.02 + (ah - zb + 0.02) / 2), 0.005, 2))
        P["wood"].append(pc.box(f"rail{s}", (max(aw, 0.07), D - 0.04, 0.035), (xo - s * max(aw, 0.07) / 2, -0.01, ah - 0.0175), 0.008, 3))
        P["wood"].append(pc.box(f"rlow{s}", (t * 0.8, D - 0.14, 0.04), (xo - s * t / 2, -0.01, zb + 0.03), 0.004, 2))
        if kind == "cane":
            P["cane"].append(pc.box(f"canep{s}", (0.012, D - 0.16, ah - zb - 0.10), (xo - s * t / 2, -0.01, zb + 0.05 + (ah - zb - 0.10) / 2), 0.0, 1))
        else:                                                     # three slats
            for k in range(3):
                y = yf + 0.04 + (k + 1) * (D - 0.10) / 4
                P["wood"].append(pc.box(f"slat{s}{k}", (t * 0.6, 0.03, ah - zb - 0.08), (xo - s * t / 2, y, zb + 0.05 + (ah - zb - 0.08) / 2), 0.003, 2))


# ------------------------------------------------------------------ backs
def _back(P, kind, W, D, H, aw, zb, seat_h, bt, soft, n, camel, wing, tuft_n, pillow_n):
    U = P["upholstery"]; yb = D / 2; iw = W - 2 * aw
    xw = iw + (0.02 if aw > 0 else 0)
    if kind in ("tight", "low", "buttoned", "wing", "scatter"):
        hb = H if kind != "scatter" else H - 0.14
        c, ws = pc.soft_box("back", (xw, bt, hb - zb), (0, yb - bt / 2, zb + (hb - zb) / 2), min(soft + 0.01, bt * 0.4), 10, 0.0, 0.010, welts=True)
        U += [c] + ws
        if kind == "buttoned":                                    # single row of buttons on the inner back
            for k in range(tuft_n):
                x = -iw / 2 + iw * (k + 0.5) / tuft_n
                P["upholstery"].append(pc.sphere(f"btn{k}", 0.015, (x, yb - bt - 0.006, seat_h + (H - seat_h) * 0.55), 12, (1, 0.5, 1)))
        if kind == "wing":                                        # wings rise from the arms at the back corners
            for s in (-1, 1):
                z0 = seat_h + 0.14                                    # about the arm top
                prof = _soft(Polygon([(yb - bt, z0), (yb, z0), (yb, H), (yb - 0.28, H - 0.01), (yb - 0.33, H - 0.15), (yb - bt - 0.08, z0 + 0.05)]), 0.04)
                U.append(pc.extrude(f"wing{s}", prof, 0.08, "YZ", s * (iw / 2 + 0.03), bevel=0.02))
    elif kind == "camel":                                         # humped top line
        pts = [(-xw / 2, zb)] + [(x, H - camel + camel * math.cos(math.pi * x / xw) ** 2) for x in np.linspace(-xw / 2, xw / 2, 41)] + [(xw / 2, zb)]
        U.append(pc.extrude("back", _soft(Polygon(pts), 0.03), bt, "XZ", yb - bt / 2, bevel=min(soft, 0.04)))
    elif kind == "tufted":                                        # diamond buttoned inner back on a shell
        U.append(pc.box("backshell", (xw, 0.08, H - zb - 0.06), (0, yb - 0.04, zb + (H - zb - 0.06) / 2), 0.02, 3))
        U += _tpanel("iback", iw - 0.02, H - seat_h + 0.06, 0.10, 0, yb - 0.075, seat_h - 0.10, tuft_n, 2, 0.022, 90)
        U.append(pc.tube("broll", [(-xw / 2 + 0.05, yb - 0.06, H - 0.05), (xw / 2 - 0.05, yb - 0.06, H - 0.05)], [0.05, 0.05], 28))
    elif kind == "channel":                                       # vertical channels
        U.append(pc.box("backshell", (xw, 0.06, H - zb - 0.02), (0, yb - 0.03, zb + (H - zb - 0.02) / 2), 0.02, 3))
        nc = max(4, tuft_n); cw = (iw - 0.01) / nc
        for k in range(nc):
            x = -iw / 2 + cw * (k + 0.5)
            c, _ = pc.soft_box(f"ch{k}", (cw - 0.004, 0.10, H - seat_h + 0.05), (x, yb - 0.11, seat_h - 0.05 + (H - seat_h + 0.05) / 2), 0.035, 6, 0.0, 0.012, welts=False)
            U.append(c)
    elif kind in ("loose",):
        hf = H - 0.15
        c, ws = pc.soft_box("backframe", (xw, bt, hf - zb), (0, yb - bt / 2, zb + (hf - zb) / 2), min(soft, bt * 0.4), 8, 0.0, 0.006, welts=False)
        U.append(c)
    elif kind in ("cane", "slat", "spindle"):                    # exposed wood back frame
        yb2 = yb - 0.03
        for x in (-W / 2 + max(aw, 0.05) / 2, W / 2 - max(aw, 0.05) / 2):
            P["wood"].append(pc.box(f"bpost{x:.2f}", (0.05, 0.05, H - zb + 0.02), (x, yb2, zb - 0.02 + (H - zb + 0.02) / 2), 0.006, 2))
        P["wood"].append(pc.box("btop", (W - 0.02, 0.06, 0.05), (0, yb2, H - 0.025), 0.008, 3))
        P["wood"].append(pc.box("bbot", (W - 0.04, 0.05, 0.05), (0, yb2, seat_h - 0.02), 0.006, 2))
        z0, z1 = seat_h + 0.005, H - 0.05
        if kind == "cane":
            P["cane"].append(pc.box("bcane", (iw - 0.04, 0.012, z1 - z0), (0, yb2, (z0 + z1) / 2), 0.0, 1))
        elif kind == "slat":
            ns = max(5, int(iw / 0.16))
            for k in range(ns):
                x = -iw / 2 + 0.06 + k * (iw - 0.12) / (ns - 1)
                P["wood"].append(pc.box(f"bslat{k}", (0.05, 0.02, z1 - z0), (x, yb2, (z0 + z1) / 2), 0.004, 2))
        else:
            ns = max(9, int(iw / 0.075))
            for k in range(ns):
                x = -iw / 2 + 0.04 + k * (iw - 0.08) / (ns - 1)
                P["wood"].append(pc.tube(f"bsp{k}", [(x, yb2, z0), (x, yb2, z1)], [0.011, 0.011], 10))
    # loose back cushions
    if kind in ("loose", "cane", "slat", "spindle"):
        bh = H - seat_h - (0.02 if kind == "loose" else 0.10); cw = iw / n
        yfront = yb - (bt if kind == "loose" else 0.06)
        for k in range(n):
            cx = -iw / 2 + cw * (k + 0.5)
            b, wb = pc.soft_box(f"backc{k}", (cw - 0.012, 0.17, bh), (0, 0, 0), 0.035, 8, 0.03, 0.010, welts=True)
            for o in [b] + wb:
                o.rotation_euler = (math.radians(-11), 0, 0); o.location = (cx, yfront - 0.085 + 0.02, seat_h + bh / 2 - 0.01); pc.apply_tf(o)
            P["upholstery"] += [b] + wb
    if kind == "scatter":                                         # rows of pillows lean on a low back
        pass


# ------------------------------------------------------------------ composer
def sofa(W=2.20, D=0.92, H=0.80, seat_h=0.44, seat_t=0.14,
         arm="track", arm_w=0.16, arm_h=0.62,
         back="loose", back_t=0.18, back_n=None,
         seat="cushions", seat_n=None,
         base="legs", leg="taper", leg_h=0.12, leg_r=0.022, plinth_h=0.10, plinth_inset=0.04,
         soft=0.03, tuft_n=8, camel=0.10, wing=False,
         pillows=0, pillow_s=0.46, pillow_slot="accent", bolsters=False, nailheads=False, fringe=False, tassels=False,
         skirt_h=0.0, kick=False, welt_accent=False, seed=5):
    P = {"upholstery": [], "accent": [], "wood": [], "metal": [], "cane": []}
    rng = np.random.default_rng(seed)
    yf, yb = -D / 2, D / 2
    aw = 0.0 if arm in (None, "none") else arm_w
    iw = W - 2 * aw
    n = back_n or seat_n or (3 if iw > 1.75 else 2 if iw > 1.0 else 1)
    sn = 1 if seat == "bench" else (seat_n or n)
    # ---- base level zb: underside of the upholstered body
    if base == "legs" or base == "frame": zb = leg_h
    elif base == "plinth": zb = plinth_h
    elif base == "skirt": zb = max(0.02, leg_h * 0.3)
    else: zb = 0.0                                                # floor
    zd = seat_h - seat_t
    if base == "plinth":
        pw = P["wood"]
        pw.append(pc.box("plinth", (W - 2 * plinth_inset, D - 2 * plinth_inset, plinth_h), (0, 0.0, plinth_h / 2), 0.004, 2))
    if base == "frame":                                           # exposed wood rail frame under the body
        P["wood"].append(pc.box("railf", (W, 0.045, 0.07), (0, yf + 0.0225, zb + 0.035), 0.006, 3))
        P["wood"].append(pc.box("railb", (W, 0.045, 0.07), (0, yb - 0.0225, zb + 0.035), 0.006, 3))
        for s in (-1, 1):
            P["wood"].append(pc.box(f"rails{s}", (0.045, D - 0.09, 0.07), (s * (W / 2 - 0.0225), 0, zb + 0.035), 0.006, 3))
    # ---- deck / body (between the arms; under the seat cushions)
    xb = iw + (0.02 if aw > 0 else 0)
    zbody0 = zb + (0.07 if base == "frame" else 0.0)
    if zd - zbody0 > 0.03:
        c, ws = pc.soft_box("body", (xb, D - 0.01, zd - zbody0), (0, 0, zbody0 + (zd - zbody0) / 2), min(0.025, (zd - zbody0) * 0.3), 8, 0.0, 0.004, welts=True)
        P["upholstery"] += [c]; P["accent" if welt_accent else "upholstery"] += ws
    # ---- arms
    if aw > 0:
        for s in (-1, 1):
            _arm(P, arm, s, W, D, aw, arm_h, zbody0 if arm not in ("wood", "cane") else zb, zd, soft)
    # ---- back
    _back(P, back, W, D, H, aw if arm not in ("wood", "cane") else 0.0, zbody0, seat_h, back_t, soft, n, camel, wing, tuft_n, pillows)
    iwb = iw if arm not in ("wood", "cane") else W - 2 * 0.05
    # ---- seat
    bdepth = back_t + (0.17 if back in ("loose",) else 0.0) + (0.20 if back in ("cane", "slat", "spindle") else 0.0)
    if back == "tufted": bdepth = 0.18
    if back == "channel": bdepth = 0.17
    sd = D - bdepth - 0.015
    xs_in = iwb if arm in ("wood", "cane") else iw
    if seat == "tufted":
        from entrance import _tufted_top
        objs = _tufted_top("seatt", xs_in - 0.01, sd, seat_t, zd, max(3, int(xs_in / 0.22)), 2, 0.02, cuts=60, max_faces=60000)
        for o in objs: o.location = (0, yf + 0.005 + sd / 2, 0); pc.apply_tf(o)
        P["upholstery"] += objs
    else:
        cw = xs_in / sn
        for k in range(sn):
            cx = -xs_in / 2 + cw * (k + 0.5)
            c, ws = pc.soft_box(f"seat{k}", (cw - 0.01, sd, seat_t), (cx, yf + 0.008 + sd / 2, zd + seat_t / 2), min(0.035, seat_t * 0.3), 10, 0.014, 0.007, welts=True)
            P["upholstery"].append(c); P["accent" if welt_accent else "upholstery"] += ws
    # ---- skirt (fabric to the floor, optional kick pleats at the corners)
    if base == "skirt":
        top = zd - 0.015 if skirt_h <= 0 else skirt_h               # skirt hangs from the seat rail to just off the floor
        for nm, sz, loc in (("skf", (W + 0.012, 0.012, top - 0.012), (0, yf - 0.008, 0.012 + (top - 0.012) / 2)),
                            ("skb", (W + 0.012, 0.012, top - 0.012), (0, yb + 0.008, 0.012 + (top - 0.012) / 2))):
            P["upholstery"].append(pc.box(nm, sz, loc, 0.003, 2))
        for s in (-1, 1):
            P["upholstery"].append(pc.box(f"sks{s}", (0.012, D + 0.004, top - 0.012), (s * (W / 2 + 0.008), 0, 0.012 + (top - 0.012) / 2), 0.003, 2))
        if kick:
            for s in (-1, 1):
                for y in (yf - 0.008, yb + 0.008):
                    P["upholstery"].append(pc.box(f"kick{s}{y:.2f}", (0.10, 0.008, top - 0.02), (s * (W / 2 - 0.05), y - 0.004 * (1 if y > 0 else -1) * -1 + (0.012 if y > 0 else -0.012), 0.012 + (top - 0.02) / 2), 0.002, 2))
        _legs(P, "bun", W, D, 0.012, inset=0.06)
    # ---- legs
    if base in ("legs", "frame"):
        _legs(P, leg, W, D, zb, inset=0.06 if leg not in ("sled", "xframe") else 0.08, r=leg_r)
    # ---- extras
    if pillows:
        for k in range(pillows):
            x = -iw / 2 + iw * (k + 0.5) / pillows + rng.uniform(-0.02, 0.02)
            P[pillow_slot].append(_pillow(f"pil{k}", pillow_s, pillow_s, 0.15, (x, yb - bdepth - 0.02, seat_h + pillow_s / 2 - 0.02), tilt=74 + rng.uniform(-4, 4), yaw=rng.uniform(-6, 6)))
    if bolsters:
        R = 0.10
        for s in (-1, 1):
            x0 = s * (iw / 2 - 0.30); x1 = s * (iw / 2 - 0.02)
            P["accent"].append(pc.tube(f"blst{s}", [(x0, yf + sd * 0.55, seat_h + R - 0.01), (x1, yf + sd * 0.55, seat_h + R - 0.01)], [R, R], 28))
            for x in (x0, x1):
                P["accent"].append(pc.sphere(f"blc{s}{x:.2f}", R * 0.97, (x, yf + sd * 0.55, seat_h + R - 0.01), 18, (0.25, 1, 1)))
    if nailheads:                                                 # brass studs round the arm fronts and the seat rail
        for s in (-1, 1) if aw > 0 else ():
            xo, xi = s * W / 2, s * (W / 2 - aw)
            for z in np.arange(zbody0 + 0.03, arm_h - 0.03, 0.025):
                P["metal"].append(pc.sphere(f"nh{s}{z:.3f}", 0.0055, ((xo + xi) / 2, yf - 0.004, z), 8))
        for x in np.arange(-xb / 2 + 0.02, xb / 2 - 0.01, 0.026):
            P["metal"].append(pc.sphere(f"nr{x:.3f}", 0.0055, (x, yf - 0.006, zbody0 + 0.025), 8))
    if fringe:                                                    # bullion fringe hanging off the seat rail
        for x in np.arange(-W / 2 + 0.01, W / 2 - 0.005, 0.012):
            P["accent"].append(pc.tube(f"fr{x:.3f}", [(x, yf - 0.012, zbody0 + 0.01), (x + 0.002, yf - 0.014, max(0.01, zbody0 - 0.06))], [0.0035, 0.003], 6))
    if tassels:
        for s in (-1, 1):
            P["accent"] += _tassel(f"tas{s}", s * (W / 2 - 0.02), yf - 0.02, arm_h - 0.02, 0.08, 12, 0.012, seed=s + 3) if aw > 0 else []
    for k in P:
        for o in P[k]:
            for p in o.data.polygons: p.use_smooth = True
    return {k: v for k, v in P.items() if v}
