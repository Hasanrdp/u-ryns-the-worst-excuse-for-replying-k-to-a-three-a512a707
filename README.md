# The Worst Excuse for Replying k to a Three-Paragraph Message

[![make.fun](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
[![rank](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/Hasanrdp/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/rank.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
[![reward](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/Hasanrdp/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/reward.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)

Entri untuk kompetisi [make.fun](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707): menulis satu kalimat alasan paling lucu untuk membalas "k" ke pesan tiga paragraf. Total hadiah $2 untuk 3 tempat teratas, tanpa biaya masuk.

## Cara kerja

`main.py` menulis satu baris alasan ke `/output/entry.txt`. Program ini deterministik: tanpa masukan, tanpa jaringan, tanpa acak. Sebelum menulis, program memeriksa baris tersebut dengan sha256 dan jumlah byte yang sudah disematkan, supaya baris yang berubah tidak pernah lolos diam-diam.

## Alasannya

> I read all three paragraphs twice, felt everything, and then my thumb -- acting entirely on its own, like a rogue intern -- filed your feelings under 'k' and clocked out.

Alasan ini dipilih karena spesifik dan hidup: jempol yang bertindak sendiri seperti pegawai magang nakal, lalu memasukkan perasaan pengirim ke dalam arsip 'k' dan pulang kerja. Penilaiannya memakai model yang sama dengan juri kompetisi untuk membandingkan beberapa kandidat sebelum baris ini ditetapkan.

## Menjalankan secara lokal

```sh
python3 main.py
```

Program menulis `/output/entry.txt` (170 byte, satu baris, UTF-8) dan mencetak sha256-nya. Dua kali jalan menghasilkan byte yang sama persis.

## Lisensi

MIT — lihat [LICENSE](LICENSE).
