"""Procedural bohemian living-room pieces (batch 07). Every function returns {slot: [objects]}
in metres, Z up, front -Y, wall (back) at +Y; build_item.py assigns materials and normalises.
Designs are original to this library; sizes follow typical rattan / cane / jute products sold
in Saudi Arabia (IKEA KSA, H&M Home, Zara Home, local rattan workshops)."""
import bpy, bmesh, math
import numpy as np
from mathutils import Vector
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity
import proc_common as pc
from bedroom import _leg, _knob


# ================================================================ helpers
def _vessel(name, outer, t, segs=96, smooth=60):
    """Open vessel from an outer profile [(r, z), ...] (bottom to rim, r > 0): rounded lip,
    inner wall offset by t, closed base. Normals out (up the outside, down the inside)."""
    r_top, z_top = outer[-1]
    inner = [(max(r - t, 0.002), z) for r, z in reversed(outer[1:])]
    inner[-1] = (max(outer[0][0] - t, 0.002), outer[0][1] + t)
    prof = [(0, outer[0][1])] + outer + [(r_top - t / 2, z_top + t * 0.45)] + inner + [(0, outer[0][1] + t)]
    return pc.lathe(name, prof, segs=segs, smooth_angle=smooth)


def _shell(name, outer, t, segs=96, smooth=60):
    """Open both ends (lamp shades, drums): outer up, inner down, rolled edges."""
    inner = [(r - t, z) for r, z in reversed(outer)]
    prof = outer + [(outer[-1][0] - t / 2, outer[-1][1] + t * 0.4)] + inner + [(outer[0][0] - t / 2, outer[0][1] - t * 0.4), outer[0]]
    return pc.lathe(name, prof, segs=segs, smooth_angle=smooth)


def _cord(name, z0, z1, r=0.0035):
    return pc.cyl(name, r, z1 - z0, (0, 0, z0), 12, 0.0)


def _canopy(name, zc, r=0.06, h=0.03):
    return pc.lathe(name, [(0, zc), (r, zc), (r, zc - h + 0.004), (r - 0.004, zc - h), (0, zc - h)], segs=48)


def _tassel(name, x, y, z, L=0.07, n=12, r_head=0.010, seed=0):
    """Tassel: wrapped head (squashed sphere) and a bundle of loose cord ends below it."""
    rng = np.random.default_rng(seed)
    out = [pc.sphere(f"{name}_head", r_head, (x, y, z - r_head * 0.8), 16, (1, 1, 1.5))]
    for k in range(n):
        a = 2 * math.pi * k / n; rr = r_head * 0.55
        x0, y0 = x + rr * math.cos(a), y + rr * math.sin(a)
        sp = 0.25 + 0.15 * rng.random()
        pts = [(x0, y0, z - r_head * 2.0), (x0 + sp * rr * math.cos(a), y0 + sp * rr * math.sin(a), z - r_head * 2 - L * 0.5),
               (x0 + 1.6 * sp * rr * math.cos(a), y0 + 1.6 * sp * rr * math.sin(a), z - r_head * 2 - L * (0.9 + 0.2 * rng.random()))]
        out.append(pc.tube(f"{name}_c{k}", pts, [0.0014, 0.0014, 0.0012], 6))
    return out


# ================================================================ SEATING
def chair_cane(W=0.64, D=0.70, H=0.80, seat_h=0.44, arm_h=0.64):
    """Cane lounge armchair: solid-oak frame with rounded rails, Vienna cane seat and back
    panels, open arms on turned supports."""
    P = {"frame": [], "cane": []}
    rt, rh = 0.032, 0.045                       # seat rail thickness / height
    zt = seat_h - 0.012                         # rail top
    SW, SD = W - 0.06, D - 0.12
    ys = -0.03                                  # seat centre (back posts behind it)
    for nm, sz, loc in (("rail_f", (SW, rt, rh), (0, ys - SD / 2 + rt / 2, zt - rh / 2)),
                        ("rail_b", (SW, rt, rh), (0, ys + SD / 2 - rt / 2, zt - rh / 2)),
                        ("rail_l", (rt, SD - 2 * rt - 0.001, rh), (-SW / 2 + rt / 2, ys, zt - rh / 2)),
                        ("rail_r", (rt, SD - 2 * rt - 0.001, rh), (SW / 2 - rt / 2, ys, zt - rh / 2))):
        P["frame"].append(pc.box(nm, sz, loc, 0.006, 3))
    P["cane"].append(pc.box("seat_cane", (SW - 2 * rt - 0.002, SD - 2 * rt - 0.002, 0.004), (0, ys, zt - 0.014), 0.0005, 1))
    zb = zt - rh
    for sx in (-1, 1):                          # front legs: under the rail, 0.5 mm reveal
        P["frame"].append(_leg(f"legf{sx}", sx * (SW / 2 - 0.022), ys - SD / 2 + 0.022, zb - 0.0005, 0.019, 0.014))
    yb = ys + SD / 2 + 0.024                     # rear posts behind the back rail, raked back
    for sx in (-1, 1):
        x = sx * (SW / 2 - 0.022)
        P["frame"].append(pc.tube(f"post{sx}", [(x, yb - 0.02, 0.0), (x, yb, zb), (x, yb + 0.03, seat_h + 0.12), (x, yb + 0.075, H - 0.02)],
                                  [0.017, 0.019, 0.019, 0.017], 16))
    # back: curved top rail + lower rail between the posts, cane panel between them
    zl, zu = seat_h + 0.10, H - 0.07
    ybl, ybu = yb + 0.022, yb + 0.068
    span = SW - 0.044 - 2 * 0.019 - 0.002
    for nm, z, y in (("back_lo", zl, ybl), ("back_hi", zu, ybu)):
        P["frame"].append(pc.tube(nm, [(-span / 2, y, z), (0, y + 0.012, z), (span / 2, y, z)], [0.016] * 3, 16))
    pan = Polygon([(-span / 2 + 0.004, zl + 0.017), (span / 2 - 0.004, zl + 0.017), (span / 2 - 0.004, zu - 0.017), (-span / 2 + 0.004, zu - 0.017)])
    cp = pc.extrude("back_cane", pan, 0.004, "XZ", 0.0)
    cp.rotation_euler = (math.atan2(ybu - ybl, zu - zl), 0, 0); cp.location = (0, 0, 0); pc.apply_tf(cp)
    # shift panel so its centre lies on the rake line between the rails
    zc = (zl + zu) / 2; yc = (ybl + ybu) / 2 + 0.006
    cur = sum((v.co for v in cp.data.vertices), Vector()) / len(cp.data.vertices)
    for v in cp.data.vertices: v.co += Vector((0, yc - cur.y, zc - cur.z))
    P["cane"].append(cp)
    # arms: front support + armrest running back to the post
    for sx in (-1, 1):
        x = sx * (SW / 2 - 0.022)
        P["frame"].append(pc.tube(f"armsup{sx}", [(x, ys - SD / 2 + 0.03, zt + 0.0005), (x, ys - SD / 2 + 0.035, arm_h - 0.018)], [0.014, 0.012], 14))
        P["frame"].append(pc.tube(f"arm{sx}", [(x, ys - SD / 2 + 0.0, arm_h), (x + sx * 0.012, ys, arm_h + 0.01), (x, yb + 0.03 - 0.021, seat_h + 0.2 + 0.01)],
                                  [0.02, 0.02, 0.016], 16))
    return P


def egg_chair(R=0.46, Hs=1.22, z0=0.40, base_r=0.34):
    """Hanging rattan egg chair on a powder-coated steel stand: woven shell with a front
    opening, round seat cushion and back cushion; stand with base disc, C-post and chain."""
    P = {"rattan": [], "metal": [], "cushion": []}
    zc = z0 + Hs / 2
    prof = [(0, z0)]
    for a in np.linspace(-math.pi / 2, math.pi / 2, 33)[1:-1]:
        k = 1.0 + 0.10 * math.sin(a)            # wider at the top (egg)
        prof.append((R * math.cos(a) * (0.92 + 0.08 * k), zc + Hs / 2 * math.sin(a)))
    prof.append((0, z0 + Hs))
    sh = pc.lathe("egg", prof, segs=72, smooth_angle=70)
    so = sh.modifiers.new("sol", "SOLIDIFY"); so.thickness = 0.018; so.offset = -1; so.use_even_offset = True
    pc.apply_mods(sh)
    cut = pc.cyl("opening", 1.0, 0.9, (0, 0, 0), 96, 0.0)
    cut.scale = (0.33, 0.46, 1.0); cut.rotation_euler = (math.radians(90), 0, 0); cut.location = (0, -0.05, zc + 0.10)
    pc.apply_tf(cut)
    m = sh.modifiers.new("open", "BOOLEAN"); m.object = cut; m.operation = "DIFFERENCE"; m.solver = "EXACT"
    pc.apply_mods(sh); bpy.data.objects.remove(cut, do_unlink=True)
    P["rattan"].append(sh)
    # rim: rolled rattan edge around the opening approximated by a tube along the cut outline
    rim = []
    for a in np.linspace(0, 2 * math.pi, 73):
        x, z = 0.33 * math.cos(a), zc + 0.10 + 0.46 * math.sin(a)
        rr2 = max(R * R * 0.985 - x * x - max(0, (z - zc) / (Hs / 2)) ** 2 * 0.0, 0.0)
        # y on the outer ellipsoid at (x, z)
        sz = (z - zc) / (Hs / 2)
        rad = R * math.sqrt(max(1 - sz * sz, 0.0)) * (0.92 + 0.08 * (1 + 0.10 * sz))
        y = -math.sqrt(max(rad * rad - x * x, 0.0)) + 0.009
        rim.append((x, y, z))
    P["rattan"].append(pc.tube("rim", rim, [0.013] * len(rim), 12, cap=False))
    # cushions
    zs = z0 + 0.16
    seat = pc.lathe("seat", [(0, zs), (0.27, zs), (0.31, zs + 0.03), (0.31, zs + 0.07), (0.27, zs + 0.10), (0, zs + 0.10)], segs=64, smooth_angle=80)
    seat.location = (0, -0.02, 0); pc.apply_tf(seat)
    P["cushion"].append(seat)
    P["cushion"].append(pc.sphere("back", 1.0, (0, 0.22, zs + 0.38), 32, (0.27, 0.09, 0.26)))
    # stand
    yp = base_r - 0.06
    P["metal"].append(pc.lathe("base", [(0, 0), (base_r, 0), (base_r, 0.012), (base_r - 0.03, 0.03), (0.05, 0.035), (0, 0.035)], segs=96))
    top = z0 + Hs + 0.33
    path = [(0, yp, 0.03), (0, yp + 0.02, 0.8), (0, yp + 0.03, top - 0.45)]
    for a in np.linspace(0, math.pi / 2, 10)[1:]:
        path.append((0, yp + 0.03 - (yp + 0.03) * math.sin(a), top - 0.45 + 0.45 * math.sin(a) * 0.9 + 0.045 * (1 - math.cos(a))))
    path[-1] = (0, 0, top)
    P["metal"].append(pc.tube("post", path, [0.024] * len(path), 20))
    P["metal"].append(pc.tube("hook", [(0, 0, top), (0, 0, top - 0.06)], [0.008, 0.008], 12))
    # chain: alternating links (squashed tori) from the hook to the shell top
    z = top - 0.06; k = 0
    while z - 0.05 > z0 + Hs + 0.01:
        lk = pc.tube(f"link{k}", [(0.012 * math.cos(a), 0, z - 0.025 + 0.022 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 17)], [0.0035] * 17, 8, cap=False)
        if k % 2: lk.rotation_euler = (0, 0, math.radians(90)); pc.apply_tf(lk)
        P["metal"].append(lk); z -= 0.038; k += 1
    P["metal"].append(pc.lathe("cap", [(0, z0 + Hs + 0.03), (0.05, z0 + Hs - 0.004), (0, z0 + Hs - 0.004)], segs=32))
    return P


def pouf_braided(D=0.50, H=0.38, r=0.0125):
    """Hand-braided jute pouf: one continuous rope coiled up the side and spiralled across
    the top, over a firm cylindrical core."""
    P = {"rope": []}
    R = D / 2; p = 2 * r + 0.0008; spt = 48
    rc = R - r
    turns = (H - 2 * r) / p
    pts = []
    n = int(turns * spt)
    for i in range(n + 1):
        a = 2 * math.pi * i / spt
        pts.append((rc * math.cos(a), rc * math.sin(a), r + p * i / spt))
    a0 = 2 * math.pi * n / spt; zt = pts[-1][2]
    rr, i = rc, 1
    while rr > 1.4 * r:
        rr = rc - p * i / spt
        a = a0 + 2 * math.pi * i / spt
        pts.append((rr * math.cos(a), rr * math.sin(a), zt)); i += 1
    P["rope"].append(pc.tube("coil", pts, [r] * len(pts), 10))
    P["rope"].append(pc.cyl("core", rc - r - 0.0008, zt - 0.002, (0, 0, 0.001), 64, 0.0))
    return P


def side_table_rattan(D=0.42, H=0.50, top_t=0.028):
    """Woven seagrass drum side table with a slight waist and a solid-oak top."""
    P = {"rattan": [], "top": []}
    R = D / 2
    prof = [(0, 0.004), (R - 0.01, 0.004), (R, 0.014)]
    for z in np.linspace(0.03, H - top_t - 0.012, 10):
        prof.append((R * (1 - 0.07 * math.sin(math.pi * z / (H - top_t))), z))
    prof += [(R - 0.006, H - top_t - 0.0005), (0, H - top_t - 0.0005)]
    P["rattan"].append(pc.lathe("drum", prof, segs=96, smooth_angle=50))
    P["top"].append(pc.lathe("top", [(0, H - top_t), (R + 0.012, H - top_t), (R + 0.018, H - top_t + 0.008), (R + 0.018, H - 0.006), (R + 0.012, H), (0, H)], segs=96, smooth_angle=40))
    return P


def ladder_shelf(W=0.62, H=1.80, Db=0.42, shelves=(0.30, 0.70, 1.10, 1.48)):
    """Leaning ladder shelf: two raked oak rails against the wall, four shelves that get
    shallower towards the top, each with a low back lip."""
    P = {"wood": []}
    rr = 0.021
    yf, yw = -Db / 2 + 0.03, Db / 2 - rr       # rail at the floor / at the wall
    def yr(z): return yf + (yw - yf) * z / H
    for sx in (-1, 1):
        x = sx * (W / 2 - rr)
        P["wood"].append(pc.tube(f"rail{sx}", [(x, yf, 0.0), (x, yw, H)], [rr, rr], 20))
    bw = W - 4 * rr - 0.002
    for k, z in enumerate(shelves):
        y0 = yr(z) - 0.02; y1 = Db / 2 - 0.002
        P["wood"].append(pc.box(f"shelf{k}", (bw, y1 - y0, 0.018), (0, (y0 + y1) / 2, z), 0.002, 2))
        P["wood"].append(pc.box(f"lip{k}", (bw, 0.014, 0.05), (0, y1 - 0.007, z + 0.009 + 0.025 + 0.0005), 0.002, 2))
    return P


def media_cane(W=1.60, D=0.42, H=0.60, leg_h=0.16, n=4):
    """Low media console: oak case on tapered legs, four doors with oak frames and Vienna
    cane panels, round oak knobs; cable cut-outs at the back (not modelled)."""
    P = {"body": [], "frame": [], "cane": [], "handle": []}
    ch = H - leg_h
    P["body"].append(pc.box("case", (W, D - 0.02, ch), (0, 0.01, leg_h + ch / 2), 0.004, 3))
    for sx in (-1, 1):
        for sy in (-1, 1):
            P["body"].append(_leg(f"leg{sx}{sy}", sx * (W / 2 - 0.07), sy * (D / 2 - 0.08), leg_h - 0.0005, 0.022, 0.014))
    gap = 0.003; dw = (W - 0.04 - gap * (n - 1)) / n; dh = ch - 0.04
    yd = -(D - 0.02) / 2 + 0.01 - 0.001 - 0.009          # door centre plane, 1 mm reveal to the case
    for k in range(n):
        cx = -W / 2 + 0.02 + dw / 2 + k * (dw + gap)
        ring = sbox(-dw / 2, 0, dw / 2, dh).difference(sbox(-dw / 2 + 0.05, 0.05, dw / 2 - 0.05, dh - 0.05))
        fr = pc.extrude(f"door{k}", ring, 0.018, "XZ", 0.0, bevel=0.002); fr.location = (cx, yd, leg_h + 0.02); pc.apply_tf(fr)
        P["frame"].append(fr)
        cn = pc.extrude(f"cane{k}", sbox(-dw / 2 + 0.051, 0.051, dw / 2 - 0.051, dh - 0.051), 0.004, "XZ", 0.0)
        cn.location = (cx, yd + 0.002, leg_h + 0.02); pc.apply_tf(cn); P["cane"].append(cn)
        kx = cx + (dw / 2 - 0.03) * (1 if k % 2 == 0 else -1)
        P["handle"].append(_knob(f"knob{k}", kx, yd - 0.009, leg_h + 0.02 + dh / 2))
    return P


def blanket_ladder(W=0.46, H=1.65, lean=0.22):
    """Leaning bamboo-look blanket ladder (solid oak, round rails and rungs) with a
    mud-cloth throw folded over the third rung, fringed ends."""
    P = {"wood": [], "fabric": [], "rope": []}
    rr, rg = 0.018, 0.012
    yf, yw = -lean / 2, lean / 2
    def yr(z): return yf + (yw - yf) * z / H
    for sx in (-1, 1):
        P["wood"].append(pc.tube(f"rail{sx}", [(sx * (W / 2 - rr), yf, 0.0), (sx * (W / 2 - rr), yw, H)], [rr, rr], 20))
    zs = [0.30, 0.62, 0.94, 1.26, 1.55]
    for k, z in enumerate(zs):
        L = W - 4 * rr + 0.004
        P["wood"].append(pc.tube(f"rung{k}", [(-L / 2, yr(z), z), (L / 2, yr(z), z)], [rg, rg], 16))
    # throw over rung 2: a sheet path wrapped round the rung, hanging further at the front
    z2, y2 = zs[2], yr(zs[2]); R = rg + 0.006
    path = [(y2 - R - 0.010, z2 - 0.55)]
    path += [(y2 - R - 0.004, z2 - 0.30), (y2 - R, z2 - 0.05)]
    path += [(y2 + R * math.cos(a), z2 + R * math.sin(a)) for a in np.linspace(math.pi, 0, 12)]
    path += [(y2 + R, z2 - 0.05), (y2 + R + 0.006, z2 - 0.25), (y2 + R + 0.014, z2 - 0.40)]
    ls = LineString(path).buffer(0.004, cap_style=2, join_style=1)
    tw = 0.38
    th = pc.extrude("throw", ls, tw, "YZ", 0.0, bevel=0.0); P["fabric"].append(th)
    for end, (yy, zz) in (("f", path[0]), ("b", path[-1])):
        for k in range(15):
            x = -tw / 2 + 0.015 + k * (tw - 0.03) / 14
            P["rope"].append(pc.tube(f"fr{end}{k}", [(x, yy, zz + 0.002), (x, yy - 0.002, zz - 0.03), (x + 0.003 * math.sin(k), yy - 0.004, zz - 0.06)], [0.0018, 0.0016, 0.0013], 6))
    return P


# ================================================================ LIGHTING
def pendant_rattan_dome(D=0.50, H=0.30, drop=0.80):
    """Hand-woven rattan dome pendant, black steel cap and braided cord, E27 bulb."""
    P = {"rattan": [], "metal": [], "bulb": []}
    R = D / 2
    outer = [(R * math.cos(a) * (1 - 0.06 * math.sin(a)), H * 0.92 * math.sin(a)) for a in np.linspace(0.0, math.pi / 2 - 0.25, 18)]
    P["rattan"].append(_shell("dome", outer, 0.007, 96, 45))
    zt = outer[-1][1]; rt = outer[-1][0]
    P["metal"].append(pc.lathe("cap", [(0, H), (0.045, H), (rt + 0.004, zt - 0.004), (rt - 0.012, zt - 0.02), (0, zt - 0.02)], segs=48))
    P["bulb"].append(pc.sphere("bulb", 0.055, (0, 0, zt - 0.12), 32))
    P["metal"].append(pc.cyl("holder", 0.018, 0.05, (0, 0, zt - 0.07), 24, 0.002))
    P["metal"].append(_cord("cord", H, H + drop - 0.03))
    P["metal"].append(_canopy("canopy", H + drop))
    return P


def pendant_seagrass(D=0.70, H=0.17, drop=0.80):
    """Wide, shallow hand-woven seagrass pendant (hat form) with a jute-bound rim."""
    P = {"rattan": [], "rope": [], "metal": [], "bulb": []}
    R = D / 2
    outer = [(R - 0.002, 0.0)] + [(R * (1 - u) + 0.05 * u, H * (u ** 0.7)) for u in np.linspace(0.08, 1.0, 14)]
    P["rattan"].append(_shell("hat", outer, 0.006, 128, 40))
    P["rope"].append(pc.tube("rim", [((R + 0.004) * math.cos(a), (R + 0.004) * math.sin(a), 0.004) for a in np.linspace(0, 2 * math.pi, 129)], [0.008] * 129, 10, cap=False))
    P["metal"].append(pc.lathe("cap", [(0, H + 0.03), (0.055, H + 0.03), (0.055, H - 0.005), (0, H - 0.005)], segs=48))
    P["metal"].append(pc.cyl("holder", 0.02, 0.05, (0, 0, H - 0.055), 24, 0.002))
    P["bulb"].append(pc.sphere("bulb", 0.06, (0, 0, H - 0.11), 32))
    P["metal"].append(_cord("cord", H + 0.03, H + drop - 0.03))
    P["metal"].append(_canopy("canopy", H + drop))
    return P


def lamp_terracotta(H=0.62):
    """Table lamp: unglazed terracotta gourd base, aged-brass neck, woven rattan drum
    shade, E27 bulb."""
    P = {"ceramic": [], "metal": [], "shade": [], "bulb": []}
    prof = [(0, 0), (0.07, 0), (0.08, 0.004)]
    for z in np.linspace(0.02, 0.30, 14):
        r = 0.045 + 0.095 * math.sin(math.pi * min(z / 0.30, 1.0)) ** 1.3 if z < 0.27 else 0.04
        prof.append((max(r, 0.04), z))
    prof += [(0.045, 0.31), (0.045, 0.32), (0, 0.32)]
    P["ceramic"].append(pc.lathe("base", prof, segs=96, smooth_angle=50))
    P["metal"].append(pc.lathe("neck", [(0, 0.32), (0.03, 0.32), (0.02, 0.34), (0.011, 0.35), (0.011, 0.40), (0.018, 0.41), (0, 0.41)], segs=48))
    zb = H - 0.24
    outer = [(0.20, zb), (0.19, zb + 0.06), (0.175, zb + 0.15), (0.16, H)]
    P["shade"].append(_shell("shade", outer, 0.006, 96, 30))
    P["bulb"].append(pc.sphere("bulb", 0.05, (0, 0, 0.47), 32))
    return P


def sconce_rattan(D=0.30, H=0.24, proj=0.20):
    """Wall sconce: aged-brass round backplate and arm, woven rattan cone shade over an E14
    bulb. Wall at +Y."""
    P = {"metal": [], "rattan": [], "bulb": []}
    bp = pc.cyl("plate", 0.06, 0.012, (0, 0, 0), 48, 0.002); bp.rotation_euler = (math.radians(90), 0, 0); bp.location = (0, -0.006 + 0.012, 0.30); pc.apply_tf(bp)
    P["metal"].append(bp)
    yc = -proj
    P["metal"].append(pc.tube("arm", [(0, -0.004, 0.30), (0, -0.06, 0.30), (0, yc + 0.03, 0.27), (0, yc, 0.27)], [0.007] * 4, 12))
    P["metal"].append(pc.cyl("holder", 0.016, 0.05, (0, yc, 0.24), 24, 0.002))
    outer = [(D / 2, 0.14), (D / 2 * 0.72, 0.14 + H * 0.55), (0.05, 0.14 + H)]
    sh = _shell("shade", outer, 0.006, 96, 30); sh.location = (0, yc, 0); pc.apply_tf(sh)
    P["rattan"].append(sh)
    P["bulb"].append(pc.sphere("bulb", 0.03, (0, yc, 0.23), 24, (1, 1, 1.4)))
    return P


def lantern_moroccan(F=0.30, H=0.64):
    """Moroccan floor lantern: hexagonal pierced aged-brass body (star and teardrop
    piercing), domed top with finial and ring, stepped base; LED candle bulb inside."""
    P = {"metal": [], "bulb": []}
    a = F / math.sqrt(3)                           # hex side
    zb, zt = 0.06, H - 0.18
    holes = []
    for j, v in enumerate(np.arange(0.035, zt - zb - 0.03, 0.035)):
        for u in np.arange(-a / 2 + 0.024 + (0.0125 if j % 2 else 0), a / 2 - 0.02, 0.025):
            holes.append(Point(u, v).buffer(0.0065 if j % 3 else 0.004, 8))
    star = affinity.scale(Polygon([(0.03 * math.cos(k * math.pi / 4) * (1 if k % 2 == 0 else 0.5), 0.03 * math.sin(k * math.pi / 4) * (1 if k % 2 == 0 else 0.5)) for k in range(8)]), 1, 1)
    panel = sbox(-a / 2, 0, a / 2, zt - zb).difference(unary_union(holes + [affinity.translate(star, 0, (zt - zb) / 2)]))
    for k in range(6):
        ang = k * math.pi / 3
        pn = pc.extrude(f"panel{k}", panel, 0.0015, "XZ", 0.0)
        pn.location = (0, -F / 2, zb); pn.rotation_euler = (0, 0, 0); pc.apply_tf(pn)
        pn.rotation_euler = (0, 0, ang); pc.apply_tf(pn)
        P["metal"].append(pn)
    for k in range(6):                             # corner posts hide the panel joints
        ang = k * math.pi / 3 + math.pi / 6
        x, y = a * math.cos(ang - math.pi / 2), a * math.sin(ang - math.pi / 2)
        P["metal"].append(pc.cyl(f"post{k}", 0.006, zt - zb, (x, y, zb), 12, 0.0))
    P["metal"].append(pc.lathe("base", [(0, 0), (a + 0.03, 0), (a + 0.03, 0.02), (a + 0.012, 0.03), (a + 0.012, 0.045), (a + 0.006, zb), (0, zb)], segs=6, rot_deg=30, smooth_angle=20))
    dome = [(0, zt), (a + 0.012, zt), (a + 0.012, zt + 0.015), (a * 0.85, zt + 0.06), (a * 0.45, zt + 0.12), (0.02, zt + 0.15), (0.012, zt + 0.17), (0.02, zt + 0.175), (0, zt + 0.18)]
    P["metal"].append(pc.lathe("dome", dome, segs=6, rot_deg=30, smooth_angle=20))
    ring = [(0.03 * math.cos(t), 0, zt + 0.205 + 0.03 * math.sin(t)) for t in np.linspace(-math.pi / 2, 3 * math.pi / 2, 25)]
    P["metal"].append(pc.tube("ring", ring, [0.003] * 25, 8, cap=False))
    P["bulb"].append(pc.lathe("candle", [(0, zb), (0.025, zb), (0.025, zb + 0.14), (0.012, zb + 0.16), (0.004, zb + 0.19), (0, zb + 0.195)], segs=32))
    return P


# ================================================================ TEXTILES
def cushion_tassel(S=0.48, T=0.15):
    """Square cushion with four corner tassels (cotton), feather-pad fill."""
    P = {"fabric": [], "rope": []}
    c, _ = pc.soft_box("cushion", (S, T, S), (0, 0, S / 2 + 0.002), 0.05, 10, 0.03, 0.012, welts=False)
    P["fabric"].append(c)
    for i, (sx, sz) in enumerate(((-1, 1), (1, 1), (-1, -1), (1, -1))):
        x, z = sx * (S / 2 - 0.004), S / 2 + 0.002 + sz * (S / 2 - 0.004)
        P["rope"] += _tassel(f"t{i}", x + sx * 0.01, 0, z + (0.0 if sz < 0 else 0.0), 0.06, 12, 0.009, i)
    return P


def throw_folded(W=0.50, D=0.34, n=4, t=0.022):
    """Folded throw blanket (130 x 170 cm cotton, folded in eight), fringed edge."""
    P = {"fabric": [], "rope": []}
    rng = np.random.default_rng(4)
    for k in range(n):
        c, _ = pc.soft_box(f"fold{k}", (W - 0.004 * k, D - 0.003 * k, t), (rng.normal(0, 0.003), rng.normal(0, 0.003), t / 2 + k * (t - 0.0015)), 0.009, 6, 0.004, 0.002, welts=False)
        P["fabric"].append(c)
    z = t * 0.5
    for k in range(30):
        x = -W / 2 + 0.012 + k * (W - 0.024) / 29
        P["rope"].append(pc.tube(f"fr{k}", [(x, -D / 2 + 0.002, z), (x, -D / 2 - 0.025, z - 0.006), (x + 0.004 * math.sin(k * 1.7), -D / 2 - 0.05, 0.0025)], [0.0018, 0.0016, 0.0014], 6))
    return P


# ================================================================ DECOR
def macrame(W=0.60, H=0.92, n=16, rows=7, seed=11):
    """Macramé wall hanging: cotton cords lark's-headed onto a solid-oak dowel, a diamond
    net of square knots, long fringe cut to a V. Wall at +Y."""
    P = {"wood": [], "rope": []}
    rng = np.random.default_rng(seed)
    rd = 0.012; zd = H - rd
    P["wood"].append(pc.tube("dowel", [(-W / 2 - 0.06, 0.0, zd), (W / 2 + 0.06, 0.0, zd)], [rd, rd], 20))
    rc = 0.0032
    xs0 = np.linspace(-W / 2 + 0.03, W / 2 - 0.03, n)
    pitch = xs0[1] - xs0[0]
    zrows = [zd - 0.07 - k * 0.055 for k in range(rows)]
    pos = {i: [] for i in range(n)}
    for k, zr in enumerate(zrows):
        off = k % 2
        for i in range(n):
            j = i - off
            if j < 0 or (off and i == n - 1):
                pos[i].append((xs0[i], zr, False)); continue
            mate = i + 1 if j % 2 == 0 else i - 1
            if mate >= n or mate < 0:
                pos[i].append((xs0[i], zr, False)); continue
            mid = (xs0[i] + xs0[mate]) / 2
            pos[i].append((mid + (0.0068 if i > mate else -0.0068), zr, True))
    zend = zrows[-1] - 0.06
    for i in range(n):
        x = xs0[i]
        pts = [(x, -rd - rc - 0.001, zd + 0.003)]
        rad = [rc]
        for (px, pz, knot) in pos[i]:
            pts.append((px, -rd - rc - 0.001 - 0.002, pz + 0.018)); rad.append(rc)
            pts.append((px, -rd - rc - 0.001 - 0.002, pz)); rad.append(rc * (1.9 if knot else 1.0))
            pts.append((px, -rd - rc - 0.001 - 0.002, pz - 0.014)); rad.append(rc)
        vcut = 0.30 - 0.22 * abs(x) / (W / 2) + 0.01 * rng.normal()
        pts.append((x, -rd - rc - 0.003, zend - vcut * 0.4)); rad.append(rc)
        pts.append((x + 0.002 * rng.normal(), -rd - rc - 0.003, zend - vcut)); rad.append(rc * 1.3)
        P["rope"].append(pc.tube(f"cord{i}", pts, rad, 8))
        # lark's head over the dowel
        loop = [(x, -(rd + rc + 0.001) * math.cos(a), zd + (rd + rc + 0.001) * math.sin(a)) for a in np.linspace(-0.15, math.pi, 12)]
        P["rope"].append(pc.tube(f"lark{i}", loop, [rc] * 12, 8))
    return P


def mirror_sunburst(D=0.90, Dm=0.40, n=28):
    """Sunburst wall mirror: round mirror in a rattan-wrapped ring, alternating long and
    short rattan rays on an MDF backing disc. Wall at +Y."""
    P = {"mirror": [], "rattan": [], "wood": []}
    zc = D / 2; R = Dm / 2
    bk = pc.cyl("back", R + 0.03, 0.012, (0, 0, 0), 64, 0.001); bk.rotation_euler = (math.radians(-90), 0, 0); bk.location = (0, 0.012, zc); pc.apply_tf(bk)
    P["wood"].append(bk)
    mr = pc.cyl("mirror", R, 0.004, (0, 0, 0), 96, 0.0005); mr.rotation_euler = (math.radians(-90), 0, 0); mr.location = (0, -0.0005, zc); pc.apply_tf(mr)
    P["mirror"].append(mr)
    ring = [((R + 0.012) * math.cos(a), -0.006, zc + (R + 0.012) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 129)]
    P["rattan"].append(pc.tube("ring", ring, [0.016] * 129, 14, cap=False))
    for k in range(n):
        a = 2 * math.pi * k / n
        L = (D / 2 - 0.004) if k % 2 == 0 else (D / 2 - 0.09)
        r0 = R + 0.03
        p0 = (r0 * math.cos(a), 0.0, zc + r0 * math.sin(a)); p1 = (L * math.cos(a), 0.0, zc + L * math.sin(a))
        mid = ((p0[0] + p1[0]) / 2, -0.004, (p0[2] + p1[2]) / 2)
        P["rattan"].append(pc.tube(f"ray{k}", [p0, mid, p1], [0.006, 0.0055, 0.004], 10))
    return P


def baskets_belly(sizes=((0.44, 0.42, -0.14), (0.34, 0.30, 0.25))):
    """Pair of hand-woven seagrass belly baskets with turned-down cuffs and jute handles."""
    P = {"rattan": [], "rope": []}
    for k, (Dm, H, x) in enumerate(sizes):
        R = Dm / 2
        outer = [(R * 0.70, 0.0), (R * 0.86, 0.02)] + [(R * (0.86 + 0.14 * math.sin(math.pi * u)), 0.02 + (H - 0.02) * u) for u in np.linspace(0.08, 1.0, 12)]
        b = _vessel(f"basket{k}", outer, 0.008, 96, 50); b.location = (x, 0, 0); pc.apply_tf(b); P["rattan"].append(b)
        cuff = _shell(f"cuff{k}", [(R * 0.99 + 0.010, H - 0.07), (R * 1.0 + 0.012, H - 0.01)], 0.008, 96, 40)
        cuff.location = (x, 0, 0); pc.apply_tf(cuff); P["rattan"].append(cuff)
        for s in (-1, 1):
            pts = [(x + s * (R * 1.0 + 0.012), -0.04, H - 0.04), (x + s * (R + 0.045), -0.03, H - 0.02), (x + s * (R + 0.045), 0.03, H - 0.02), (x + s * (R * 1.0 + 0.012), 0.04, H - 0.04)]
            P["rope"].append(pc.tube(f"h{k}{s}", pts, [0.008] * 4, 10))
    return P


def vases_terracotta():
    """Set of three unglazed terracotta vessels: tall bottle, round jar and small bud vase."""
    P = {"ceramic": []}
    spec = (("bottle", -0.17, 0.0, [(0.06, 0.0), (0.085, 0.03), (0.10, 0.12), (0.095, 0.24), (0.06, 0.33), (0.032, 0.38), (0.03, 0.43), (0.038, 0.45)]),
            ("jar", 0.07, 0.03, [(0.07, 0.0), (0.11, 0.04), (0.13, 0.12), (0.12, 0.19), (0.085, 0.24), (0.08, 0.26)]),
            ("bud", 0.25, -0.05, [(0.04, 0.0), (0.065, 0.04), (0.07, 0.08), (0.05, 0.12), (0.025, 0.15), (0.03, 0.16)]))
    for nm, x, y, outer in spec:
        v = _vessel(nm, outer, 0.007, 96, 50); v.location = (x, y, 0); pc.apply_tf(v); P["ceramic"].append(v)
    return P


def bead_garland(L=0.95, seed=3):
    """Wooden bead garland laid in a loose S on a table: oak beads 18-24 mm on jute cord,
    jute tassels at both ends."""
    P = {"wood": [], "rope": []}
    rng = np.random.default_rng(seed)
    ts = np.linspace(0, 1, 400)
    path = np.stack([(ts - 0.5) * L * 0.8, 0.09 * np.sin(ts * 2.2 * math.pi), np.zeros_like(ts)], 1)
    seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
    s, beads = 0.02, []
    while s < seg[-1] - 0.02:
        r = 0.012 if len(beads) % 3 else 0.009
        s += r
        p = np.array([np.interp(s, seg, path[:, i]) for i in range(3)]); p[2] = r
        beads.append((p, r)); s += r + 0.004
    for k, (p, r) in enumerate(beads):
        P["wood"].append(pc.sphere(f"bead{k}", r, tuple(p), 20))
    for k in range(len(beads) - 1):
        (p0, r0), (p1, r1) = beads[k], beads[k + 1]
        d = (p1 - p0) / np.linalg.norm(p1 - p0)
        a, b = p0 + d * (r0 * 0.98), p1 - d * (r1 * 0.98)
        a[2] = b[2] = 0.008
        P["rope"].append(pc.tube(f"cord{k}", [tuple(a), tuple(b)], [0.0016, 0.0016], 6, cap=False))
    for e, (p, r) in (("a", beads[0]), ("b", beads[-1])):
        d = (p[:2] - (beads[1][0][:2] if e == "a" else beads[-2][0][:2])); d = d / np.linalg.norm(d)
        q = p[:2] + d * (r + 0.03)
        for k in range(10):
            ang = math.atan2(d[1], d[0]) + (k - 4.5) * 0.06
            o = (k - 4.5) * 0.0011; nx, ny = -d[1] * o, d[0] * o          # fan the strands: no shared segments
            P["rope"].append(pc.tube(f"tas{e}{k}", [(p[0] + d[0] * r + nx * 0.5, p[1] + d[1] * r + ny * 0.5, 0.008), (q[0] + nx, q[1] + ny, 0.006),
                                                      (q[0] + 0.06 * math.cos(ang), q[1] + 0.06 * math.sin(ang), 0.0025)], [0.0018, 0.0018, 0.0014], 6))
    return P


def wall_baskets(spec=((0.44, -0.16, 0.42), (0.34, 0.22, 0.56), (0.26, 0.18, 0.20))):
    """Set of three woven seagrass wall plates (shallow baskets) with jute-bound rims,
    hung as a cluster. Wall at +Y."""
    P = {"rattan": [], "rope": []}
    for k, (Dm, x, z) in enumerate(spec):
        R = Dm / 2; dep = 0.035 + 0.02 * Dm
        outer = [(R * 0.35, 0.0)] + [(R * 0.35 + (R - R * 0.35) * u, dep * u ** 1.6) for u in np.linspace(0.1, 1.0, 10)]
        d = _vessel(f"plate{k}", outer, 0.005, 96, 50)
        d.rotation_euler = (math.radians(90), 0, 0); d.location = (x, 0.0, z + R); pc.apply_tf(d)   # bowl opens towards -Y
        P["rattan"].append(d)
        rim = [(x + (R + 0.003) * math.cos(a), -dep - 0.001, z + R + (R + 0.003) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 97)]
        P["rope"].append(pc.tube(f"rim{k}", rim, [0.006] * 97, 10, cap=False))
    return P


def bowl_wood(D=0.40, H=0.13):
    """Hand-turned mango-wood bowl on a low foot."""
    R = D / 2
    outer = [(R * 0.28, 0.0), (R * 0.30, 0.015), (R * 0.42, 0.02)] + [(R * 0.42 + (R - R * 0.42) * math.sin(u * math.pi / 2), 0.02 + (H - 0.02) * (1 - math.cos(u * math.pi / 2)) ** 0.8) for u in np.linspace(0.1, 1.0, 12)]
    return {"wood": [_vessel("bowl", outer, 0.012, 128, 55)]}
