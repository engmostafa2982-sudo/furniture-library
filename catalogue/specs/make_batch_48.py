"""Writes batch_48_monochrome_d.json: 40 monochrome colourways of approved designs from batches 30-38.
See mono_refinish.py. Run: python3 -I catalogue/specs/make_batch_48.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mono_refinish as MR
OUT = "batch_48_monochrome_d.json"
src = MR.sources(["batch_3[0-8]_*.json"])
items = MR.make("48-monochrome-d", OUT, src[120:160], MR.taken_codes(exclude=(OUT,)))
assert len(items) == 40
print(len(src), "sources;", len(items), "items")
