"""Writes batch_45_monochrome_a.json: 40 monochrome colourways of approved designs from batches 30-38.
See mono_refinish.py. Run: python3 -I catalogue/specs/make_batch_45.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mono_refinish as MR
OUT = "batch_45_monochrome_a.json"
src = MR.sources(["batch_3[0-8]_*.json"])
items = MR.make("45-monochrome-a", OUT, src[0:40], MR.taken_codes(exclude=(OUT,)))
assert len(items) == 40
print(len(src), "sources;", len(items), "items")
