# Taksonomi Dataset Stiker Meme Jomok

Tujuan: data latih/referensi agar agen bisa meniru dan membuat stiker meme jomok
dengan selera humor yang sama. Setiap gambar dilabeli di metadata.csv, folder
dipisah per kategori karakter utama.

## 1. Kategori karakter (folder utama)
- `rusdi/` — Mas Rusdi (topi biru, pose pangkas rambut, ekspresi datar/santai)
- `amba/` — Mas Amba / Ambatukam (Dreamybull, senyum lebar, tatapan kamera)
- `fuad/` — Mas Fuad (badan kekar, pose santai/curhat)
- `si_imut/` — Si Imut
- `ragnamok/` — Ragnamok
- `suki/` — Suki
- `king_nasir/` — King Nasir
- `jomokerto_ngawi/` — lore Ngawi/Jomokerto, Raja Firngawi, dsb.
- `figur_lain/` — figur jomok lain yang belum punya nama lore tetap
- `campuran/` — dua figur atau lebih dalam satu stiker / kolase

## 2. Gaya teks timpa (kolom `gaya_teks`)
- `impact_atas_bawah` — font Impact kapital putih outline hitam, teks di atas
  dan/atau bawah gambar (format meme klasik). Contoh: "BERPOTENSI TINGGI",
  "AKU SELALU SABAR / SAAT DIHINA".
- `impact_satu_baris` — satu baris kapital besar, biasanya di bawah.
  Contoh: "LAWAK CIK".
- `teks_bebas_kecil` — teks kecil santai, huruf campur, posisi bebas mengikuti
  ruang kosong. Contoh: "aku dulu / ceria", "Fu'ad 45 curhat bang denny sumargo".
- `label_panah` — label kecil + panah menunjuk bagian gambar.
  Contoh: "PURA PURA FOKUS" dengan panah merah.
- `plesetan_akronim` — kata dipelesetkan jadi kepanjangan absurd.
  Contoh: "ENTOT = enak total", "SEPOR = SEPUH PORNHO", "Lu tau gak
  kepanjangan dari PLTN?".
- `dialog_caption` — teks berperan sebagai omongan/curhatan figur, gaya
  caption chat. Contoh: "YAH Bukan my istri / SKIP AJA coy".
- `logo_parodi` — teks meniru logo brand/game yang dipelesetkan.
  Contoh: "LAGI MAIN ROBLOX" dengan logo Roblox, "CORE TIM MEMEK".
- `tanpa_teks` — figur saja tanpa timpaan (sedikit saja, buat referensi pose).

## 3. Gaya desain visual (kolom `gaya_desain`)
- `closeup_wajah` — crop wajah memenuhi frame, ekspresi jadi punchline.
- `setengah_badan` — figur setengah badan, pose/otot terlihat.
- `full_body` — figur utuh di lingkungan (jalan, kamar, gym).
- `edit_absurd` — editan surreal: pelangi, glow, monster, distorsi wajah,
  tempelan objek tidak nyambung.
- `screenshot` — tangkapan layar chat/game/video dengan teks timpa.
- `kolase` — gabungan beberapa gambar/panel.
- `stiker_cutout` — figur dipotong dari latar, gaya stiker WA.

## 4. Fungsi humor (kolom `fungsi_humor`)
- `reaksi` — stiker reaksi buat balas chat (ketawa, sabar, skip, peduli).
- `gombal_jomok` — rayuan/ajakan absurd khas lore jomok.
- `flexing` — pamer badan/ketampanan/kekuatan secara lebay.
- `curhat` — keluhan/cerita sedih yang dibuat lucu.
- `denial` — penyangkalan lucu ("bukan my istri", "pura pura fokus").
- `ancaman_lucu` — ancaman/ultimatum absurd yang tidak serius.
- `plesetan_kata` — humor utama dari permainan kata/akronim.
- `lore_ngawi` — lelucon internal semesta Ngawi/karakter.

## 5. Kolom metadata.csv
filename, kategori_karakter, gaya_teks, gaya_desain, fungsi_humor,
teks_terbaca, sumber_url, halaman_sumber, query

`teks_terbaca` = teks timpa yang terbaca di gambar (transkrip persis,
termasuk kapitalisasi dan emoji bila ada). Ini kunci agar agen belajar
pola bahasa: kapital semua, ejaan sengaja salah, singkatan chat
(gw, lu, gak, coy, cik), campuran Inggris-Indonesia, punchline pendek.

## 6. Teknik pembuatan teks (kolom `teknik_teks`) — detail produksi
Ini yang membedakan stiker jomok/shitpost WA dari meme generator rapi:
- `teks_ketik_impact` — teks diketik baru font Impact/Anton kapital outline
  hitam, rapi satu font satu ukuran.
- `crop_kalimat` — kalimat dipotong (crop) dari stiker/meme lain lalu
  ditempel; tepi kotak potongan, latar beda warna, atau sisa gambar asal
  masih terlihat. Contoh teramati: "AKU SELALU SABAR / SAAT DIHINA" kata
  "SABAR", "SAAT", "DIHINA" masing-masing dalam kotak putih terpisah.
- `crop_kata_huruf` — disusun dari potongan kata bahkan huruf dari sumber
  beda-beda; ukuran/font/ketebalan antar kata tidak seragam, kadang huruf
  miring/bergeser. Contoh: "LO GAK PEDULI? / YANG NYURUH LU PEDULI SIAPA?"
  blok teks bertumpuk tidak sejajar; "ADA INFO DOKSLI TAK PAKCIK" kata
  "DOKSLI" jauh lebih besar dari kata lain.
- `tempelan_bar` — bar hitam/putih menimpa teks asli lalu teks baru di atas
  atau di sampingnya. Contoh: "Aku [bar]Kontol / Kau [bar]Kontol".
- `label_panah_lingkaran` — panah merah/lingkaran merah menunjuk objek,
  gaya screenshot penjelasan. Contoh: "ijin kompe" + panah merah.
- `emoji_tempel` — emoji besar ditempel sebagai punchline/reaksi
  (😂 di ujung kalimat, 😋, 😡).
- `screenshot_ui` — elemen UI asli ikut ter-crop (tombol "Ulangi", UI
  WhatsApp/game) dan jadi bagian lelucon.
- `burik_kompresi` — gambar sengaja/terlanjur sangat burik, pixelated,
  hasil forward berkali-kali; keburikan adalah penanda autentisitas
  shitpost, bukan cacat. Stiker HD rapi justru terasa "bukan stiker WA".
- `logo_parodi` — logo brand/game asli ditempel/dipelesetkan.

Satu stiker bisa punya 2 teknik: tulis gabungan dengan "+" mis.
`crop_kalimat+emoji_tempel`.

## 7. Kenapa dianggap lucu (kerangka analisis laporan)
Jangan mengarang: tiap klaim di laporan akhir harus menunjuk contoh file
di dataset dan/atau sumber tertulis.
- Incongruity: figur maskulin serius/kekar diberi caption curhat, gombal,
  atau kalimat sehari-hari yang tidak nyambung.
- Rekontekstualisasi + lokalisasi: figur asing diberi nama Jawa (Mas Rusdi,
  Mas Amba, Mas Fuad) dan lore lokal (Ngawi/Jomokerto), jadi terasa milik
  komunitas.
- Pengulangan & lore: karakter sama muncul terus sampai ekspresi/pose saja
  sudah lucu tanpa teks; yang paham referensi merasa "orang dalam".
- Permainan bahasa: plesetan akronim, ejaan sengaja salah, singkatan chat,
  campuran Inggris-Indonesia, punchline 2-5 kata.
- Estetika burik & crop kasar: ketidaksempurnaan visual menandakan
  shitpost autentik hasil remix komunitas, bukan konten brand/AI rapi.
- Fungsi sosial stiker WA: reaksi cepat di chat (sabar, skip, lawak,
  peduli) — lucu karena tepat konteks percakapan, bukan berdiri sendiri.
- Tabu yang dibuat aman: humor homoerotik/plesetan kasar dibungkus absurd
  sehingga bisa dipakai bercanda antar teman.

Kolom metadata tambahan: teknik_teks, catatan_humor (1 kalimat kenapa
stiker ini lucu menurut kerangka di atas, menunjuk elemen konkretnya).

## 8. Kategori tambahan hasil pelabelan Pinterest
- `shitpost_umum/` — bukan figur jomok (Avatar, Angry Birds, grim reaper,
  mumi, merpati, dsb.) tapi satu ekosistem shitpost/stiker WA Indonesia yang
  sama: teks timpa, plesetan, crop kasar. Dipisah jujur, tidak dipaksa
  jadi kategori karakter jomok. Di dataset final: 29 file, semuanya dari
  board Pinterest.

## 9. Kategori tambahan batch v2 (454 gambar)
- `ricardo_milos/` — Ricardo Milos, bandana merah, pose flexing/genit;
  figur thugposting generasi awal yang jadi leluhur lore jomok. Di sticker.ly
  kebanyakan tanpa teks Indonesia: edit crossover (JoJo, perwira Soviet,
  Among Us, hati pink, greenscreen) dan pose ikonik sebagai bahan remix.
- `erwin_coek/` — Erwin Coek, catchphrase "PAKE NANYA" (pose dapur);
  catchphrase-nya bermigrasi jadi template: kostum hero Mobile Legends
  ditempel ke pose yang sama, versi tengkorak/grim reaper, versi anti
  "GUE SIH GAK NANYA".
- `si_imut/` — terisi 1 di v2: close-up wajah burik berlabel "SI IMUT"
  (nama lore ditempel ke wajah yang tidak imut-imut amat). Belum cukup
  untuk menyimpulkan ciri visual tetapnya.
- Tetap kosong di v2: `ragnamok/`, dan figur Rehan Wangsaff/Rehan WhatsApp,
  Kevin "nak ikot", Raja Firngawi tidak ditemukan contoh yang bisa
  dipastikan di sticker.ly maupun image-search (query-nya 0 hasil/tidak
  relevan). Jangan mengarang ciri visualnya.
- Subgenre baru yang dicatat di laporan addendum v2 (bukan kategori folder):
  seri "AKU <identitas>" Rusdi, meta-admin grup WA, label panah/lingkaran
  gaya bukti forensik, crop kata paragraf, penamaan figur tak bernama
  jadi lore lewat caption (Ryan BATAGOR, RAHMAT TOYOTA).
