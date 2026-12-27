"""Parametric sofa kit (batches 22-24: one sofa for each of the site's 101 styles).

One composer, sofa(), builds an upholstered sofa from named parts, so each style is a recipe:
  arm   : none | track | slope | roll | scroll | flare | pad | shelter | bolster | wood | cane | block | round
  back  : loose | tight | tufted | channel | camel | arch (pointed / cusped) | scatter | cane | slat | spindle | low | wing | buttoned
  carve : baroque | rococo | nouveau | gothic | mughal: exposed carved show-wood (crest, frame moulding,
          arm fronts, apron, tracery or finials) in slot 'wood' 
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
            x = s * (W / 2 + 0.016)                               # campaign X ends stand proud of the frame
            yf2, yb2 = -D / 2 + 0.05, D / 2 - 0.05
            for k, (a, b) in enumerate(((yf2, yb2), (yb2, yf2))):
                P["wood"].append(pc.tube(f"x{s}{k}", [(x, a, 0.02), (x, b, h + 0.035)], [0.021, 0.021], 14))
            P["wood"].append(pc.sphere(f"xb{s}", 0.03, (x, 0.0, (h + 0.055) / 2), 16, (0.7, 1, 1)))   # turned boss at the crossing
            for y in (yf2, yb2):
                P["wood"].append(pc.box(f"xf{s}{y:.2f}", (0.05, 0.05, 0.03), (x, y, 0.015), 0.006, 2))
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
    elif kind == "arch":                                          # pointed (gothic) or cusped (Mughal) top line
        pts = [(-xw / 2, zb)] + [(x, _arch_z(x, xw, H, camel, wing)) for x in np.linspace(-xw / 2, xw / 2, 121)] + [(xw / 2, zb)]
        U.append(pc.extrude("back", _soft(Polygon(pts), 0.01), bt, "XZ", yb - bt / 2, bevel=min(soft, 0.02)))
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


def _arch_z(x, xw, H, rise, kind):
    """Top line of an arched back: kind 'pointed' (two arcs meeting at a point, squashed to `rise`)
    or 'cusped' (the same with a row of lobes cut along it, as in a Mughal multifoil arch)."""
    half = xw / 2; Hs = H - rise
    span = 0.62 * half                                            # the arch rises over the middle of the back
    t = abs(x) / span
    z = Hs + (rise * (1 - t) ** 0.75 if t < 1 else 0.0)            # convex sides meeting at a point
    if kind == "cusped" and t < 1:
        nl = 3                                                    # lobes each side of the apex
        u = t * nl
        z -= 0.03 * (1 - abs(math.sin(math.pi * u)) ** 0.6) * (1 if u > 0.5 else 0)
    return z


def _top_line(back, x, xw, H, camel, arch):
    if back == "camel": return H - camel + camel * math.cos(math.pi * x / xw) ** 2
    if back == "arch": return _arch_z(x, xw, H, camel, arch)
    if back == "loose": return H - 0.15
    return H


def _spiral(cx, cz, y, r0, turns=1.25, s=1, a0=0.0, n=40):
    """Volute (C-scroll end) in the XZ plane, centre (cx, cz), radius shrinking inward."""
    pts = []
    for i in range(n):
        f = i / (n - 1); a = a0 + s * 2 * math.pi * turns * f; r = r0 * (1 - 0.72 * f)
        pts.append((cx + r * math.cos(a), y, cz + r * math.sin(a)))
    return pts


def _finial(P, sl, n, x, y, z, kind, r=0.03):
    if kind == "spire":                                           # gothic crocketed spire
        P[sl].append(pc.lathe(n, [(0, 0), (r, 0), (r, 0.02), (r * 0.75, 0.03), (0.0, 0.16)], 4, rot_deg=45)); o = P[sl][-1]
        o.location = (x, y, z); pc.apply_tf(o)
        for k, zz in enumerate((0.05, 0.09, 0.125)):
            for a in range(4):
                rr = r * 0.75 * (1 - zz / 0.16) + 0.006
                P[sl].append(pc.sphere(f"{n}c{k}{a}", 0.009, (x + rr * math.cos(a * math.pi / 2), y + rr * math.sin(a * math.pi / 2), z + zz), 8))
    elif kind == "onion":                                         # Mughal onion dome on a collar
        prof = [(0, 0), (r * 0.8, 0), (r * 0.8, 0.012), (r * 0.55, 0.02), (r * 1.15, 0.045), (r * 1.2, 0.06), (r * 0.9, 0.085), (r * 0.35, 0.11), (r * 0.12, 0.13), (0.004, 0.16), (0, 0.165)]
        P[sl].append(pc.lathe(n, prof, 24)); o = P[sl][-1]; o.location = (x, y, z); pc.apply_tf(o)
    else:
        P[sl].append(pc.sphere(n, r, (x, y, z + r), 16))


def _showwood(P, carve, W, D, H, aw, zb, seat_h, bt, back, camel, arch, arm, arm_h, leg_h):
    """Exposed carved show-wood (slot 'wood'): a moulding following the back's top line and sides,
    a carved crest, carved arm fronts and a shaped seat apron. carve: baroque | rococo | nouveau |
    gothic | mughal. Original compositions in the manner of each period, not copies of a piece."""
    if not carve: return
    Wd = P["wood"]; yb, yf = D / 2, -D / 2
    xw = (W - 2 * aw) + (0.02 if aw > 0 else 0)
    yfr = yb - bt + 0.006                                          # just proud of the back's front face
    xs = np.linspace(-xw / 2 + 0.01, xw / 2 - 0.01, 81)
    top = [(x, yfr, _top_line(back, x, xw, H, camel, arch) - 0.012) for x in xs]
    rm = {"baroque": 0.024, "rococo": 0.018, "nouveau": 0.016, "gothic": 0.022, "mughal": 0.02}[carve]
    # moulding: top line and down both sides to the arm tops
    zarm = arm_h if aw > 0 else seat_h + 0.05
    frame = [(xs[0], yfr, zarm)] + top + [(xs[-1], yfr, zarm)]
    Wd.append(pc.tube("swtop", frame, [rm] * len(frame), 14))
    ztop = _top_line(back, 0.0, xw, H, camel, arch)
    if carve in ("baroque", "rococo"):
        # crest: scalloped shell on a fan of ribs, flanked by C-scrolls
        sh = 0.13 if carve == "baroque" else 0.10
        sw = 0.16 if carve == "baroque" else 0.12
        tilt = 0.0 if carve == "baroque" else 0.18                # rococo: asymmetric
        nlob = 9
        pts = [(0, -0.01)]
        for i in range(nlob * 8 + 1):
            a = math.pi * i / (nlob * 8); lob = 1 - 0.12 * abs(math.sin(nlob * a))
            pts.append((sw * lob * math.cos(a + tilt * math.sin(a)), sh * lob * math.sin(a)))
        shell = Polygon(pts).buffer(0)
        o = pc.extrude("shell", shell, 0.03, "XZ", 0.0, bevel=0.008); o.location = (0, yfr - 0.005, ztop - 0.04); pc.apply_tf(o); Wd.append(o)
        for i in range(nlob):
            a = math.pi * (i + 0.5) / nlob
            Wd.append(pc.tube(f"rib{i}", [(0, yfr - 0.022, ztop - 0.04), (sw * 0.9 * math.cos(a), yfr - 0.022, ztop - 0.04 + sh * 0.9 * math.sin(a))], [0.007, 0.004], 8))
        for sx in (-1, 1):
            c = _spiral(sx * (sw + 0.05), ztop - 0.01, yfr - 0.006, 0.05 if carve == "baroque" else 0.04, 1.2, -sx, math.pi / 2 if sx > 0 else math.pi / 2)
            Wd.append(pc.tube(f"cs{sx}", c, list(np.linspace(0.014, 0.006, len(c))), 10))
            # acanthus leaf trailing along the top rail
            lx = [sx * (sw + 0.10 + 0.05 * i) for i in range(6 if carve == "baroque" else 4)]
            for i, x0 in enumerate(lx):
                z0 = _top_line(back, x0, xw, H, camel, arch)
                Wd.append(pc.sphere(f"ac{sx}{i}", 0.026 - 0.003 * i, (x0, yfr - 0.004, z0 - 0.004), 12, (1.6, 0.6, 0.8)))
        # carved arm fronts: console with a volute at the top and a leaf drop
        if aw > 0:
            for sx in (-1, 1):
                xa = sx * (W / 2 - aw * 0.45)
                Wd.append(pc.tube(f"con{sx}", [(xa, yf - 0.004, leg_h + 0.02), (xa, yf - 0.012, (leg_h + arm_h) / 2), (xa, yf - 0.006, arm_h - 0.07)], [0.022, 0.016, 0.02], 12))
                c = [(xa + p[0] - 0, yf - 0.01, p[2]) for p in _spiral(0.0, arm_h - 0.05, 0, 0.045, 1.25, sx, -math.pi / 2)]
                Wd.append(pc.tube(f"cv{sx}", c, list(np.linspace(0.016, 0.007, len(c))), 10))
        # seat apron: scalloped lower edge with a central shell drop
        za = leg_h + 0.07
        xe = W / 2 - 0.06
        n_ = 161; xa_ = np.linspace(-xe, xe, n_)
        drop = 0.10 if carve == "baroque" else 0.075
        bot = []
        for x in xa_:
            sc = 0.022 * abs(math.sin(math.pi * x / (0.18 if carve == "baroque" else 0.24)))
            ser = 0.0 if carve == "baroque" else 0.02 * math.sin(2 * math.pi * x / (2 * xe))
            d = drop * math.exp(-(x / 0.10) ** 2)
            bot.append((x, leg_h - 0.01 - sc - d + ser))
        poly = Polygon([(-xe, za)] + bot + [(xe, za)]).buffer(0)
        Wd.append(pc.extrude("apron", poly, 0.03, "XZ", yf + 0.012, bevel=0.006))
        for i, x0 in enumerate((-0.05, 0.0, 0.05)):                        # gadrooned drop
            Wd.append(pc.sphere(f"dr{i}", 0.022, (x0, yf - 0.002, leg_h - 0.05 - (0.02 if x0 == 0 else 0)), 12, (0.8, 0.6, 1.3)))
    elif carve == "nouveau":
        # whiplash lines: from each lower corner of the back a long S-curve rising to a bud at the crest
        for sx in (-1, 1):
            pts = []
            for i in range(60):
                f = i / 59
                x = sx * (xw / 2 - 0.05) * (1 - f) ** 1.3
                z = seat_h + 0.05 + (ztop - seat_h - 0.12) * f + 0.06 * math.sin(2.6 * math.pi * f) * (1 - f)
                pts.append((x + sx * 0.04 * math.sin(3 * math.pi * f), yfr - 0.004, z))
            Wd.append(pc.tube(f"wl{sx}", pts, list(np.linspace(0.013, 0.006, len(pts))), 10))
            # a second, shorter tendril
            pts2 = [(sx * (0.08 + 0.35 * f), yfr - 0.004, ztop - 0.05 - 0.10 * f + 0.04 * math.sin(2 * math.pi * f)) for f in np.linspace(0, 1, 30)]
            Wd.append(pc.tube(f"wt{sx}", pts2, list(np.linspace(0.009, 0.004, 30)), 8))
            # arm front: whiplash descending from the arm rail to the leg
            if arm in ("wood", "cane"):
                xa = sx * (W / 2 - 0.025)
                ap = [(xa - sx * 0.03 * math.sin(math.pi * f * 2.2), yf + 0.02, arm_h - 0.03 - (arm_h - leg_h - 0.02) * f) for f in np.linspace(0, 1, 30)]
                Wd.append(pc.tube(f"wa{sx}", ap, list(np.linspace(0.014, 0.02, 30)), 10))
        bud = [(0, 0), (0.016, 0.0), (0.03, 0.03), (0.026, 0.07), (0.012, 0.10), (0.0, 0.115)]
        Wd.append(pc.lathe("bud", bud, 20)); o = Wd[-1]; o.location = (0, yfr - 0.01, ztop - 0.03); pc.apply_tf(o)
        for sx in (-1, 1):                                        # two leaves either side of the bud
            Wd.append(pc.sphere(f"lf{sx}", 0.035, (sx * 0.045, yfr - 0.008, ztop - 0.01), 12, (1.4, 0.35, 0.55)))
    elif carve == "gothic":
        # posts with spires at the back corners and the arm fronts, lancet tracery on the back face
        Hs = H - camel
        for sx in (-1, 1):
            xp = sx * (W / 2 - 0.035)
            Wd.append(pc.box(f"gp{sx}", (0.07, 0.07, Hs + 0.04 - zb), (xp, yb - 0.05, zb + (Hs + 0.04 - zb) / 2), 0.004, 2))
            _finial(P, "wood", f"gs{sx}", xp, yb - 0.05, Hs + 0.04, "spire", 0.035)
            if aw > 0:
                Wd.append(pc.box(f"gf{sx}", (0.06, 0.06, arm_h + 0.03 - leg_h), (xp, yf + 0.03, leg_h + (arm_h + 0.03 - leg_h) / 2), 0.004, 2))
                _finial(P, "wood", f"gfs{sx}", xp, yf + 0.03, arm_h + 0.03, "spire", 0.03)
        iw = xw - 0.06; nl = 3; lw = iw / nl
        for k in range(nl):
            cx = -iw / 2 + lw * (k + 0.5); hw = lw * 0.32
            z0 = seat_h + 0.06; z1 = _top_line(back, cx, xw, H, camel, arch) - 0.16
            pts = [(cx - hw, yfr - 0.004, z0), (cx - hw, yfr - 0.004, z1)]
            for a in np.linspace(0, 1, 21):                       # pointed lancet head
                xx_ = -hw + 2 * hw * a; tt = abs(xx_) / hw
                pts.append((cx + xx_, yfr - 0.004, z1 + 0.15 * (1 - tt) ** 0.7))
            pts += [(cx + hw, yfr - 0.004, z1), (cx + hw, yfr - 0.004, z0), (cx - hw, yfr - 0.004, z0)]
            Wd.append(pc.tube(f"lan{k}", pts, [0.011] * len(pts), 8))
            Wd.append(pc.tube(f"mul{k}", [(cx, yfr - 0.004, z0), (cx, yfr - 0.004, z1 + 0.03)], [0.008, 0.008], 8))
            # trefoil above the mullion
            for a in range(3):
                th = math.pi / 2 + a * 2 * math.pi / 3
                c = [(cx + 0.028 * math.cos(th) + 0.02 * math.cos(t), yfr - 0.004, z1 + 0.045 + 0.028 * math.sin(th) + 0.02 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 16)]
                Wd.append(pc.tube(f"tf{k}{a}", c, [0.005] * 16, 6))
    elif carve == "mughal":
        # inner cusped arch (mihrab-like) outline on the back, onion-topped posts at the arm fronts and back corners
        iw = xw * 0.62; Hi = ztop - 0.12
        pts = [(-iw / 2, yfr - 0.004, seat_h + 0.06)]
        for x in np.linspace(-iw / 2, iw / 2, 81):
            pts.append((x, yfr - 0.004, _arch_z(x, iw, Hi, camel * 0.9, "cusped")))
        pts.append((iw / 2, yfr - 0.004, seat_h + 0.06))
        Wd.append(pc.tube("mih", pts, [0.012] * len(pts), 10))
        for sx in (-1, 1):
            Wd.append(pc.tube(f"mihs{sx}", [(sx * iw / 2 * 0.5, yfr - 0.004, seat_h + 0.06), (sx * iw / 2 * 0.5, yfr - 0.004, Hi - camel * 0.3)], [0.008, 0.008], 8))
            for (xp, yp, z0, z1) in ((sx * (W / 2 - 0.035), yf + 0.03, leg_h, arm_h + 0.02), (sx * (W / 2 - 0.035), yb - 0.05, zb, H - camel + 0.02)):
                Wd.append(pc.tube(f"mp{sx}{yp:.2f}", [(xp, yp, z0), (xp, yp, (z0 + z1) / 2), (xp, yp, z1)], [0.024, 0.02, 0.024], 16))
                for zz in (z0 + 0.03, z1 - 0.01):
                    Wd.append(pc.cyl(f"mr{sx}{yp:.2f}{zz:.2f}", 0.03, 0.014, (xp, yp, zz), 20))
                _finial(P, "wood", f"mo{sx}{yp:.2f}", xp, yp, z1, "onion", 0.03)
        _finial(P, "wood", "mcrest", 0.0, yfr - 0.01, ztop - 0.03, "onion", 0.028)


# ------------------------------------------------------------------ composer
def sofa(W=2.20, D=0.92, H=0.80, seat_h=0.44, seat_t=0.14,
         arm="track", arm_w=0.16, arm_h=0.62,
         back="loose", back_t=0.18, back_n=None,
         seat="cushions", seat_n=None,
         base="legs", leg="taper", leg_h=0.12, leg_r=0.022, plinth_h=0.10, plinth_inset=0.04,
         soft=0.03, tuft_n=8, camel=0.10, wing=False,
         pillows=0, pillow_s=0.46, pillow_slot="accent", bolsters=False, nailheads=False, fringe=False, tassels=False,
         skirt_h=0.0, kick=False, welt_accent=False, seed=5,
         carve=None, arch="pointed", plinth_blocks=1, tassel_l=0.08):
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
        if plinth_blocks <= 1:
            pw.append(pc.box("plinth", (W - 2 * plinth_inset, D - 2 * plinth_inset, plinth_h), (0, 0.0, plinth_h / 2), 0.004, 2))
        else:                                                     # dressed stone blocks with 6 mm joints
            L = W - 2 * plinth_inset; bl = (L - 0.006 * (plinth_blocks - 1)) / plinth_blocks
            for k in range(plinth_blocks):
                x = -L / 2 + bl / 2 + k * (bl + 0.006)
                pw.append(pc.box(f"plinth{k}", (bl, D - 2 * plinth_inset, plinth_h), (x, 0.0, plinth_h / 2), 0.008, 3))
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
    awb = aw if arm not in ("wood", "cane") else (0.05 if back in ("camel", "arch") else 0.0)   # shaped backs sit between the rear posts
    _back(P, back, W, D, H, awb, zbody0, seat_h, back_t, soft, n, camel, arch if back == "arch" else wing, tuft_n, pillows)
    _showwood(P, carve, W, D, H, awb, zbody0, seat_h, back_t, back, camel, arch, arm, arm_h, zb)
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
            if aw <= 0: continue
            if arm == "bolster":                                  # hang from the centre of the bolster's front end
                rr = aw / 2
                P["accent"] += _tassel(f"tas{s}", s * (W / 2 - aw / 2), yf + 0.03 - rr * 0.25 - 0.01, zd + rr - 0.01, tassel_l, 18, 0.006 + tassel_l * 0.12, seed=s + 3)
            else:
                P["accent"] += _tassel(f"tas{s}", s * (W / 2 - 0.02), yf - 0.02, arm_h - 0.02, tassel_l, 12, 0.006 + tassel_l * 0.08, seed=s + 3)
    for k in P:
        for o in P[k]:
            for p in o.data.polygons: p.use_smooth = True
    return {k: v for k, v in P.items() if v}
