# Traveling Salesman Problem

Tutorial dari [OSGeo Indonesia](https://osgeo.id/). English: [README.md](README.md).

**Baca di [osgeo.id/traveling-salesman-problem](https://osgeo.id/traveling-salesman-problem/)**, dalam bahasa Indonesia atau bahasa Inggris.

Temukan putaran terbaik melalui lima belas kafe di Bandung dengan satu kueri SQL, selesaikan lagi di jalan sebenarnya
dengan pgRouting dan GRASS, lalu ukur seberapa baik setiap jawabannya. Bab terakhir merencanakan satu hari kerja
seorang teknisi yang mengunjungi dua puluh puskesmas.

| | Chapter | Bab |
|---|---|---|
| 1 | [The best tour in one SQL query](en/01-exact-in-sql.ipynb) | [Rute terbaik dalam satu kueri SQL](id/01-exact-in-sql.ipynb) |
| 2 | [Real roads with pgRouting](en/02-roads-pgrouting.ipynb) | [Jalan sebenarnya dengan pgRouting](id/02-roads-pgrouting.ipynb) |
| 3 | [The same roads in GRASS](en/03-grass-network.ipynb) | [Jalan yang sama di GRASS](id/03-grass-network.ipynb) |
| 4 | [How good is your tour?](en/04-scoreboard.ipynb) | [Seberapa baik rute Anda?](id/04-scoreboard.ipynb) |
| 5 | [Twenty puskesmas in one day?](en/05-puskesmas-day.ipynb) | [Dua puluh puskesmas dalam sehari?](id/05-puskesmas-day.ipynb) |

## Menjalankan bab-bab

1. Pasang PostgreSQL dengan PostGIS dan pgRouting (Bab 1, bagian 1).
2. Buat environment: `conda env create -f environment.yml`.
3. Atur koneksi basis data di [`config.yml`](config.yml).
4. Buka notebook di `id/` atau `en/` dengan kernel environment tersebut, lalu jalankan secara berurutan.

Notebook yang sudah selesai disimpan bersama keluaran dari eksekusi penulis; menjalankannya akan mengganti keluaran itu dengan
keluaran Anda.

## Asal angka-angka

Setiap angka dalam bab berasal dari sel keluaran di bab yang sama atau dari satu baris di daftar sumber,
[`ledger.md`](ledger.md), yang menyebutkan bagaimana angka itu diukur atau dari mana dibaca.

## Susunan repositori

| Path | Isinya |
|---|---|
| `en/`, `id/` | bab-bab berupa notebook beserta keluarannya, dan halaman depan, dalam bahasa Inggris dan bahasa Indonesia |
| `sample-data/` | data untuk bab-bab dan skrip yang membuatnya; lihat [README](sample-data/README.md)-nya |
| `tutorial.yml`, `ledger.md`, `config.yml` | daftar bab, sumber, dan pengaturan yang diubah pembaca |
| `tools/`, `assets/`, `_quarto.yml` | yang membangun situs web |

## Berkontribusi

Koreksi, bab baru, dan terjemahan sangat diterima: lihat [CONTRIBUTING.id.md](CONTRIBUTING.id.md).

## Pengelola dan lisensi

Dikelola oleh Benny Istanto untuk OSGeo Indonesia. Pertanyaan dan koreksi:
[issues](https://github.com/osgeoid/traveling-salesman-problem/issues).

Kode berlisensi [Mozilla Public License 2.0](LICENSE); teks dan gambar berlisensi [CC BY 4.0](LICENSE-CONTENT.md).
Data mengikuti ketentuannya masing-masing: lihat [`sample-data/README.md`](sample-data/README.md).
