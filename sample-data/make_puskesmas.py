"""Make sample-data/puskesmas.csv from healthsites.io: every site with "puskesmas" in its name.

You do not need to run this: the file is in the repository.

  python sample-data/make_puskesmas.py                     download today's file, 18 MB (it will differ from the one here)
  python sample-data/make_puskesmas.py indonesia.geojson   use a file saved earlier

Needs only the Python standard library.
"""
import csv
import json
import sys
import urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().parent / "puskesmas.csv"
# the same box as make_streets.py
WEST, SOUTH, EAST, NORTH = 107.5255, -6.9895, 107.7595, -6.8169
PAGE = "https://data.humdata.org/api/3/action/package_show?id=indonesia-healthsites"


def fetch(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "tsp-tutorial/1.0"}), timeout=200).read()


if len(sys.argv) > 1:
    sites = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
else:
    files = json.loads(fetch(PAGE))["result"]["resources"]
    sites = json.loads(fetch(next(f["url"] for f in files if f["name"] == "indonesia-healthsites-geojson")))


def corners(coordinates):
    """Every point of a geometry, however deep its lists are."""
    if isinstance(coordinates[0], (int, float)):
        yield coordinates[:2]
    else:
        for part in coordinates:
            yield from corners(part)


rows = []
for site in sites["features"]:
    p = site["properties"]
    if not site["geometry"] or "puskesmas" not in (p["name"] or "").lower():
        continue
    x, y = zip(*corners(site["geometry"]["coordinates"]))
    lon, lat = (min(x) + max(x)) / 2, (min(y) + max(y)) / 2         # the centre of a building outline
    if WEST <= lon <= EAST and SOUTH <= lat <= NORTH:
        rows.append([f"{p['osm_type']}/{int(p['osm_id'])}", p["name"], p["amenity"] or "",
                     (p["changeset_timestamp"] or "")[:10], f"{lon:.6f}", f"{lat:.6f}"])
rows.sort()
with OUT.open("w", encoding="utf-8", newline="") as f:
    out = csv.writer(f, lineterminator="\n")
    out.writerow(["osm_id", "name", "amenity", "edited", "lon", "lat"])
    out.writerows(rows)
print(f"{len(sites['features']):,} sites in Indonesia, {len(rows)} named puskesmas here, {OUT.stat().st_size / 1e3:.0f} kB")
