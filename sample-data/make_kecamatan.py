"""Make sample-data/kecamatan.csv from BIG's kecamatan layer. You do not need to run this: the file is in the repository.

  python sample-data/make_kecamatan.py kecamatan.parquet

The input is the national layer as GeoParquet, with the columns WADMKC (kecamatan) and WADMKK (kabupaten or kota).
BIG offers the layer for download as a file geodatabase: https://s.id/Fe6tI
Needs geopandas and shapely 2.1 or later.
"""
import csv
import sys
from pathlib import Path

import geopandas as gpd
import shapely

OUT = Path(__file__).resolve().parent / "kecamatan.csv"
BOX = (107.5255, -6.9895, 107.7595, -6.8169)   # west, south, east, north: the same box as make_streets.py
TOLERANCE = 20                                 # metres

layer = gpd.read_parquet(sys.argv[1], bbox=BOX)
layer = layer[layer.intersects(shapely.box(*BOX))]
flat = gpd.GeoSeries(shapely.force_2d(layer.geometry.values), crs=4326).to_crs(32748)
# simplify the shared borders once, so that neighbours still fit together
simple = gpd.GeoSeries(shapely.coverage_simplify(flat.values, TOLERANCE), crs=32748).to_crs(4326)
assert simple.is_valid.all()

# BIG writes kabupaten without a prefix ("Bandung") and cities with one ("Kota Bandung")
regency = [n if n.startswith("Kota ") else f"Kabupaten {n}" for n in layer.WADMKK]
rows = sorted(zip(layer.KDCPUM, layer.WADMKC, regency, shapely.to_wkt(simple.values, rounding_precision=5)))
with OUT.open("w", encoding="utf-8", newline="") as f:
    out = csv.writer(f, lineterminator="\n")
    out.writerow(["code", "kecamatan", "regency", "wkt"])
    out.writerows(rows)
print(f"{len(rows)} kecamatan, {OUT.stat().st_size / 1e3:.0f} kB")
