"""Make sample-data/streets.csv.gz from OpenStreetMap. You do not need to run this: the file is in the repository.

  python sample-data/make_streets.py                 download today's streets (they will differ from the file here)
  python sample-data/make_streets.py download.json   use an Overpass answer saved earlier

Needs only the Python standard library.
"""
import csv
import gzip
import io
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().parent / "streets.csv.gz"
BOX = "-6.9895,107.5255,-6.8169,107.7595"      # south, west, north, east: Kota Bandung plus 0.02 degrees
CLASSES = "motorway|trunk|primary|secondary|tertiary|unclassified|residential|living_street"
QUERY = f'[out:json][timeout:170];way["highway"~"^({CLASSES})(_link)?$"]({BOX});out body geom;'

# Who may use a street. The most specific tag decides: motorcar, then motor_vehicle, vehicle and access.
ACCESS = ("motorcar", "motor_vehicle", "vehicle", "access")
OPEN = {"yes", "permissive", "designated", "destination", "discouraged"}


def open_to_cars(tags):
    rule = next((tags[k] for k in ACCESS if k in tags), "yes")
    return rule in OPEN and tags.get("area") != "yes"


if len(sys.argv) > 1:
    answer = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
else:
    request = urllib.request.Request("https://overpass-api.de/api/interpreter",
                                     data=urllib.parse.urlencode({"data": QUERY}).encode(),
                                     headers={"User-Agent": "tsp-tutorial/1.0"})
    answer = json.loads(urllib.request.urlopen(request, timeout=200).read())
if "remark" in answer:
    sys.exit(f"Overpass did not finish: {answer['remark']}")

ways = answer["elements"]
kept = sorted((w for w in ways if open_to_cars(w["tags"])), key=lambda w: w["id"])
text = io.StringIO()
rows = csv.writer(text, lineterminator="\n")
rows.writerow(["osm_id", "highway", "oneway", "junction", "wkt"])
for w in kept:
    line = ", ".join(f"{p['lon']:.7f} {p['lat']:.7f}" for p in w["geometry"])
    rows.writerow([w["id"], w["tags"]["highway"], w["tags"].get("oneway", ""), w["tags"].get("junction", ""),
                   f"LINESTRING({line})"])
OUT.write_bytes(gzip.compress(text.getvalue().encode(), 9, mtime=0))
print(f"OpenStreetMap as of {answer['osm3s']['timestamp_osm_base']}: kept {len(kept):,} of {len(ways):,} ways, "
      f"{OUT.stat().st_size / 1e6:.1f} MB")
