# Sample data

## cafes.csv

Fifteen coffee stops in Kota Bandung, Indonesia, chosen by hand for this tutorial. They are an example for a routing
problem, not a ranking or a travel guide: whether each place is open today was not checked.

| Column | Meaning |
|---|---|
| `id` | 0 to 14. Stop 0 is where the tour starts and ends; the others are in alphabetical order |
| `name` | the name in OpenStreetMap |
| `lon`, `lat` | position in degrees (EPSG:4326). For a place mapped as a building outline, the centre of its bounding box |
| `osm_id` | the OpenStreetMap object, for example <https://www.openstreetmap.org/node/12843721485> |

Source: © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), downloaded with the Overpass API on
2026-12-03, under the [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/). This file is
under the same licence, not the licences of the rest of the repository.

## streets.csv.gz

The streets of Kota Bandung and a margin of 0.02 degrees around its bounding box: 45,226 lines, used from Chapter 2 on.

| Column | Meaning |
|---|---|
| `osm_id` | the OpenStreetMap way |
| `highway` | class of the street, from `motorway` to `living_street`, with the `_link` classes of slip roads |
| `oneway` | the `oneway` tag: `yes`, `no`, `-1` (one-way against the drawn direction), `alternating` or empty |
| `junction` | the `junction` tag, for example `roundabout`, or empty |
| `wkt` | the line as text, longitude and latitude in degrees (EPSG:4326), with the 7 decimals of OpenStreetMap |

Only streets open to cars are included. The most specific tag decides: `motorcar`, then `motor_vehicle`, `vehicle` and
`access`. Its value must be `yes`, `permissive`, `designated`, `destination` or `discouraged`; a street with none of these
tags counts as open. Opening hours (`access:conditional`) and turn restrictions are not used.

`make_streets.py` made the file. Running it again downloads today's streets, which will differ.

Source: © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), downloaded with the Overpass API on
2026-12-03, under the [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/). This file is
under the same licence, not the licences of the rest of the repository.

## cafe-pool.csv

Every cafe with a name in OpenStreetMap in the same area as the streets: 524 positions, from which Chapter 4 draws its random
sets.

| Column | Meaning |
|---|---|
| `id` | 1 to 524 |
| `lon`, `lat` | position in degrees (EPSG:4326). For a place mapped as a building outline, the centre of its bounding box |
| `osm_id` | the OpenStreetMap object |

`make_cafe_pool.py` made the file. Running it again downloads today's cafes, which will differ.

Source: © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), downloaded with the Overpass API on
2026-12-03, under the [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/). This file is
under the same licence, not the licences of the rest of the repository.

## puskesmas.csv

The 48 sites with "puskesmas" in their name in the same area as the streets, for Chapter 5. They are as healthsites.io publishes
them: some have no name of their own, one is closed and one is there twice. The chapter cleans them up. This is not the official list of
puskesmas.

| Column | Meaning |
|---|---|
| `osm_id` | the OpenStreetMap object |
| `name` | the name in OpenStreetMap |
| `amenity` | the `amenity` tag, or empty |
| `edited` | date of the last edit in OpenStreetMap |
| `lon`, `lat` | position in degrees (EPSG:4326). For a place mapped as a building outline, the centre of its bounding box |

`make_puskesmas.py` made the file. Running it again downloads today's sites, which will differ.

Source: [healthsites.io](https://healthsites.io/), from © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright),
downloaded from the [Humanitarian Data Exchange](https://data.humdata.org/dataset/indonesia-healthsites) (file of 2026-09-29), under the
[Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/). This file is under the same licence, not the licences of
the rest of the repository.

## kecamatan.csv

The borders of 55 kecamatan (districts) in and around Kota Bandung, for the maps of Chapters 1 and 5. They are simplified by up to about 20
metres and are for orientation only, not for legal or administrative use.

| Column | Meaning |
|---|---|
| `code` | Kemendagri code of the kecamatan, for example `32.73.02` |
| `kecamatan`, `regency` | its name, and the kabupaten or kota it belongs to |
| `wkt` | the area as text, longitude and latitude in degrees (EPSG:4326) |

`make_kecamatan.py` made the file from the national layer.

Source: Badan Informasi Geospasial (BIG), kecamatan boundaries of Indonesia, release 2026-06-01. This is public data: BIG offers the
layer for the whole country [for download](https://s.id/Fe6tI) (`BATASWILAYAH_KECAMATAN_20260601.gdb.zip`), and its portal is
[Ina-Geoportal](https://tanahair.indonesia.go.id/portal-web/). The files name no particular licence, so this file is not under the
licences of the rest of this repository. Credit BIG when you use it.
