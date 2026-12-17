"""Procedural door sets (batch 09). One parametric builder, door_set(**cfg), makes every door
in the batch from a config (see door_cfg.DEFAULTS): the leaf outline (rectangular, round or
pointed arch, rounded corners), its construction (flush slab, V-grooved or planked faces,
fluted faces, or a stile-and-rail frame whose openings hold panels, glass, reeded glass,
louvres, cane, mashrabiya lattice or chalkboard), relief, studs and hardware, the lining
through the wall and the architraves on both faces, and the mechanism (hinged, pivot,
pocket, barn track). All shapes are shapely polygons extruded in the XZ plane, so arches and
panels share one code path.

Conventions: metres, Z up, the wall runs along X and spans y = -wall/2 (room side, front)
to +wall/2. Parts that would touch are kept 0.5 mm apart or embedded, never coincident.
Designs are original to this library; sizes follow common Saudi door sets (leaf 0.8-1.0 m x
2.2-2.4 m interior, 1.2-2.0 m x 2.6-3.0 m entrance and majlis)."""
import bpy, math
import numpy as np
from shapely.geometry import Polygon, Point, LineString, MultiPolygon, box as sbox
from shapely.ops import unary_union
import proc_common as pc
from door_cfg import full, kinds_of, door_slots

GAP = 0.003
MIT = dict(join_style=2, mitre_limit=5.0)


def _polys(g):
    if g is None or g.is_empty: return []
    return [p for p in (g.geoms if hasattr(g, "geoms") else [g]) if p.area > 1e-7]


def _mp(g):
    ps = _polys(g)
    return ps[0] if len(ps) == 1 else MultiPolygon(ps)


def _ext(name, g, t, y, bevel=0.0):
    """Extrude shape g (u = x, v = z) to thickness t centred on y."""
    return pc.extrude(name, _mp(g.buffer(0)), t, "XZ", y, bevel=bevel)


# ----------------------------------------------------------------- outlines
def outline(x0, x1, z0, z1, shape="rect", corner=0.14):
    w = x1 - x0; cx = (x0 + x1) / 2
    if shape == "round":
        spring = z1 - w / 2
        return sbox(x0, z0, x1, spring).union(Point(cx, spring).buffer(w / 2, quad_segs=24)).intersection(sbox(x0, z0, x1, z1))
    if shape == "pointed":
        R = 0.8 * w; rise = math.sqrt(R * R - (R - w / 2) ** 2); spring = z1 - rise
        lens = Point(x1 - R, spring).buffer(R, quad_segs=48).intersection(Point(x0 + R, spring).buffer(R, quad_segs=48))
        return sbox(x0, z0, x1, spring).union(lens.intersection(sbox(x0, spring - 1e-4, x1, z1)))
    if shape == "rounded":
        r = corner
        g = unary_union([sbox(x0, z0, x1, z1 - r), sbox(x0 + r, z0, x1 - r, z1),
                         Point(x0 + r, z1 - r).buffer(r, quad_segs=12), Point(x1 - r, z1 - r).buffer(r, quad_segs=12)])
        return g
    return sbox(x0, z0, x1, z1)


# ----------------------------------------------------------------- leaf layouts
def _holes(L, c, lock_right=True):
    """Openings in a stile-and-rail leaf: list of (polygon, kind)."""
    minx, minz, maxx, maxz = L.bounds; s = c["stile"]; rb, rt = c["rails"]
    clip = L.buffer(-s, **MIT); d = c["design"]; out = []
    kinds = c["kinds"]
    if d == "rows":
        fr = c["rows"]; n = len(fr); free = (maxz - rt) - (minz + rb) - (n - 1) * c["mull"]
        z = minz + rb; ncol = c["cols"]; cw = ((maxx - minx) - 2 * s - (ncol - 1) * c["mull"]) / ncol
        for i, f in enumerate(fr):
            h = free * f / sum(fr)
            for j in range(ncol):
                x = minx + s + j * (cw + c["mull"])
                cell = sbox(x, z, x + cw, z + h)
                if c["cell_shape"] == "round": cell = outline(x, x + cw, z, z + h, "round")
                elif i == n - 1: cell = sbox(x, z, x + cw, maxz)          # top row may follow the arch
                cell = cell.intersection(clip)
                if i == n - 1: cell = cell.intersection(sbox(minx, z, maxx, maxz))
                k = kinds if isinstance(kinds, str) else kinds[i]
                for p in _polys(cell): out.append((p, k))
            z += h + c["mull"]
    elif d == "grid":
        z0 = minz + rb
        if c["bottom"] > 0:
            out.append((sbox(minx + s, z0, maxx - s, z0 + c["bottom"]), c["bottom_kind"]))
            z0 += c["bottom"] + c["mull"]
        zone = clip.intersection(sbox(minx, z0, maxx, maxz))
        bx0, bz0, bx1, bz1 = zone.bounds; nc, nr = c["grid"]; lines = []
        for i in range(1, nc): x = bx0 + (bx1 - bx0) * i / nc; lines.append(LineString([(x, bz0 - 1), (x, bz1 + 1)]))
        for j in range(1, nr): z = bz0 + (bz1 - bz0) * j / nr; lines.append(LineString([(bx0 - 1, z), (bx1 + 1, z)]))
        panes = zone.difference(unary_union([l.buffer(c["bar"] / 2, cap_style=2) for l in lines])) if lines else zone
        out += [(p, "glass") for p in _polys(panes)]
    elif d == "slots":
        k = kinds if kinds != "panel" else "glass"
        for zf, hh in c["slots"]:
            zc = minz + (maxz - minz) * zf
            out.append((sbox(minx + s, zc - hh / 2, maxx - s, zc + hh / 2), k))
    elif d == "porthole":
        out.append((Point((minx + maxx) / 2, minz + c["port_z"]).buffer(c["port_r"], quad_segs=24), "porthole"))
    elif d == "channel":
        x1 = maxx - 0.06 if lock_right else minx + 0.095
        out.append((sbox(x1 - 0.035, minz + 0.45, x1, minz + 1.55), "channel"))
    elif d == "strip":
        cx = (minx + maxx) / 2; sw = c["strip_w"]
        out.append((sbox(cx - sw / 2, minz + rb, cx + sw / 2, maxz - rt), kinds))
    return out


# ----------------------------------------------------------------- infills
def _relief(P, c, hole, ym, tp, tag):
    inner = hole.buffer(-0.022, **MIT)
    if inner.is_empty: return
    if c["relief"] == "geo":
        cx = inner.centroid.x; minz = inner.bounds[1]
        net = inner.difference(pc.lattice_holes(inner, c["cell"], c["relief_bar"], x0=cx - c["cell"] / 2, y0=minz))
    elif c["relief"] == "tri":                                       # rows of triangles, Najd-inspired
        minx, minz, maxx, maxz = inner.bounds; hb = 0.085; tw = 0.085; tris = []
        z = minz + 0.01; row = 0
        while z + hb < maxz:
            x = minx + (tw / 2 if row % 2 else 0)
            while x + tw <= maxx + 1e-6:
                tri = Polygon([(x + 0.006, z), (x + tw - 0.006, z), (x + tw / 2, z + hb - 0.01)]) if row % 2 == 0 else \
                      Polygon([(x + 0.006, z + hb - 0.01), (x + tw - 0.006, z + hb - 0.01), (x + tw / 2, z)])
                tris.append(tri); x += tw
            z += hb + 0.012; row += 1
        net = unary_union(tris).intersection(inner)
    else:
        return
    slot = c["relief_slot"]
    for sg in (-1, 1):
        P[slot].append(_ext(f"relief{tag}{sg}", net, 0.005, ym + sg * (tp / 2 + 0.0025 - 0.0005), 0.001))


def _beads(P, hole, ym, core, tag, slot="door"):
    ring = hole.buffer(0.004, **MIT).difference(hole.buffer(-0.012, **MIT))
    for sg in (-1, 1):
        P[slot].append(_ext(f"bead{tag}{sg}", ring, 0.010, ym + sg * (core / 2 + 0.005 + 0.0005)))


def _strip_prism(name, A, B, z0, z1):
    """Prism between two profiles A and B (lists of (x, y) at the same x values), z0..z1.
    Built directly: the curve-fill caps of pc.extrude fan across collinear points (flute
    valleys, a flat base) and leave zero-area triangles, so each cap here is a row of
    A-to-B quads."""
    m = len(A); loop = list(A) + list(B)[::-1]; L = len(loop)
    verts = [(x, y, z) for z in (z0, z1) for x, y in loop]
    faces = [(k, (k + 1) % L, L + (k + 1) % L, L + k) for k in range(L)]
    for j in range(m - 1):
        a, b, c, d = j, j + 1, L - 2 - j, L - 1 - j          # A j, A j+1, B j+1, B j
        faces.append((d, c, b, a)); faces.append((L + a, L + b, L + c, L + d))
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    o = pc.link(name, me); pc.clean(o, recalc=True)
    return pc.smooth(o, 30)


def _reeded(hole, ym, tg=0.008, pitch=0.022, a=0.004):
    minx, minz, maxx, maxz = hole.buffer(0.006, **MIT).bounds
    n = max(int((maxx - minx) / pitch), 1); p = (maxx - minx) / n
    front, back = [], []
    for i in range(n):
        for k in range(8):
            u = -1 + 2 * k / 8; x = minx + p * i + p * (u + 1) / 2
            bump = a * math.sqrt(max(1 - u * u, 0))
            front.append((x, ym - tg / 2 - bump)); back.append((x, ym + tg / 2 + bump))
    front.append((maxx, ym - tg / 2)); back.append((maxx, ym + tg / 2))
    return _strip_prism("reeded", front, back, minz, maxz)


def _infill(P, c, hole, kind, ym, t, tag):
    tp = 0.016
    big = hole.buffer(0.006, **MIT)
    if kind in ("panel", "chalk"):
        P["insert" if kind == "chalk" else "door"].append(_ext(f"panel{tag}", big, tp, ym))
        if c["raised"] and kind == "panel":
            field = hole.buffer(-0.038, **MIT)
            for sg in (-1, 1):
                P["door"].append(_ext(f"field{tag}{sg}", field, 0.008, ym + sg * (tp / 2 + 0.004 - 0.0005), 0.0035))
        if c["relief"] and kind == "panel": _relief(P, c, hole, ym, tp, tag)
    elif kind == "glass":
        P["glass"].append(_ext(f"glass{tag}", big, 0.006, ym))
        if c["beads"]: _beads(P, hole, ym, 0.006, tag)
    elif kind == "reeded":
        P["glass"].append(_reeded(hole, ym))
        if c["beads"]: _beads(P, hole, ym, 0.017, tag)
    elif kind == "louvre":
        minx, minz, maxx, maxz = hole.bounds; z = minz + 0.022
        while z <= maxz - 0.022:
            sl = pc.box(f"slat{tag}{z:.3f}", (maxx - minx + 0.010, 0.042, 0.008), (0, 0, 0), 0.0015)
            sl.rotation_euler = (math.radians(-40), 0, 0); sl.location = ((minx + maxx) / 2, ym, z); pc.apply_tf(sl)
            P["door"].append(sl); z += 0.038
    elif kind == "cane":
        P["insert"].append(_ext(f"cane{tag}", big, 0.0015, ym))
        _beads(P, hole, ym, 0.0015, tag)
    elif kind == "lattice":
        cx = hole.centroid.x; minz = hole.bounds[1]
        lat = big.difference(pc.lattice_holes(hole, c["cell_lattice"], c["bar_lattice"], x0=cx - c["cell_lattice"] / 2, y0=minz))
        P["insert"].append(_ext(f"lattice{tag}", lat, 0.012, ym - 0.0065))
        if c["lattice_glass"]: P["glass"].append(_ext(f"lglass{tag}", big, 0.005, ym + 0.0065))
    elif kind == "porthole":
        P["glass"].append(_ext(f"glass{tag}", big, 0.006, ym))
        _beads(P, hole, ym, 0.006, tag)
        trim = hole.buffer(0.022).difference(hole.buffer(0.002))
        for sg in (-1, 1):
            P["handle"].append(_ext(f"trim{tag}{sg}", trim, 0.004, ym + sg * (t / 2 + 0.002 - 0.0005), 0.001))
    elif kind == "channel":
        P["handle"].append(_ext(f"channel{tag}", big, 0.004, ym))


# ----------------------------------------------------------------- hardware
def _rose(name, x, yface, sg, z, r=0.026, d=0.008):
    o = pc.cyl(name, r, d, (0, 0, 0), 32, 0.001)
    o.rotation_euler = (math.radians(90), 0, 0); o.location = (x, yface + sg * (d / 2 + 0.0005), z); pc.apply_tf(o)
    return o


def _lever(P, x, z, yface, sg, dirx, style, tag):
    P["handle"].append(_rose(f"rose{tag}{sg}", x, yface, sg, z))
    if style == "lever_c":
        pts = [(x, yface + sg * 0.009, z), (x, yface + sg * 0.045, z), (x + dirx * 0.025, yface + sg * 0.062, z),
               (x + dirx * 0.07, yface + sg * 0.066, z - 0.004), (x + dirx * 0.13, yface + sg * 0.062, z - 0.012)]
        P["handle"].append(pc.tube(f"lever{tag}{sg}", pts, [0.0085, 0.0085, 0.0085, 0.0082, 0.0078], 16))
    else:
        arc = [(x + dirx * (0.02 - 0.02 * math.cos(math.radians(a))), yface + sg * (0.035 + 0.02 * math.sin(math.radians(a))), z)
               for a in (0, 22.5, 45, 67.5, 90)]
        pts = [(x, yface + sg * 0.009, z)] + arc + [(x + dirx * 0.14, yface + sg * 0.057, z)]
        P["handle"].append(pc.tube(f"lever{tag}{sg}", pts, [0.009] * (len(pts) - 1) + [0.008], 16))


def _knob(P, x, z, yface, sg, tag):
    o = pc.lathe(f"knob{tag}{sg}", [(0, 0), (0.026, 0), (0.026, 0.004), (0.008, 0.012), (0.008, 0.036), (0.026, 0.046),
                                     (0.028, 0.056), (0.022, 0.064), (0, 0.066)], segs=32)
    o.rotation_euler = (math.radians(90 if sg < 0 else -90), 0, 0); o.location = (x, yface + sg * 0.0005, z); pc.apply_tf(o)
    P["handle"].append(o)


def _pull(P, x, yface, sg, z0, z1, tag, r=0.012, stand=0.065):
    b = 2.2 * r; pts = [(x, yface - sg * 0.002, z0)]
    for zc, up in ((z0 + b, 1), (z1 - b, -1)):
        arc = [(x, yface + sg * (stand - b + b * math.sin(a)), zc - up * b * math.cos(a)) for a in np.linspace(0, math.pi / 2, 6)]
        pts += arc if up == 1 else arc[::-1]
    pts.append((x, yface - sg * 0.002, z1))
    P["handle"].append(pc.tube(f"pull{tag}{sg}", pts, [r] * len(pts), 16))


def _ring(P, x, z, yface, sg, tag):
    P["handle"].append(_rose(f"ringplate{tag}{sg}", x, yface, sg, z, 0.045, 0.006))
    bpy.ops.mesh.primitive_torus_add(major_radius=0.055, minor_radius=0.0075, major_segments=36, minor_segments=12,
                                     rotation=(math.radians(90), 0, 0), location=(x, yface + sg * (0.0065 + 0.0075 + 0.0015), z - 0.035))
    o = bpy.context.active_object; o.name = f"ring{tag}{sg}"
    for p in o.data.polygons: p.use_smooth = True
    P["handle"].append(o)


def _handles(P, c, x, z, yf_leaf, yb_leaf, dirx, tag):
    h = c["handle"]
    for yface, sg in ((yf_leaf, -1), (yb_leaf, 1)):
        if c["mech"] == "barn" and sg > 0:                    # wall side of a barn leaf: flush pull only
            P["handle"].append(pc.box(f"flush{tag}{sg}", (0.032, 0.004, 0.16), (x, yface + sg * 0.001, z), 0.001)); continue
        if h in ("lever_m", "lever_c"): _lever(P, x, z, yface, sg, dirx, h, tag)
        elif h == "knob": _knob(P, x, z, yface, sg, tag)
        elif h == "pull": _pull(P, x, yface, sg, z - c["pull_len"] / 2, z + c["pull_len"] / 2, tag)
        elif h == "flush":
            P["handle"].append(pc.box(f"flush{tag}{sg}", (0.032, 0.004, 0.16), (x, yface + sg * 0.001, z), 0.001))
        elif h == "ring": _ring(P, x, z, yface, sg, tag)


# ----------------------------------------------------------------- leaf
def _leaf(P, c, L, ym, t, lock_x, dirx, tag):
    minx, minz, maxx, maxz = L.bounds; d = c["design"]
    yf_leaf, yb_leaf = ym - t / 2, ym + t / 2
    if d in ("grooves", "planks"):
        core = t - 0.008
        P["door"].append(_ext(f"core{tag}", L, core, ym))
        p = c["pitch"]; lines = []
        if c["groove_dir"] == "v":
            x = minx + p
            while x < maxx - p / 3: lines.append(LineString([(x, minz - 1), (x, maxz + 1)])); x += p
        else:
            z = minz + p
            while z < maxz - p / 3: lines.append(LineString([(minx - 1, z), (maxx + 1, z)])); z += p
        boards = L.difference(unary_union([l.buffer(c["gap"] / 2, cap_style=2) for l in lines])) if lines else L
        for sg in (-1, 1):
            P["door"].append(_ext(f"face{tag}{sg}", boards, 0.0045, ym + sg * (t / 2 - 0.00225), 0.0008))
        if c["brace"]:                                                # ledged and braced (front face)
            yb = yf_leaf - 0.011 + 0.0005; bw = 0.14; inset = 0.03
            rails = [sbox(minx + inset, minz + 0.18, maxx - inset, minz + 0.18 + bw), sbox(minx + inset, maxz - 0.18 - bw, maxx - inset, maxz - 0.18)]
            diag = LineString([(minx + inset + 0.05, minz + 0.18 + bw), (maxx - inset - 0.05, maxz - 0.18 - bw)]).buffer(bw / 2, cap_style=2)
            diag = diag.intersection(sbox(minx + inset, minz + 0.18 + bw + 0.004, maxx - inset, maxz - 0.18 - bw - 0.004))
            P["door"].append(_ext(f"brace{tag}", unary_union(rails + [diag]), 0.022, yb, 0.002))
    elif d == "flutes":
        core = t - 0.012
        P["door"].append(_ext(f"core{tag}", L, core, ym))
        n = max(int((maxx - minx) / 0.016), 1); p = (maxx - minx) / n; a = 0.0045
        for sg in (-1, 1):
            base = ym + sg * (core / 2 - 0.0005); outer = ym + sg * (core / 2 + 0.0015)
            wave = [(minx, outer)]
            for i in range(n):
                for k in range(1, 9):
                    u = -1 + 2 * k / 9; wave.append((minx + p * i + p * (u + 1) / 2, outer + sg * a * math.sqrt(max(1 - u * u, 0))))
            wave.append((maxx, outer))
            o = _strip_prism(f"flutes{tag}{sg}", wave, [(x, base) for x, _ in wave], minz, maxz)
            P["door"].append(o)
        yf_leaf, yb_leaf = ym - core / 2 - 0.0015 - a, ym + core / 2 + 0.0015 + a
    else:
        holes = _holes(L, c, lock_right=dirx < 0)
        body = L.difference(unary_union([h for h, _ in holes])) if holes else L
        P["door"].append(_ext(f"leaf{tag}", body, t, ym, 0.0012))
        for i, (h, k) in enumerate(holes):
            _infill(P, c, h, k, ym, t, f"{tag}_{i}")
            if c["mould"] and k in ("panel", "glass", "chalk"):
                ring = h.buffer(0.016, **MIT).difference(h.buffer(-0.002, **MIT))
                for sg in (-1, 1):
                    P["door"].append(_ext(f"mould{tag}{i}{sg}", ring, 0.009, ym + sg * (t / 2 + 0.0045 - 0.0005), 0.0035))
        if c["studs"]:
            safe = body.buffer(-0.05)
            for x in np.arange(minx + 0.09, maxx - 0.07, c["stud_pitch"]):
                for z in np.arange(minz + 0.12, maxz - 0.08, c["stud_pitch"]):
                    if safe.contains(Point(x, z)):
                        P["handle"].append(pc.sphere(f"stud{tag}{x:.2f}{z:.2f}", 0.011, (x, yf_leaf, z), 12, (1, 0.55, 1)))
    if c["straps"]:
        hx = minx if dirx > 0 else maxx; sx = 1 if dirx > 0 else -1
        for z in (minz + 0.32, maxz - 0.32):
            if L.contains(Point(hx + sx * 0.4, z)):
                P["handle"].append(pc.box(f"strap{tag}{z:.2f}", (0.40, 0.005, 0.045), (hx + sx * 0.22, yf_leaf - 0.0025 + 0.0008, z), 0.0015))
                for k in range(3):
                    P["handle"].append(pc.sphere(f"bolt{tag}{z:.2f}{k}", 0.007, (hx + sx * (0.08 + 0.13 * k), yf_leaf - 0.005 + 0.0008, z), 10, (1, 0.5, 1)))
    if c["handle"] != "none":
        _handles(P, c, lock_x, 1.05 + minz - 0.008, yf_leaf, yb_leaf, dirx, tag)


# ----------------------------------------------------------------- frames
def _frame(P, c, O, zb, wall):
    lt = c["lt"]; floor = sbox(-50, zb, 50, 50)
    lin = O.buffer(lt, **MIT).difference(O).intersection(floor)
    fr = c["frame"]
    if fr in ("concealed", "steel"):
        P["frame"].append(_ext("lining", lin, wall, 0.0, 0.0008))
        return
    P["frame"].append(_ext("lining", lin, wall, 0.0, 0.0008))
    aw = c["aw"]; faces = (-1,) if c["mech"] == "barn" else (-1, 1)
    in0 = O.buffer(lt * 0.4, **MIT)
    for sg in faces:
        y0 = sg * (wall / 2 + 0.0005)
        if fr == "flat":
            ring = O.buffer(lt + aw, **MIT).difference(in0).intersection(floor)
            P["frame"].append(_ext(f"arch{sg}", ring, 0.016, y0 + sg * 0.008, 0.0015))
        elif fr in ("moulded", "wide"):
            # base, bead and outer band overlap; their edges are offset 1 mm and their backs 0.5 mm
            # so no two faces are coplanar (coplanar faces z-fight in renders)
            ring = O.buffer(lt + aw, **MIT).difference(in0).intersection(floor)
            P["frame"].append(_ext(f"arch{sg}", ring, 0.0175, y0 + sg * 0.00925, 0.003))
            bead = O.buffer(lt * 0.4 + 0.016, **MIT).difference(O.buffer(lt * 0.4 - 0.001, **MIT)).intersection(floor)
            P["frame"].append(_ext(f"bead{sg}", bead, 0.028, y0 + sg * 0.014, 0.005))
            band_w = 0.018 if fr == "moulded" else 0.04
            band = O.buffer(lt + aw + 0.001, **MIT).difference(O.buffer(lt + aw - band_w, **MIT)).intersection(floor)
            P["frame"].append(_ext(f"band{sg}", band, 0.025, y0 + sg * 0.0125, 0.004))
            if c["cap"]:
                minx, _, maxx, maxz = O.buffer(lt + aw, **MIT).bounds
                P["frame"].append(pc.box(f"cap{sg}", (maxx - minx + 0.04, 0.04, 0.035), (0, y0 + sg * 0.0205, maxz + 0.018), 0.004, 3))


# ----------------------------------------------------------------- door set
def door_set(**cfg):
    c = full(cfg)
    P = {"door": [], "frame": [], "handle": [], "glass": [], "insert": [], "track": [], "threshold": []}
    W, H, t, wall, n = c["W"], c["H"], c["t"], c["wall"], c["leaves"]
    zb = 0.028 if c["threshold"] else 0.008
    if c["mech"] == "pivot": zb = 0.010
    Lall = outline(-W / 2, W / 2, zb, zb + H, c["shape"], c["corner"])
    gap = 0.004 if c["mech"] == "pivot" else GAP
    leaves = [Lall] if n == 1 else [Lall.intersection(sbox(-50, -1, -0.002, 50)), Lall.intersection(sbox(0.002, -1, 50, 50))]
    if c["mech"] == "barn":
        # leaf hangs in front of the wall face and overlaps the opening by 50 mm each side
        O = outline(-W / 2 + 0.05, W / 2 - 0.05, 0, zb + H - 0.05, c["shape"], c["corner"])
        _frame(P, c, O, 0.0, wall)
        ym = -wall / 2 - 0.025 - t / 2
        _leaf(P, c, Lall, ym, t, W / 2 - 0.09, -1, "0")
        top = zb + H; yt = -wall / 2 - 0.023; L_tr = 2 * W + 0.25; xc = W / 2 + 0.05
        P["track"].append(pc.box("track", (L_tr, 0.006, 0.05), (xc, yt, top + 0.10), 0.001))
        for x in np.linspace(xc - L_tr / 2 + 0.1, xc + L_tr / 2 - 0.1, 4):
            o = pc.cyl(f"standoff{x:.2f}", 0.012, 0.019, (0, 0, 0), 20, 0.001)
            o.rotation_euler = (math.radians(90), 0, 0); o.location = (x, -wall / 2 - 0.0005 - 0.00975, top + 0.10); pc.apply_tf(o)
            P["track"].append(o)
        for x in (xc - L_tr / 2 + 0.02, xc + L_tr / 2 - 0.02):
            P["track"].append(pc.box(f"stop{x:.2f}", (0.02, 0.02, 0.03), (x, yt - 0.0135, top + 0.10), 0.002))
        yfl = ym - t / 2
        for x in (-W / 2 + 0.16, W / 2 - 0.16):
            wz = top + 0.125 + 0.045 + 0.0005
            P["track"].append(pc.box(f"hanger{x:.2f}", (0.045, 0.006, top + 0.10 + 0.07 - (top - 0.16)), (x, yfl - 0.003 + 0.0008, (top - 0.16 + top + 0.17) / 2), 0.001))
            w = pc.cyl(f"wheel{x:.2f}", 0.045, 0.02, (0, 0, 0), 32, 0.002)
            w.rotation_euler = (math.radians(90), 0, 0); w.location = (x, yt, wz - 0.045 + 0.045); pc.apply_tf(w)
            P["track"].append(w)
            ax = pc.cyl(f"axle{x:.2f}", 0.008, (yt - 0.0105) - (yfl - 0.006) - 0.001, (0, 0, 0), 16, 0.0005)
            ax.rotation_euler = (math.radians(90), 0, 0); ax.location = (x, ((yt - 0.0105) + (yfl - 0.006)) / 2, wz); pc.apply_tf(ax)
            P["track"].append(ax)
    else:
        O = Lall.buffer(gap, **MIT).union(sbox(-W / 2 - gap, 0 if not c["threshold"] else 0.0205, W / 2 + gap, zb + 0.1))
        if c["threshold"]:
            minx, _, maxx, _ = O.bounds
            P["threshold"].append(pc.box("threshold", (maxx - minx + 2 * c["lt"] + 0.04, wall + 0.03, 0.02), (0, 0, 0.01), 0.003))
        _frame(P, c, O, 0.0205 if c["threshold"] else 0.0, wall)
        ym = 0.0 if c["mech"] in ("pivot", "pocket") else -wall / 2 + 0.035 + t / 2
        for i, L in enumerate(leaves):
            minx, _, maxx, _ = L.bounds
            if n == 1:
                hx = 0.12 if c["mech"] == "pivot" else 0.065
                lock_x, dirx = maxx - hx, -1
            else:
                lock_x, dirx = (maxx - 0.065, -1) if i == 0 else (minx + 0.065, 1)
            _leaf(P, c, L, ym, t, lock_x, dirx, str(i))
    P = {k: v for k, v in P.items() if v}
    want = door_slots(cfg)
    assert sorted(P) == sorted(want), (sorted(P), sorted(want))
    return P
