# The Traveling Salesman Problem

A tutorial by [OSGeo Indonesia](https://osgeo.id/). Bahasa Indonesia: [README.id.md](README.id.md).

**Read it at [osgeo.id/traveling-salesman-problem](https://osgeo.id/traveling-salesman-problem/)**, in English or Bahasa Indonesia.

Find the best loop through fifteen cafes in Bandung with one SQL query, solve it again on real streets with pgRouting and
GRASS, and measure how good each answer is. The last chapter plans a working day
for a technician who visits twenty puskesmas.

| | Chapter | Bab |
|---|---|---|
| 1 | [The best tour in one SQL query](en/01-exact-in-sql.ipynb) | [Rute terbaik dalam satu kueri SQL](id/01-exact-in-sql.ipynb) |
| 2 | [Real roads with pgRouting](en/02-roads-pgrouting.ipynb) | [Jalan sebenarnya dengan pgRouting](id/02-roads-pgrouting.ipynb) |
| 3 | [The same roads in GRASS](en/03-grass-network.ipynb) | [Jalan yang sama di GRASS](id/03-grass-network.ipynb) |
| 4 | [How good is your tour?](en/04-scoreboard.ipynb) | [Seberapa baik rute Anda?](id/04-scoreboard.ipynb) |
| 5 | [Twenty puskesmas in one day?](en/05-puskesmas-day.ipynb) | [Dua puluh puskesmas dalam sehari?](id/05-puskesmas-day.ipynb) |

## Running the chapters

1. Install PostgreSQL with PostGIS and pgRouting (Chapter 1, section 1).
2. Create the environment: `conda env create -f environment.yml`.
3. Set the database connection in [`config.yml`](config.yml).
4. Open the notebooks in `en/` or `id/` with that environment's kernel and run them in order.

Finished notebooks are stored with the outputs of the author's run; running them replaces those outputs with yours.

## Where the numbers come from

Every number in the chapters comes from a cell output in the same chapter or from a row of the source ledger,
[`ledger.md`](ledger.md), which says how it was measured or where it was read.

## Repository layout

| Path | What it holds |
|---|---|
| `en/`, `id/` | the chapters as notebooks with outputs, and the home pages, in English and Bahasa Indonesia |
| `sample-data/` | the data of the chapters and the scripts that made them; see its [README](sample-data/README.md) |
| `tutorial.yml`, `ledger.md`, `config.yml` | the list of chapters, the sources, and the settings that readers change |
| `tools/`, `assets/`, `_quarto.yml` | what builds the website |

## Contributing

Corrections, new chapters and translations are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md).

## Maintainer and licence

Maintained by Benny Istanto for OSGeo Indonesia. Questions and corrections:
[issues](https://github.com/osgeoid/traveling-salesman-problem/issues).

Code under the [Mozilla Public License 2.0](LICENSE); text and figures under [CC BY 4.0](LICENSE-CONTENT.md).
The data keep their own terms: see [`sample-data/README.md`](sample-data/README.md).
