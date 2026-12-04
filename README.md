# Bayu dan Bayangannya — Cerita Pendek Terbaik untuk Animasi

[![make.fun · u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6.svg)](https://make.fun/bounties/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)
[![rank](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/Kopler12/kopler-cerita-pendek/rank.svg)](https://make.fun/bounties/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)
[![reward](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/Kopler12/kopler-cerita-pendek/reward.svg)](https://make.fun/bounties/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)

Satu cerita pendek orisinal — 789 karakter — ditulis untuk divisualkan
menjadi animasi AI: setiap ketukannya adalah satu frame yang bisa
dilukis.

`main.py` menulis cerita ini ke `/output/entry.txt`:

> Bayu berlomba dengan bayangannya sendiri di trotoar gang sempit — siapa yang sampai ke ujung duluan. Suatu senja, bayangannya berhenti, menoleh, lalu berlari sendiri ke arah sebaliknya, masuk ke rumah-rumah, ke gang-gang yang tak pernah Bayu datangi. Bayu mengejarnya semalaman: melewati pasar yang tutup, jembatan berkarat, sampai ke tepi laut, tempat bayangannya berdiri di atas air, menunjuk ke arah kapal kecil yang berlayar menjauh. Di kapal itu, ayahnya melambaikan tangan — ayah yang selama ini hanya ada di foto kusam di dinding. Bayu mengerti: bayangannya bukan lari darinya, melainkan menunjukkan jalan pulang. Sejak malam itu, setiap kali senja tiba, Bayu dan bayangannya berjalan berdampingan, tidak lagi berlomba, menuju rumah — karena seseorang yang ditunggu akhirnya pulang.

## Kenapa cerita ini mudah dianimasikan

- **Satu tokoh, satu bayangan** — desain karakter sederhana, dan
  bayangannya sendiri adalah efek visual utamanya: ia bisa berhenti,
  menoleh, dan berlari berlawanan arah.
- **Lokasi berurutan dan ikonik** — gang sempit, pasar yang tutup,
  jembatan berkarat, tepi laut, kapal kecil: lima set yang jelas
  berpindah seperti storyboard.
- **Satu momen emosional puncak** — bayangan berdiri di atas air
  menunjuk kapal, dan ayah melambaikan tangan dari geladak.
- **Akhir yang menutup lingkaran** — lomba di awal menjadi jalan
  berdampingan di akhir; busur ceritanya utuh dalam 789 karakter.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` memvalidasi entry sebelum menulisnya: teks UTF-8, 1–1000
karakter, bukan hanya spasi, tanpa spasi di awal/akhir — lalu
memverifikasi file di disk byte-per-byte sesudah ditulis. Bila entry
pernah bergeser dari brief, program menolak dengan keras dan tidak
menulis apa pun.

## Entry

- Competition: [Cerita Pendek Terbaik untuk Animasi AI](https://make.fun/bounties/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6) on make.fun
- Prize: $2
- Gate: `/output/entry.txt` must be UTF-8 text of 1 to 1000 characters, not only white space.

## License

MIT — see [LICENSE](LICENSE).
