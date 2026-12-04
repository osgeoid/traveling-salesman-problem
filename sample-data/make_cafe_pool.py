"""Make sample-data/cafe-pool.csv from OpenStreetMap. You do not need to run this: the file is in the repository.

  python sample-data/make_cafe_pool.py                 download today's cafes (they will differ from the file here)
  python sample-data/make_cafe_pool.py download.json   use an Overpass answer saved earlier

Needs only the Python standard library.
"""
import csv
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().parent / "cafe-pool.csv"
BOX = "-6.9895,107.5255,-6.8169,107.7595"      # the same box as make_streets.py
QUERY = f'[out:json][timeout:90];nwr["amenity"="cafe"]["name"]({BOX});out center tags;'

if len(sys.argv) > 1:
    answer = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
else:
    request = urllib.request.Request("https://overpass-api.de/api/interpreter",
                                     data=urllib.parse.urlencode({"data": QUERY}).encode(),
                                     headers={"User-Agent": "tsp-tutorial/1.0"})
    answer = json.loads(urllib.request.urlopen(request, timeout=200).read())
if "remark" in answer:
    sys.exit(f"Overpass did not finish: {answer['remark']}")

cafes = sorted(answer["elements"], key=lambda e: (e["type"], e["id"]))
with OUT.open("w", encoding="utf-8", newline="") as f:
    rows = csv.writer(f, lineterminator="\n")
    rows.writerow(["id", "lon", "lat", "osm_id"])
    for number, e in enumerate(cafes, 1):
        place = e.get("center", e)             # a building outline has a centre, a point has a position
        rows.writerow([number, f"{place['lon']:.6f}", f"{place['lat']:.6f}", f"{e['type']}/{e['id']}"])
print(f"OpenStreetMap as of {answer['osm3s']['timestamp_osm_base']}: {len(cafes)} cafes, {OUT.stat().st_size / 1e3:.0f} kB")
