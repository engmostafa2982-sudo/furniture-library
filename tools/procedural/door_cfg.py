"""Configuration for tools/procedural/doors.py (no bpy here, so spec scripts can import it).
door_slots(cfg) gives the material slots a door set built from cfg will have; doors.door_set
asserts it produces exactly these, so a spec can never list a slot the model lacks."""

DEFAULTS = dict(
    W=0.90, H=2.20, leaves=1, t=0.045, wall=0.15, mech="hinged",          # mech: hinged | pivot | pocket | barn
    shape="rect", corner=0.14,                                              # shape: rect | round | pointed | rounded
    frame="flat", lt=0.03, aw=0.07, cap=False,                              # frame: flat | moulded | wide | concealed | steel
    design="flush",                                                         # flush | grooves | planks | flutes | rows | grid | slots | porthole | channel | strip
    kinds="panel",                                                          # infill per row (str or list, bottom row first)
    stile=0.11, rails=(0.20, 0.11), mull=0.10, rows=(1.0,), cols=1, cell_shape="rect",
    grid=(2, 4), bar=0.022, bottom=0.0, bottom_kind="panel", beads=True,
    slots=((0.30, 0.10), (0.50, 0.10), (0.70, 0.10)),
    port_z=1.55, port_r=0.15, strip_w=0.22,
    groove_dir="v", pitch=0.15, gap=0.004, brace=False,
    mould=False, raised=False,
    relief=None, relief_slot="insert", cell=0.12, relief_bar=0.012,
    cell_lattice=0.10, bar_lattice=0.012, lattice_glass=True,
    studs=False, stud_pitch=0.17, straps=False,
    handle="lever_m", pull_len=1.0, threshold=False,
)


def full(cfg):
    c = dict(DEFAULTS); c.update(cfg); return c


def kinds_of(cfg):
    c = full(cfg); d = c["design"]
    if d == "rows":
        k = c["kinds"]; return set([k] if isinstance(k, str) else k)
    if d == "grid":
        return {"glass"} | ({c["bottom_kind"]} if c["bottom"] > 0 else set())
    if d == "slots": return {c["kinds"] if c["kinds"] != "panel" else "glass"}
    if d == "porthole": return {"porthole"}
    if d == "channel": return {"channel"}
    if d == "strip": return {c["kinds"]}
    return set()


def door_slots(cfg):
    c = full(cfg); K = kinds_of(c)
    s = ["door", "frame"]
    if c["handle"] != "none" or c["studs"] or c["straps"] or K & {"channel", "porthole"}: s.append("handle")
    if K & {"glass", "reeded", "porthole"} or ("lattice" in K and c["lattice_glass"]): s.append("glass")
    if K & {"cane", "lattice", "chalk"} or (c["relief"] and c["relief_slot"] == "insert"): s.append("insert")
    if c["mech"] == "barn": s.append("track")
    if c["threshold"]: s.append("threshold")
    return s
