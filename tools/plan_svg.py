"""Top-view plan symbol at true scale (1 SVG unit = 1 mm; width/height carry 'mm').
Front of the item (-Y) is at the bottom of the drawing. Outer silhouette in a heavy line,
each material slot's outline in a light line."""
import numpy as np
from shapely.geometry import Polygon, MultiPolygon
from shapely.ops import unary_union


def _union(tris):
    polys = []
    for t in tris:
        p = Polygon(t)
        if p.area > 1e-9: polys.append(p.buffer(0.0004))
    if not polys: return None
    return unary_union(polys).buffer(-0.0004).simplify(0.0015)


def _path(geom):
    if geom is None or geom.is_empty: return ""
    gs = geom.geoms if isinstance(geom, MultiPolygon) else [geom]
    d = []
    for g in gs:
        if g.geom_type != "Polygon": continue
        for ring in [g.exterior, *g.interiors]:
            c = np.asarray(ring.coords) * 1000.0
            d.append("M" + " L".join(f"{x:.1f},{-y:.1f}" for x, y in c) + " Z")
    return " ".join(d)


def write(path, code, verts, tris_by_slot, dims):
    """verts (N,3) metres; tris_by_slot {slot: (M,3) int}."""
    W, D = dims[0], dims[1]
    allt = []; parts = []
    for slot, tris in tris_by_slot.items():
        t2 = verts[tris][:, :, :2]
        allt.append(t2)
        parts.append((slot, _union(t2)))
    outline = _union(np.concatenate(allt))
    pad = 20.0
    x0, y0 = -W * 500 - pad, -D * 500 - pad
    w, h = W * 1000 + 2 * pad, D * 1000 + 2 * pad
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w/1000*1000:.1f}mm" height="{h:.1f}mm" '
         f'viewBox="{x0:.1f} {y0:.1f} {w:.1f} {h:.1f}" data-code="{code}" data-units="mm" '
         f'data-front="bottom (-Y)" data-width-mm="{W*1000:.0f}" data-depth-mm="{D*1000:.0f}">',
         f'<title>{code} plan symbol 1:1 (mm)</title>',
         '<g id="parts" fill="none" stroke="#000" stroke-width="3" stroke-linejoin="round">']
    for slot, g in parts:
        s.append(f'<path data-slot="{slot}" d="{_path(g)}"/>')
    s.append('</g>')
    s.append(f'<path id="outline" fill="none" stroke="#000" stroke-width="8" stroke-linejoin="round" d="{_path(outline)}"/>')
    s.append('</svg>')
    open(path, "w").write("\n".join(s))
