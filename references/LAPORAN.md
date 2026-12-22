# Laporan Dataset Stiker Meme Jomok (210 gambar)

Dataset referensi buat agen yang mau meniru/membuat stiker meme jomok dengan
selera humor yang sama. Isi zip: folder per kategori karakter, `metadata.csv`
(210 baris, tiap gambar dilabeli kategori, gaya teks, gaya desain, fungsi
humor, teknik pembuatan teks, transkrip teks, catatan kenapa lucu, dan URL
sumber), `TAKSONOMI.md`, laporan ini, dan contact sheet per kategori
(`contact_<kategori>.jpg`).

Sumber gambar: 146 dari API publik sticker.ly (pack stiker WA), 45 dari board
Pinterest user (https://id.pinterest.com/Zskyrt/stiker-meme-jomok/, 233 pin,
yang bisa diambil bersih 50 pertama via widget resmi, 5 gagal 403), 19
tambahan sticker.ly. Dedupe hash persis: 0 duplikat antar sumber.

Catatan kejujuran label: kategori karakter hanya diberikan kalau figur/teksnya
memang menunjuk lore itu. Sisanya masuk `figur_lain` (figur jomok tanpa nama
lore yang bisa dipastikan) atau `shitpost_umum` (bukan figur jomok sama
sekali). Jadi angka kategori adalah hasil pelabelan konservatif, bukan sensus
populasi meme.

## 1. Ringkasan angka (dari metadata.csv final)

Total: **210 gambar**.

Per kategori karakter:
- figur_lain 75, shitpost_umum 29, campuran 27, fuad 27, rusdi 23, amba 18,
  suki 4, king_nasir 4, jomokerto_ngawi 3, si_imut 0, ragnamok 0.

Per gaya teks:
- impact_satu_baris 60, teks_bebas_kecil 55, impact_atas_bawah 54,
  logo_parodi 19, dialog_caption 9, plesetan_akronim 6, tanpa_teks 5,
  label_panah 2.

Per gaya desain:
- setengah_badan 92, closeup_wajah 67, edit_absurd 26, full_body 18,
  kolase 6, screenshot 1.

Per fungsi humor:
- reaksi 72, gombal_jomok 34, flexing 27, denial 24, lore_ngawi 20,
  curhat 18, plesetan_kata 9, ancaman_lucu 6.

Per teknik pembuatan teks (satu gambar bisa >1 teknik, jadi total >210):
- teks_ketik_impact 162, emoji_tempel 41, logo_parodi 20,
  label_panah_lingkaran 8, crop_kata_huruf 7, burik_kompresi 7,
  tempelan_bar 6, crop_kalimat 5, screenshot_ui 2, tidak_ada_teks 4.

Bacaan cepatnya: stiker jomok itu dominan **foto setengah badan/close-up +
satu baris teks kapital pendek** yang fungsinya **reaksi chat**. Yang bikin
khas bukan format dasarnya (itu format meme umum), tapi kombinasi figur,
bahasa, dan teknik produksinya di bawah.

## 2. Kategori karakter dan ciri visualnya

- **Rusdi (23)** — topi baseball (sering biru), ekspresi datar/santai, pose
  pangkas rambut. Dua sub-seri besar: reaksi pendek (`rusdi/jomok_sup_001.png`
  "APA COBA") dan seri editan berjas "AKU <institusi/jurusan>" dengan logo
  ditempel (`rusdi/jomok_add_201.png` "AKU USK", `rusdi/jomok_add_207.png`
  "AKU NITROGEN", `rusdi/jomok_add_208.png` "AKU SPBU"). Seri kedua ini
  bukti lokalisasi: satu figur asing "mengaku" semua kampus/jurusan Indonesia.
- **Amba / Ambatukam (18)** — rambut gimbal/dreadlock, kacamata, senyum lebar
  atau tatapan ke kamera. Caption-nya sering gombal/curhat
  (`amba/jomok_sup_031.png` "mau gue kokop juga?",
  `amba/jomok_sup_037.png` "TEPAR AKU WAK").
- **Fuad (27)** — badan paling kekar, sering telanjang dada, pose santai di
  kamar/gym/mobil. Caption curhat/gombal/flexing
  (`fuad/pin_007.jpg` "Fu'ad 45 curhat bang denny sumargo",
  `fuad/pin_043.jpg` "Jago public speaking").
- **Suki (4)** — sedikit, dan teksnya justru sering menyerang Suki sebagai
  "member grup" yang harus diviralkan (`suki/jomok_sup_070.png` "Diduga
  MEMBER grup SUKI ... VIRALKAN!!! DASAR MEMBER SUKI",
  `suki/jomok_sup_067.png` "brisik kau suki"). Suki di dataset ini lebih
  berfungsi sebagai kambing hitam lore daripada figur utama.
- **King Nasir (4)** — flexing otot, satu editan api bertuliskan KING NASIR
  (`king_nasir/jomok_sup_071.jpg`), sisanya tanpa teks: pose ototnya sendiri
  yang jadi stiker.
- **Jomokerto/Ngawi (3)** — lore tempat: `jomokerto_ngawi/jomok_sup_077.jpg`
  "$AMBA AMBA NGAWI", `jomokerto_ngawi/jomok_sup_075.png` "es krim khas
  ngawi" dengan panah merah. Kecil di dataset, tapi ini inti lore-nya
  (lihat bagian 5).
- **Campuran (27)** — dua figur atau lebih: bestie/sahabat
  (`campuran/jomok_sup_137.png` "Lof you sahabat Jomok ku KITA BESTIE"),
  sirkel (`campuran/jomok_sup_138.png` "SIRKEL BOGOR"), dialog dua orang
  (`campuran/pin_044.jpg` "KESALAHAN TEKNIS").
- **Figur lain (75)** — figur jomok yang namanya tidak bisa dipastikan dari
  gambar/teksnya. Ini kategori terbesar karena pelabelan tidak menebak lore.
  Isinya tetap pola yang sama: figur maskulin + caption Indonesia pendek.
- **Shitpost umum (29)** — bukan jomok: Avatar biru
  (`shitpost_umum/pin_026.jpg` plesetan dipungkiri/dipungkanan), Angry Birds
  (`shitpost_umum/pin_031.jpg` "GAJADI BERAK"), grim reaper
  (`shitpost_umum/pin_040.jpg` "MAKANYA KALO ADA INGPO ITU DIBACA"), merpati
  (`shitpost_umum/pin_020.jpg` "HAI SAYA MENGGUNAKAN WhatsApp"). Semuanya
  dari board Pinterest yang sama, jadi board itu memang campuran shitpost WA,
  bukan murni jomok. Kategori ini berguna sebagai pembanding: teknik teksnya
  sama, figurnya beda.
- **Si Imut & Ragnamok (0)** — tidak ketemu. Pencarian sticker.ly "si imut"
  mengembalikan 264 hasil tapi isinya emoji kuning dan scrunchie (bukan figur
  jomok); "ragnamok" 0 hasil. Di board Pinterest 50 pin pertama juga tidak
  ada. Dilaporkan apa adanya, tidak dikarang.

## 3. Style desain

- **Setengah badan (92) dan close-up wajah (67)** mendominasi: stiker WA
  dibaca sekilas di ukuran kecil, jadi ekspresi/pose harus langsung kebaca.
  Latar hampir selalu foto asli apa adanya (kamar, mobil, gym, jalan),
  bukan latar bersih.
- **Edit absurd (26)**: jas kartun ditempel ke badan Rusdi (seri "AKU ..."),
  pelangi di `shitpost_umum/pin_004.jpg` "ENTOT enak total", api di King
  Nasir. Editnya sengaja kasar, tepi tempelan kelihatan.
- **Kolase (6)** dan **screenshot (1)**: panel gabungan dan elemen UI yang
  ikut ter-crop (`figur_lain/pin_042.jpg` tombol "Ulangi").

## 4. Style teks dan teknik produksinya (ini bagian terpenting)

Teks hampir selalu **pendek (1-5 kata punchline), kapital atau bahasa chat,
ejaan sengaja salah** ("iijin kompe", "INGPO", "PEMBOHONK", "guwa", "keles"),
campuran Inggris-Indonesia ("my istri", "public speaking", "bestie").
Tapi yang membedakan stiker jomok dari meme generator rapi adalah **cara
teksnya dibuat**. Urutan dari paling umum di dataset:

### a. teks_ketik_impact (162) — diketik baru
Font Impact/Anton kapital putih outline hitam, atau varian caption Arial
bold outline untuk teks bebas kecil (`fuad/pin_007.jpg`). Satu font, satu
ukuran, rapi. Ini basisnya; teknik lain adalah penyimpangan dari ini.
Meniru: ketik kapital, outline hitam tebal, taruh di atas/bawah, jangan
di-center terlalu sempurna.

### b. emoji_tempel (41) — emoji sebagai punchline
Emoji besar ditempel di ujung kalimat atau menutup wajah
(`shitpost_umum/pin_008.jpg` "LAWAK CIK 😂", mata hati di
`figur_lain/jomok_sup_086.png` "TOWEWEW"). Fungsinya penanda nada: ini
bercanda. Meniru: satu emoji, ukuran besar, posisi agak nabrak teks.

### c. logo_parodi (20) — logo asli ditempel
Logo kampus/brand/game asli ditempel apa adanya, bukan digambar ulang
(seri Rusdi "AKU ...", `figur_lain/jomok_sup_081.png` "LAGI MAIN ROBLOX"
dengan logo Roblox). Resolusi logo sering beda dari foto. Meniru: tempel
logo PNG resolusi seadanya, jangan diselaraskan warnanya.

### d. label_panah_lingkaran (8) — gaya screenshot penjelasan
Panah merah/lingkaran merah menunjuk objek, seperti orang menjelaskan
screenshot (`shitpost_umum/pin_035.jpg` "iijin kompe" + panah merah,
`figur_lain/jomok_add_213.png` "MERESAHKAN" + lingkaran merah,
`shitpost_umum/pin_033.jpg` "Wallahualam" + lingkaran di mata kodok).
Meniru: panah merah tebal hasil coretan, label kecil di dekatnya.

### e. crop_kata_huruf (7) — disusun dari potongan kata/huruf
Teks bukan diketik, tapi **dirakit dari crop kata bahkan huruf dari stiker
lain**. Tanda pengenalnya: ukuran/font/ketebalan antar kata tidak seragam,
baris tidak sejajar, ada kata yang jauh lebih besar.
Contoh: `figur_lain/pin_046.jpg` "ADA INFO DOKSLI TAK PAKCIK" (DOKSLI
raksasa dibanding kata lain), `figur_lain/pin_016.jpg` "LO GAK PEDULI?
YANG NYURUH LU PEDULI SIAPA?" (blok bertumpuk miring),
`fuad/jomok_sup_114.png` pengingat sholat Jumat yang tiap katanya beda
ukuran/warna, `campuran/jomok_sup_143.png` "KAPAN YH adalah Caraku
Mengekspresikan Bahwa AKU JUGA MW" (campur kapital-kecil antar kata),
`suki/jomok_sup_070.png` gaya berita viral rakitan.
Meniru: ambil kata dari stiker berbeda, tempel dengan ukuran tidak sama,
biarkan tepi crop dan perbedaan latar terlihat. Jangan dirapikan.

### f. burik_kompresi (7) — keburikan sebagai autentisitas
Gambar pixelated hasil forward/screenshot berkali-kali
(`campuran/pin_011.jpg`, `figur_lain/pin_034.jpg` "hontoni",
`shitpost_umum/pin_013.jpg`). Di dataset ini yang dilabeli burik hanya yang
ekstrem; mayoritas gambar sebenarnya juga tidak HD. Stiker yang terlalu
bersih justru terasa bukan stiker WA. Meniru: turunkan resolusi/kompresi
JPEG secukupnya, jangan pakai gambar stok HD.

### g. tempelan_bar (6) — bar menimpa teks asli
Bar hitam/putih menutup teks lama, teks baru ditulis di atas/sampingnya,
sisa teks asli kadang masih mengintip. Contoh: `campuran/pin_011.jpg`
"Aku [bar]Kontol / Kau [bar]Kontol", `rusdi/jomok_add_204.png` "AKU [bar]TKR"
(bar menutup nama jurusan sebelumnya, jadi satu template dipakai ulang),
`figur_lain/jomok_sup_120.png` "KNP TUH Si [bar] Hitam",
`fuad/jomok_sup_064.png` "GORENGAN [coretan]REK".
Meniru: tutup kata lama dengan bar hitam polos, tulis kata baru dengan font
yang tidak sama persis.

### h. crop_kalimat (5) — kalimat utuh di-crop dari stiker lain
Satu frasa dipotong sebagai kotak lalu ditempel. Tanda pengenal: tepi kotak
lurus, latar kotak beda warna dari foto, kata-kata dalam kotak putih
terpisah. Contoh paling jelas: `figur_lain/pin_010.jpg` (dan kembarannya
dari sticker.ly `figur_lain/jomok_sup_048.png`) "AKU SELALU SABAR / SAAT
DIHINA" — kata SABAR, SAAT, DIHINA masing-masing dalam kotak putih sendiri.
Juga `shitpost_umum/pin_029.jpg` "TERTAWA TAPI [kotak]OKE GAS",
`campuran/jomok_sup_124.png` "aku dulu ceria / aku skrg kejam" dua panel
crop berdampingan, `figur_lain/jomok_sup_123.png` "IYA [kotak]bubub".
Meniru: crop frasa dari stiker lain lengkap dengan latar asalnya, tempel
tanpa feathering/blending.

### i. screenshot_ui (2) — elemen UI ikut jadi lelucon
Tombol/antarmuka asli ikut ter-crop: `figur_lain/pin_042.jpg` tombol
"Ulangi" di tengah wajah, `amba/jomok_sup_038.png` teks gaya dialog
WhatsApp "PILIH HAPUS UNTUK SEMUA ORANG ATAU ANDA TELAH DIKELUARKAN".

Kesimpulan teknik: stiker jomok adalah **remix berlapis**. Satu template
dipakai ulang dengan bar, kata diganti hasil crop, emoji ditempel, lalu
di-forward sampai burik. Ketidakrapian itu bukan cacat produksi, itu tanda
tangan komunitasnya.

## 5. Kenapa dianggap lucu, dan selera humor penggemarnya

Poin di bawah adalah observasi dari 210 gambar dataset (tiap poin ada contoh
file), disandingkan dengan sumber tertulis di bagian 7.

1. **Incongruity figur vs caption.** Figur maskulin/kekar/serius diberi
   kalimat curhat, gombal, atau sepele. `fuad/pin_007.jpg` badan kekar
   dibingkai "curhat bang denny sumargo"; `amba/jomok_sup_037.png` "TEPAR
   AKU WAK"; `figur_lain/pin_010.jpg` mengaku "SELALU SABAR SAAT DIHINA".
   Lucunya dari benturan citra macho vs isi kepala yang rapuh/manis.
2. **Lokalisasi dan lore Ngawi.** Figur asing diberi nama Jawa (Mas Rusdi,
   Mas Amba, Mas Fuad) dan semesta fiktif Ngawi/Jomokerto
   (`jomokerto_ngawi/jomok_sup_077.jpg` "$AMBA AMBA NGAWI",
   `figur_lain/jomok_add_219.png` "INI APA YA PLIS JAWA",
   `fuad/pin_041.jpg` "UWIS TO MAS"). Yang paham lore merasa orang dalam;
   yang tidak paham tetap dapat lucu permukaannya.
3. **Pengulangan karakter.** Figur yang sama muncul puluhan kali dengan
   caption beda (Rusdi 23, Fuad 27 di dataset ini saja), sampai pose/ekspresi
   tanpa teks pun sudah lucu (King Nasir tanpa teks, 3 dari 4 file-nya).
   Ini humor callback: tiap stiker baru menumpang kelucuan stiker lama.
4. **Permainan bahasa.** Plesetan akronim (`shitpost_umum/pin_004.jpg`
   ENTOT = enak total, `shitpost_umum/pin_026.jpg` dipungkiri/dipungkanan),
   ejaan salah yang disengaja ("iijin", "INGPO", "PEMBOHONK", "DOKSLI"),
   singkatan chat (gw, lu, gak, yh, bgt), campuran Inggris ("my istri",
   "bestie", "public speaking"). Punchline harus kebaca dalam 1 detik.
5. **Estetika burik dan crop kasar.** Kotak crop kelihatan, bar hitam
   menimpa teks, ukuran kata timpang, gambar pixelated (bagian 4e-4h).
   Bagi penggemarnya ini bukti stiker lahir dari remix komunitas, bukan
   konten brand/AI yang rapi. Kerapian justru membunuh lucunya.
6. **Fungsi reaksi di chat.** 72 dari 210 adalah stiker reaksi: sabar,
   skip, lawak, peduli, santai (`campuran/jomok_add_211.png` "SANTAI AJA
   KELES"). Stiker ini tidak harus lucu berdiri sendiri; lucunya muncul
   karena dikirim di momen percakapan yang tepat, menggantikan kalimat.
7. **Tabu yang dibuat aman lewat absurd.** Humor homoerotik dan kata kasar
   dibungkus plesetan dan situasi tidak masuk akal
   (`campuran/pin_044.jpg` "KESALAHAN TEKNIS",
   `campuran/jomok_sup_137.png` "Lof you sahabat Jomok ku"), sehingga bisa
   dipakai bercanda antar teman tanpa terasa menyerang orang tertentu.
   Sumber tertulis menyebut sisi kontroversialnya juga (bagian 7), jadi
   agen yang membuat stiker baru sebaiknya meniru absurdnya, bukan
   menargetkan orang/kelompok nyata.

Selera humornya ringkasnya: **cepat, receh, orang-dalam, dan sengaja tidak
rapi**. Bukan humor punchline cerdas, tapi humor pengenalan: "ini figur
yang sama, dengan kalimat yang persis gaya chat kita, ditempel sekasar
mungkin."

## 6. Panduan membuat stiker baru yang terasa autentik

Do:
- Pilih figur berpose/ekspresi kuat, crop setengah badan atau close-up,
  latar foto asli apa adanya.
- Punchline 1-5 kata, kapital atau bahasa chat, ejaan boleh salah satu-dua
  huruf, campur Inggris seperlunya. Tes: kebaca <1 detik di ukuran stiker WA.
- Pilih satu teknik teks utama: ketik Impact, atau lebih autentik lagi
  crop kalimat/kata dari stiker lain, tempelan bar, panah merah, emoji besar.
- Biarkan tepi crop, perbedaan font/ukuran antar kata, dan sisa teks asli
  terlihat. Tambahkan burik ringan (turun resolusi/kompresi) di akhir.
- Pakai lore yang sudah ada (nama karakter, Ngawi, "my istri", "bestie",
  "sabar saat dihina") supaya terasa callback, bukan karakter baru acak.
- Buat untuk fungsi reaksi yang jelas: membalas apa di chat?

Don't:
- Jangan terlalu rapi/HD ala AI: font seragam sempurna, latar bersih,
  pencahayaan studio, teks center presisi. Itu langsung terasa palsu.
- Jangan caption panjang seperti meme Facebook; stiker WA itu satu napas.
- Jangan menjelaskan leluconnya di dalam gambar.
- Jangan menargetkan orang/kelompok nyata; absurdnya ke figur lore dan
  situasi, bukan ke identitas orang.

## 7. Sumber tertulis (klaim budaya) vs observasi dataset

Yang di atas soal angka, teknik, dan contoh file adalah observasi langsung
dari 210 gambar. Klaim budaya berikut dari sumber tertulis:

- Jomok adalah meme internet Indonesia berhumor homoerotik dengan figur
  laki-laki berkulit hitam berotot; figur berulangnya antara lain Amba
  (Dreamybull), Rusdi, dan Mas Fuad; penyebarannya kuat lewat stiker
  WhatsApp. — https://id.wikipedia.org/wiki/Jomok_(meme_internet)
- Pembahasan fenomena meme jomok, karakter, dan humor absurdnya. —
  https://www.muhamadqli.com/2026/09/apa-itu-meme-jomok-mengenal-fenomena.html
- Lore Ngawi: Mas Amba dan Mas Rusdi dikaitkan warganet dengan Ngawi sampai
  jadi semesta fiktif (Jomokerto, Raja Firngawi), dan warga Ngawi mulai
  berdamai dengan tren itu. —
  https://mojok.co/liputan/urban/berkah-meme-jomok-perantau-ngawi-mas-amba-rusdi/
- Board sumber 45 gambar: https://id.pinterest.com/Zskyrt/stiker-meme-jomok/
  (233 pin; dataset ini hanya mengambil 50 pertama, 45 berhasil diunduh).

## 8. Keterbatasan

- Si Imut dan Ragnamok tidak ditemukan di sumber yang bisa diakses
  (sticker.ly: "si imut" isinya emoji/scrunchie, "ragnamok" 0 hasil;
  Pinterest hanya 50 dari 233 pin). Kategori itu kosong, bukan dilupakan.
- Pinterest hanya 50/233 pin karena widget resmi membatasi 50 dan board
  terkunci login untuk scroll penuh.
- figur_lain adalah kategori terbesar (75) karena nama lore tidak ditebak
  dari wajah; sebagian mungkin sebenarnya Rusdi/Amba/Fuad versi lain.
- Transkrip teks di metadata adalah bacaan visual dari contact sheet;
  stiker sangat burik mungkin punya kata yang terlewat.
- Hak cipta gambar milik pembuat/pemilik masing-masing. Dataset ini untuk
  referensi pribadi belajar style, bukan untuk redistribusi komersial.

## 9. Addendum v2 — dataset diperluas 210 → 454 gambar

Batch v2 menambah **244 gambar baru** (target 2x lipat terlampaui; total
**454**). Sumber semuanya sticker.ly (API publik, search + pack penuh),
disaring visual lewat contact sheet dalam 3 kelompok query (inti jomok /
lore terkait / shitpost sekeluarga), dedupe md5 terhadap 210 lama dan antar
kelompok, plus buang near-duplikat perceptual-hash yang teksnya sama
(11 file dibuang saat merge). File baru bernama `jomok_v2_NNN`.
Shitpost umum hanya 31 dari 244 tambahan (13%), jadi inti jomok/lore tetap
dominan.

### Angka baru (total 454, dari metadata.csv)

Per kategori: figur_lain 192, shitpost_umum 60, rusdi 48, campuran 47,
amba 36, fuad 29, ricardo_milos 17 (baru), erwin_coek 11 (baru),
jomokerto_ngawi 5, king_nasir 4, suki 4, si_imut 1 (baru terisi),
ragnamok 0.

Per gaya teks: impact_satu_baris 140, impact_atas_bawah 117,
teks_bebas_kecil 101, dialog_caption 30, tanpa_teks 27, logo_parodi 21,
label_panah 11, plesetan_akronim 7.

Per fungsi humor: reaksi 152, flexing 68, gombal_jomok 66, curhat 47,
lore_ngawi 37, denial 36, ancaman_lucu 34, plesetan_kata 14.

Per teknik (satu gambar bisa >1): teks_ketik_impact 317, emoji_tempel 95,
burik_kompresi 37, logo_parodi 30, tempelan_bar 27, crop_kata_huruf 25,
label_panah_lingkaran 19, crop_kalimat 14, screenshot_ui 8.

Yang paling naik dibanding v1: ancaman_lucu 6→34, tanpa_teks 5→27,
dialog_caption 9→30, label_panah 2→11, crop_kata_huruf 7→25,
tempelan_bar 6→27, burik_kompresi 7→37, screenshot_ui 2→8. Artinya
kesimpulan v1 soal basis format (setengah badan/close-up + teks kapital
pendek + fungsi reaksi) tetap berlaku, tapi spektrum teknik dan fungsi
ternyata jauh lebih lebar dari yang tertangkap 210 pertama.

### Figur/kategori baru

- **Ricardo Milos (17)** — bandana merah, pose flexing/genit, leluhur
  thugposting lore jomok. Di sticker.ly hampir semua tanpa teks Indonesia;
  gayanya edit crossover: JoJo, perwira Soviet, Among Us "Impostor", hati
  pink, greenscreen flex (`ricardo_milos/jomok_v2_100.png` satu-satunya
  teks lokal: "Metanol?"). Pelajaran buat agen: figur ini dipakai sebagai
  bahan pose/edit, caption lokal ditambahkan belakangan oleh komunitas.
- **Erwin Coek (11)** — catchphrase "PAKE NANYA" pose dapur
  (`erwin_coek/jomok_v2_101.png`). Catchphrase bermigrasi jadi template:
  kostum hero Mobile Legends ditempel ke pose yang sama (6 varian),
  versi tengkorak/grim reaper, versi anti "BUSET BRO / GUE SIH GAK NANYA".
  Satu kalimat ikonik cukup untuk menghidupkan satu figur.
- **Si Imut (1)** — akhirnya ada satu contoh berlabel eksplisit
  (`si_imut/jomok_v2_210.png` "SI IMUT", close-up burik). Satu file belum
  cukup untuk menyimpulkan ciri visual tetap; jangan mengarang.
- **Tetap kosong**: Ragnamok, Rehan Wangsaff/Rehan WhatsApp, Kevin
  "nak ikot", Raja Firngawi. Query sticker.ly-nya 0 hasil (15 query lore
  spesifik 0) dan image-search tidak relevan. King Nasir dan Suki tidak
  bertambah di v2 (pack King Nasir isinya dance animasi tanpa teks;
  "suki meme" ternyata ritsuki/bayi, bukan Suki lore; Fuad hanya +2).
  Figur-figur ini kemungkinan hidup di stiker WA/TikTok yang tidak
  terindeks sticker.ly.

### Style/genre baru yang penting buat skill

1. **Seri "AKU <identitas>"** — pose joget/flexing Rusdi yang sama persis
   ditempeli seragam coretan kasar + logo kampus/jurusan/klub, teks
   "AKU BOGA" (`rusdi/jomok_v2_002.png`), "AKU INFORMATIKA"
   (`rusdi/jomok_v2_011.png`), EMTEES, PERSIS, MANEJEMEN, PMR, POLTAR,
   MUHAMMADIYAH, AKPOL, PERTANIAN, TKR, UIN, AAU, UNSOED, SOSIOLOGI,
   APAT, MAU TERAWEH. Ini genre identitas-flexing massal: satu template,
   identitas diganti-ganti, tempelan_bar+logo_parodi jadi satu. Buat agen:
   format paling gampang diperluas ke identitas apa pun yang diminta user.
2. **Meta-admin grup WA** — subgenre ancaman/perintah yang aktornya admin:
   "INI PERINTAH ADMIN" (`figur_lain/jomok_v2_031.png`),
   "HATI-HATI SAAT KIRIM STIKER" (`figur_lain/jomok_v2_058.png`),
   "VERIFIKASI DUA LANGKAH BERHASIL" (`figur_lain/jomok_v2_226.png`),
   dugaan admin pemilik akun (lingkaran+panah), screenshot bubble chat
   asli. Humornya dari birokrasi grup yang dibuat seolah aparat.
3. **Label panah/lingkaran gaya bukti forensik** — panah/lingkaran merah
   menunjuk hidung, garis rambut, senyum, seolah menganalisis bukti:
   "sigma AMAT" (`figur_lain/jomok_v2_073.png`), "PASTI ORANG Sunda",
   "Tetap tersenyum... DEPRESI". Naik dari 2 ke 11 file gaya label_panah.
4. **Crop kata naik kelas jadi paragraf** — kalimat panjang denial/ancaman
   dirakit dari kata beda font/ukuran: "HALAH JEMBOD adalah Caraku
   Mengekspresikan Bahwa Aku GAK percaya" (`figur_lain/jomok_v2_051.png`),
   daftar keluarga "EMAK BAPAK OM TANTE..." (`figur_lain/jomok_v2_080.png`).
   Bukan cuma frasa 2-3 kata seperti kesan v1.
5. **Penamaan figur tak bernama jadi lore** — caption memberi nama absurd
   ke figur anonim: "Ryan BATAGOR" (`figur_lain/jomok_v2_131.png`),
   "RAHMAT TOYOTA" lengkap dengan sisa "new text" editor
   (`figur_lain/jomok_v2_152.png`), "SAHABAT HITAM", "Ambatudin"
   (`amba/jomok_v2_018.png`). Cara komunitas menciptakan karakter baru:
   tempel nama, ulangi.
6. **Crop kalimat kotak putih makin jelas** — kata "kesurupan"
   (`campuran/jomok_v2_122.png`) dan "OKE GAS"
   (`figur_lain/jomok_v2_165.png`) ditempel sebagai kotak crop di atas
   gambar, menguatkan teknik crop_kalimat v1.
7. **Shitpost sekeluarga yang memperluas teknik** — pantun "ikan sepat
   ikan tongkol" (`shitpost_umum/jomok_v2_234.png`), hewan bernama acak
   (lalat "amelia", `shitpost_umum/jomok_v2_243.png`), kutipan palsu
   Nikola Tesla (`shitpost_umum/jomok_v2_209.png`), dialog dua moai
   saling ejek botak (`shitpost_umum/jomok_v2_211.png`), plesetan
   LETMITING/ACUMALAKA. Tekniknya sama (crop, burik, reaksi), figurnya
   bebas — ini batas luar semesta humornya.
8. **Sisa UI/editor sebagai bahan** — "Audio tidak tersedia di lokasi
   Anda" ikut ter-crop di seri AKU UIN, sisa "new text" di RAHMAT TOYOTA.
   Ketidakbersihan produksi memang disengaja dipertahankan.

### Yang berubah dari kesimpulan v1

- Basis format tidak berubah, tapi v1 meremehkan: ancaman_lucu dan
  meta-admin, stiker tanpa teks (pose saja, terutama Ricardo), dialog
  caption, dan teknik crop/bar/panah. Skill yang hanya meniru Impact
  satu baris akan terasa sempit.
- Kategori figur ternyata bisa lahir dari catchphrase (Erwin) dan dari
  penamaan caption (Ryan BATAGOR), bukan hanya figur impor bernama Jawa.
- figur_lain tetap terbesar (192) karena pelabelan tidak menebak lore;
  sebagian isinya figur lokal Indonesia dan figur tak bernama yang
  sebenarnya mungkin karakter lore Sungut Lele.

### Keterbatasan v2

- Ragnamok, Rehan Wangsaff, Kevin nak ikot, Raja Firngawi tetap 0;
  Si Imut baru 1; King Nasir/Suki tidak bertambah. Sumber sticker.ly
  bias ke pack yang terindeks; lore yang hidup di WA/TikTok tidak
  tertangkap.
- Ricardo Milos kebanyakan tanpa teks Indonesia, jadi referensi
  caption-nya tipis.
- Transkrip dari contact sheet; stiker sangat burik mungkin ada kata
  terlewat. Hak cipta gambar milik pembuat masing-masing; dataset untuk
  referensi pribadi belajar style.
