# Riset Genre Meme — Sistem Perintah ala Meme Bot Kholik

> Konteks: user Indonesia, mahasiswa, selera stiker WA burik, jomok Rusdi/Amba/Fuad, absurd, sarkas kampus, libur. Skill sekarang `jomok_sticker_maker`, dataset 454 gambar. Target: perintah kayak `/jomok.libur`, `/kucing.mager`, dst.
> Metode: riset web 22 Des 2026 (browser.search). Klaim faktual asal-usul/figur dicantumkan URL-nya. Ketersediaan sticker.ly = perkiraan dari popularitas + cek cepat hasil search, BUKAN panen gambar. Angka tidak dikarang; kalau tidak ada sumber, ditulis perkiraan kualitatif (Banyak/Sedang/Sedikit).
> Prinsip nilai: cocok bot = (1) figur/template gampang dikenali 1 detik, (2) teks pendek bisa diganti-ganti tema (libur, kampus, mager), (3) bahan banyak & burik-friendly, (4) risiko rendah buat grup campuran.

## Tabel Ringkas

| # | Genre | Contoh perintah | Fungsi chat utama | Bahan sticker.ly* | Risiko | Vonis |
|---|---|---|---|---|---|---|
| 1 | Jomok (baseline) | `/jomok.libur` `/jomok.rusdi` | lore, bait, sarkas absurd | Banyak | Tinggi: porno-asal, ras, homoerotik | Sudah ada, kunci grup dewasa |
| 2 | Absurd/surreal (Ngawi non-jomok) | `/absurd.libur` | non-sequitur, shitpost | Banyak | Rendah-sedang | **Gel.1** |
| 3 | Brainrot Italian/anomali | `/brainrot.sahur` `/brainrot.tralalero` | chant nama, lore palsu | Banyak | Sedang: anak, copyright AI/IP | **Gel.1** |
| 4 | Brainrot Skibidi/sigma | `/skibidi.libur` | slang bocil ironis | Banyak | Sedang: anak, cringe | Gel.2 (ironis saja) |
| 5 | Shitpost WA Indonesia | `/shitpost.libur` | perang stiker, kata kasar plesetan | Sangat banyak | Sedang: kasar | **Gel.1** |
| 6 | Kucing/hewan bernama | `/kucing.mager` `/kucing.libur` | reaksi universal aman | Sangat banyak | Rendah | **Gel.1 #1 aman** |
| 7 | Moai/stone face 🗿 | `/moai.libur` | deadpan, bruh, sigma ironis | Sedang | Rendah | **Gel.1 (murah)** |
| 8 | Wojak/doomer/bloomer | `/wojak.libur` `/doomer.kampus` | tfw, curhat sarkas | Banyak | Sedang: depresi, politik varian | **Gel.1** |
| 9 | Chad/Gigachad/Yes Chad | `/chad.libur` | pede absurd, average enjoyer | Banyak | Sedang: maskulinitas/incel asal | **Gel.1** |
| 10 | Anime reaction | `/anime.libur` `/wibu.mager` | reaksi ekspresif | Sangat banyak | Sedang: copyright, ecchi | Gel.2 |
| 11 | Sepak bola/Timnas | `/bola.libur` `/timnas.menang` | nobar, banter rival | Sedang | Sedang: rivalitas, SARA klub | Gel.2 musiman |
| 12 | Gaming ML/FF/Roblox | `/ml.libur` `/ff.bocil` `/roblox.brainrot` | mabar, toxic ironis | Banyak | Sedang: anak, toxic, IP game | Gel.2 |
| 13 | Dark humor ringan | `/dark.libur` | sarkas nasib/saldo | Sedang | Tinggi kalau gelap beneran | Gel.2 terfilter ketat |
| 14 | Bapak-bapak/pantun | `/bapak.libur` `/pantun.libur` | jokes garing, grup keluarga | Sedang | Rendah | **Gel.1** |
| 15 | Kantor/kampus | `/kampus.libur` `/kampus.skripsi` | relatable mahasiswa | Sedang | Rendah | **Gel.1 (paling Kholik)** |
| 16 | Agama-aman (Ramadhan/sahur) | `/sahur.libur` `/ramadhan.mokel` | musiman, sahur/buka | Sedang | Tinggi SARA kalau meleset | Gel.2 musiman terfilter |
| 17 | Politik satire ringan | `/politik.libur` | kritik kebijakan | Sedang | **Tinggi: UU ITE** | Hindari auto-generate |
| 18 | Template klasik | `/drake.libur` `/template.pilih` | diagram pilihan/opini | Banyak (template) | Sedang: copyright foto | **Gel.1 (mesin teks)** |
| 19 | Teks-only/copypasta | `/copypasta.libur` | spam lucu, bait | N/A (teks) | Sedang: spam, kasar/seksual | Gel.2 |
| 20 | Bocil FF/ML (sub gaming) | `/bocil.libur` | ejek sok dewasa | Banyak | Tinggi: anak nyata | Hindari foto anak; gaya saja |
| 21 | Sound/musik meme | `/sound.boom` | punchline audio | N/A | Sedang: copyright lagu | Gel.2 (SFX saja) |
| 22 | Emak-emak | `/emak.libur` | grup keluarga, belanja | Sedang | Rendah-sedang: stereotip gender/umur | Gel.2 |
| 23 | Ojol | `/ojol.libur` `/ojol.fiktif` | order fiktif, gaspol | Sedikit-sedang | Rendah | Gel.2 lokal |
| 24 | Warteg/kuliner rakyat | `/warteg.libur` | lapar, tanggal tua | Sedikit | Rendah | Gel.2 (gabung kampus) |
| 25 | K-pop reaction | `/kpop.libur` | reaksi idol, perang stiker | Sangat banyak | Sedang: copyright, fandom war | Gel.2 |
| 26 | Drakor | `/drakor.libur` | nangis/romantis lebay | Sedang | Sedang: copyright | Gel.2/3 |
| 27 | Sinetron/FTV/azab | `/azab.libur` `/ftv.kaya` | judul azab absurd | Sedikit-sedang | Sedang: agama, jenazah | Gel.2 judul saja |
| 28 | Horor lokal | `/horor.libur` `/pocong.mager` | pocong/kuntilanak lucu | Sedang | Sedang: agama/kematian | Gel.2 |
| 29 | Jawa/daerah | `/jawa.libur` `/ngawi.libur` | bahasa daerah, Depok/Bekasi | Sedang | Sedang: SARA daerah | Gel.2 (Jawa dulu) |

\* Perkiraan kualitatif, bukan hitungan pack.

---

## Uraian Per Genre

### 1. Jomok — baseline, sudah ada
- **Figur:** Mas Amba (Dreamybull/Perrell Laquarius Brown), Mas Rusdi (Brandon Curington), Mas Fuad (Jason Luv), Si Imut, King Nasir, Suki, Ricardo Milos, Rehan Wangsaff. Wikipedia/Oppal menyebut Amba/Rusdi/Fuad sebagai figur identik jomok; lore Ngawi/Rongawi dari komunitas Facebook Sungut Lele. Sumber: https://id.wikipedia.org/wiki/Jomok_(meme_internet) · https://oppal.co.id/news/detail/ramai-istilah-jomok-apa-sebenarnya-dan-kenapa-meme-nya-bertebaran · https://mojok.co/liputan/urban/berkah-meme-jomok-perantau-ngawi-mas-amba-rusdi/
- **Visual+teks:** foto burik pria berotot, crop kasar, teks Impact/crop kata, judul bait polos ala bapak WA ("Puding Coklat…") lalu isi absurd. Medium mencatat bait-and-switch + lokalisasi "Ambatukam". Sumber: https://medium.com/@1qbal/komedi-gelap-netizen-indonesia-membedah-fenomena-meme-jomok-absurditas-dan-rasisme-kasual-9367a01cd3dd
- **Kenapa lucu:** pelanggaran norma yang terasa fiktif + lore yang makin serius (kerajaan, geopolitik Ngawi) padahal bahannya receh.
- **Fungsi:** identitas grup, `/jomok.libur` = Rusdi/Amba versi libur (tidur, mudik, warteg).
- **Risiko:** TINGGI. Asal konten dewasa, stereotip ras/gender/homoseksualitas — jurnal Warta ISKI 2025 meneliti representasi itu di Sungut Lele. Jangan kirim ke grup keluarga/kampus formal/anak. Sumber: https://id.scribd.com/document/1034172850/452-Warta-Iski-354-371
- **Sticker.ly:** Banyak (dataset 454 sudah membuktikan jalur panennya).
- **Vonis:** pertahankan, beri label 18+/grup tongkrongan, filter pose eksplisit.

### 2. Absurd / surreal (shitpost Ngawi non-jomok)
- **Figur/template:** meme Ngawi tanpa figur jomok, gambar random + caption tidak nyambung, "timpa" sejarah palsu, objek sehari-hari diberi lore. Ngawi dipakai di shitposting absurd, tidak selalu soal daerah aslinya. Sumber: https://id.wikipedia.org/wiki/Jomok_(meme_internet) · https://liputanpantura.com/2026/suka-rodok-jomok-ini-arti-kosakata-meme-ngawi-biar-nggak-ketinggalan/
- **Visual+teks:** burik, JPEG artifact, teks salah eja sengaja, punchline hilang.
- **Kenapa lucu:** otak nunggu logika, yang datang kekosongan. Cocok selera Kholik.
- **Fungsi:** penutup debat, reaksi "hah?", `/absurd.libur`.
- **Risiko:** rendah kalau lepas dari jomok/politik/agama. Jaga jangan nyeret orang nyata.
- **Sticker.ly:** Banyak (kategori shitpost/reaction viral).
- **Vonis:** **Gel.1.** Ini jembatan aman dari jomok ke publik lebih luas.

### 3. Brainrot — Italian brainrot / anomali AI
- **Figur:** Tralalero Tralala (hiu berkaki tiga bersepatu Nike), Bombardiro Crocodilo (buaya-bomber), Ballerina Cappuccina (balerina berkepala cangkir cappuccino), Cappuccino Assassino, Lirilì Larilà, Brr Brr Patapim, Chimpanzini Bananini, Boneca Ambalabu, Udin Din Din Dun, dan yang Indonesia: Tung Tung Tung Sahur. Daftar inti konsisten di banyak panduan. Sumber: https://originto.com/italian-brainrot-every-character-explained/ · https://www.telkomsel.com/jelajah/jelajah-lifestyle/20-nama-nama-anomali-brainrot-viral-berapa-yang-asli-indonesia
- **Tung Tung Tung Sahur:** karakter AI kentongan/bedug pembawa pemukul, dibuat kreator TikTok Indonesia Noxa (@noxaasht), pertama muncul 28 Feb 2025, lore: datang kalau panggilan sahur diabaikan tiga kali. Sumber: https://genzdecoded.com/blog/tung-tung-tung-sahur/ · https://morningeleven.com/tung-tung-tung-sahur/
- **Visual+teks:** render AI mulus tapi desain mustahil, nama pseudo-Italia di-chant TTS, lore perang/romansa palsu. Buat bot: nama besar + satu kalimat lore Indonesia.
- **Kenapa lucu:** nama enak diteriakkan, bentuk tidak masuk akal, semua orang pura-pura paham lore.
- **Fungsi:** `/brainrot.sahur`, `/brainrot.libur` (anomali libur: Tralalero mudik, Ballerina rebahan), perang nama di grup.
- **Risiko:** audiens anak besar; IP/copyright mulai diperebutkan (kasus lisensi Tung Tung disebut di sumber), merek sepatu di Tralalero, jangan komersialkan. Hindari versi gore/perang eksplisit.
- **Sticker.ly:** Banyak; Sticker.ly Indonesia sendiri promosi template Brainrot Apr 2025. Sumber: https://www.instagram.com/reel/DItCo3sSG8N/
- **Vonis:** **Gel.1.** Paling segar, ada jangkar Indonesia (Sahur/Udin/Boneca).

### 4. Brainrot — Skibidi / sigma / Ohio
- **Figur:** Skibidi Toilet (kepala di kloset) vs Cameraman/Speakerman/TV Man, kata skibidi/rizz/gyatt/sigma. Seri YouTube DaFuq!?Boom! (Alexey Gerasimov), video pertama 7 Feb 2023; "brain rot" jadi Oxford Word of the Year 2024. Sumber: https://rollingstoneindia.com/the-rise-and-flush-of-skibidi-toilet/ · https://memefile.com/memes/skibidi-toilet/
- **Visual+teks:** 3D Source Filmmaker burik, chant nonsense, teks slang bertumpuk.
- **Kenapa lucu (buat mahasiswa):** bukan lucu beneran, lucu karena cringe/bocil — dipakai ironis.
- **Fungsi:** ejek teman yang sok sigma, `/skibidi.libur` ironis.
- **Risiko:** anak, IP franchise besar, cepat basi di kalangan dewasa.
- **Sticker.ly:** Banyak.
- **Vonis:** Gel.2, mode ironis saja, jangan jadi wajah utama bot.

### 5. Shitpost WA Indonesia
- **Figur/template:** reaction viral TikTok ("NIPU KAH?", "WO YA BOLEH"), plesetan kata kasar jadi ikan/makanan ("ubur-ubur ikan…", "singkat, padat, …"), tob-tobi nonsense. Sticker.ly Indonesia mempromosikan pack reaction viral + kata kasar plesetan. Sumber: https://www.instagram.com/reel/DfofgdQBKfi/ · https://www.instagram.com/reel/DTuP6tpEin0/ · https://www.instagram.com/reel/DHaqMC4yDYT/
- **Visual+teks:** screenshot burik, teks putih besar, crop mepet, salah eja.
- **Kenapa lucu:** bahasa grup sendiri; satu stiker = satu kalimat kasar yang disamarkan.
- **Fungsi:** perang stiker, balas cepat, `/shitpost.libur`.
- **Risiko:** kata kasar/sexual slang; saring daftar kata, mode grup tongkrongan vs aman.
- **Sticker.ly:** Sangat banyak — ini habitat aslinya.
- **Vonis:** **Gel.1**, tapi wajib filter kata.

### 6. Kucing / hewan bernama
- **Figur:** Grumpy Cat, Smudge (woman yelling at cat), Polite Cat, kucing oren mager, kucing cemong makan ubi, kapibara "masbro". Kucing meme disebut salah satu stiker WA paling populer di Indonesia; pack kucing muncul terus di hasil sticker.ly. Sumber: https://ngakakboz.com/blog/foto-kucing-meme · https://ikatandinas.com/stiker-wa-lucu/ · https://sticker.ly/s/BHWVQP
- **Visual+teks:** foto kucing ekspresif + 1-3 kata Indonesia: MAGER, CAPEK BOS, LAH?, OTW, SABAR YA.
- **Kenapa lucu:** hewan serius membawakan perasaan manusia receh.
- **Fungsi:** reaksi universal paling aman: setuju, mager, minta maaf, libur. `/kucing.libur` wajib ada.
- **Risiko:** paling rendah. Perhatikan foto hewan tersiksa/bayi hewan buat lucu-lucuan — hindari.
- **Sticker.ly:** Sangat banyak.
- **Vonis:** **Gel.1 prioritas 1 buat mode aman.** Kalau bot masuk grup campuran, ini pintunya.

### 7. Moai / stone face 🗿
- **Figur:** emoji moyai/moai, wajah batu deadpan, pasangan 🗿🍷 sigma. Emojipedia/Know Your Meme mencatat pemakaian deadpan/sigma; naik daun Gen Z. Sumber: https://404meanings.com/moai-emoji-meaning/ · http://lowkeytranslator.com/slang/moai-emoji/
- **Visual+teks:** satu wajah batu, teks minim atau kosong. Burik zoom = makin lucu.
- **Kenapa lucu:** menolak bereaksi adalah reaksinya.
- **Fungsi:** bruh, jokes garing, sok stoik. `/moai.libur` = batu tetap batu walau libur.
- **Risiko:** rendah; bisa terasa cuek kalau lawan lagi curhat serius.
- **Sticker.ly:** Sedang (lebih hidup sebagai emoji/teks).
- **Vonis:** **Gel.1** karena murah dibuat prosedural, tidak butuh dataset besar.

### 8. Wojak / doomer / bloomer / soyjak
- **Figur:** Wojak/Feels Guy (imageboard Polandia ~2009-2010, populer Krautchan/4chan), Doomer (beanie hitam, nihilistik ~2018), Bloomer, Soyjak, NPC. Sumber: https://omniscient.computer/en/t/wojak/ · https://www.lexistry.com/phrase/wojak
- **Visual+teks:** garis MS Paint kasar, caption ">tfw libur tapi tugas numpuk", panel perbandingan.
- **Kenapa lucu:** curhat yang terlalu jujur digambar jelek.
- **Fungsi:** sarkas kampus, nasib mahasiswa, `/doomer.kampus`, `/wojak.libur`.
- **Risiko:** varian politik/ras (NPC, chud, soyjak buat ejek kelompok), tema depresi/bunuh diri di doomer — filter keras, jangan romantiskan self-harm.
- **Sticker.ly:** Banyak (global).
- **Vonis:** **Gel.1** dengan whitelist varian aman (wojak, doomer ringan, bloomer).

### 9. Chad / Gigachad / Yes Chad
- **Figur:** Gigachad/Ernest Khalimov dari proyek foto Sleek'N'Tears Krista Sudmalis, menyebar 2017, meledak lewat Average Fan vs Average Enjoyer 2021; Yes Chad versi kartun wojak. Sumber: https://knowyourmeme.com/memes/gigachad · https://trending.knowyourmeme.com/editorials/guides/what-is-the-gigachad-meme-and-is-he-a-real-person-the-mysterious-meme-man-explained
- **Visual+teks:** rahang kotak, tatapan tenang, teks "iya, libur. terus kenapa?" / average enjoyer.
- **Kenapa lucu:** pede berlebihan buat hal sepele.
- **Fungsi:** membalas overthinking, `/chad.libur`.
- **Risiko:** asal komunitas incel/maskulinitas toksik; pakai ironis, jangan ejek fisik orang nyata. Foto = hak fotografer/model.
- **Sticker.ly:** Banyak.
- **Vonis:** **Gel.1**, pasangan alami wojak (satu mesin, dua kutub).

### 10. Anime reaction
- **Figur:** Frieren, Spy x Family, One Piece, Jujutsu Kaisen, Konosuba, Nagatoro, JoJo, dll. Aplikasi stiker anime mengklaim koleksi sangat besar; pack wibu Indonesia teksnya lokal ("SIAP KETUA", "GAK DULU", "dih ngatur"). Sumber: https://play.google.com/store/apps/details?id=com.kawaii.anisticker&hl=id · https://www.facebook.com/groups/1537429453482439/permalink/2006381046587275/
- **Visual+teks:** wajah ekspresif crop + slang Indonesia.
- **Kenapa lucu:** ekspresi anime memang dibuat lebay; teks lokal bikin nyambung.
- **Fungsi:** reaksi wibu, `/anime.libur`, `/wibu.mager`.
- **Risiko:** copyright studio, ecchi/karakter terlihat muda — saring, jangan seksualisasi.
- **Sticker.ly:** Sangat banyak.
- **Vonis:** Gel.2. Kuat, tapi bukan identitas Kholik; jangan sampai bot jadi bot wibu generik.

### 11. Sepak bola / Timnas
- **Figur/template:** banter Timnas, "ADA INDONESIA COY", meme troll sepak bola, rival klub/liga. Sumber contoh: https://www.facebook.com/mtsb.id/posts/pfbid02ce96c1sY3WZ1gnaTaah1g2UTdrR2MfMaUSCjoP7DpzvAt2p31L68mL72Ey5aWqUGl
- **Visual+teks:** foto pemain/ekspresi + skor, teks banter pendek.
- **Kenapa lucu:** identitas + penderitaan bersama saat kalah.
- **Fungsi:** nobar, `/bola.menang`, `/bola.kalah`, libur kompetisi.
- **Risiko:** rivalitas bisa SARA/daerah, foto pemain copyright, hoaks skor.
- **Sticker.ly:** Sedang, naik saat Timnas main.
- **Vonis:** Gel.2 musiman/event.

### 12. Gaming — ML / FF / Roblox (+ bocil)
- **Figur:** hero ML, bocil FF, avatar Roblox/Steal a Brainrot, rivalitas ML vs FF ("FF di hati, ML di kaki" dsb). Rivalitas ML-FF terdokumentasi sebagai perang identitas di komentar Indonesia. Sumber: https://www.facebook.com/reel/1063757012935749/ · https://www.facebook.com/groups/1000342002435956/permalink/1134748618995293/
- **Visual+teks:** screenshot burik, logo game, teks toxic ironis, "woi cil / apa bang".
- **Kenapa lucu:** semua pernah ketemu bocil sok dewasa di lobby.
- **Fungsi:** ajak mabar, ejek feeder, `/ml.libur` (libur = push rank).
- **Risiko:** anak nyata (jangan pakai foto/identitas bocil), toxic beneran, IP Moonton/Garena/Roblox.
- **Sticker.ly:** Banyak.
- **Vonis:** Gel.2. Bocil sebagai *gaya bahasa* saja, bukan target anak.

### 13. Dark humor ringan
- **Figur/template:** saldo vs keinginan, gaji vs deadline, "crazy-nya udah, rich-nya belum". Telkomsel mengumpulkan dark jokes receh-gelap Indonesia. Sumber: https://www.telkomsel.com/jelajah/jelajah-lifestyle/30-dark-jokes-indonesia-dari-receh-sampai-gelap-banget
- **Visual+teks:** teks polos / wojak / kucing sedih + satu kalimat nasib.
- **Kenapa lucu:** pahit tapi diakui bareng-bareng.
- **Fungsi:** sarkas tanggal tua, `/dark.libur` (libur tapi saldo ikut libur).
- **Risiko:** gampang tergelincir ke kematian, agama, SARA, self-harm. Butuh whitelist tema: uang, deadline, mager, nasib umum.
- **Sticker.ly:** Sedang.
- **Vonis:** Gel.2 terfilter; versi ringannya sebenarnya sudah tercakup wojak/kampus.

### 14. Bapak-bapak / pantun
- **Figur:** bapak grup WA, jokes plesetan ("banting setir" sopir), pantun nyeleneh Facebook, akun bapak2ID. Sumber: https://www.brilio.net/amp/ragam/50-pantun-romantis-nyeleneh-ala-bapak-bapak-facebook-absurd-tapi-bikin-baper-260101o.html · https://www.instagram.com/p/DeS1oUnTl21/
- **Visual+teks:** foto bapak ketawa / kartu teks, pantun 2-4 baris, HA HA HA.
- **Kenapa lucu:** garingnya disengaja; yang ketawa bapaknya sendiri.
- **Fungsi:** grup keluarga aman, penutup chat, `/pantun.libur`, `/bapak.libur`.
- **Risiko:** rendah; jaga pantun jangan cabul/SARA.
- **Sticker.ly:** Sedang.
- **Vonis:** **Gel.1.** Mesin teks murah, beda rasa dari shitpost, aman buat semua grup.

### 15. Kantor / kampus
- **Figur/template:** mahasiswa deadline, skripsi besok mulai, tugas kelompok satu kerja empat nama, dosen ACC langka ("mimpi basah mahasiswa"), bimbingan tanpa progres. Sumber: https://berita.upi.edu/salikur-humor-kampus/ · https://www.instagram.com/reel/DbROi_oDrXR/ · https://www.instagram.com/reel/DgYjaOpCvNX/
- **Visual+teks:** wojak/kucing/anime + teks kampus; screenshot chat dosen (fiktif).
- **Kenapa lucu:** penderitaan spesifik mahasiswa Indonesia.
- **Fungsi:** ini rumah Kholik: `/kampus.libur`, `/kampus.skripsi`, `/kampus.deadline`, `/kampus.dosen`.
- **Risiko:** rendah; jangan pakai nama/foto dosen nyata, jangan bikin chat palsu yang bisa dikira asli.
- **Sticker.ly:** Sedang (bahan reaction-nya banyak, teksnya kita yang bikin).
- **Vonis:** **Gel.1, prioritas identitas.** Genre ini yang bikin bot terasa punya Kholik, bukan bot meme umum.

### 16. Agama-aman (Ramadhan/sahur/mokel)
- **Figur/template:** sahur, mokel, ikut sahur/buka tapi tidak puasa, Tung Tung Sahur sebagai jembatan. Humor puasa yang aman berkisar lapar/haus/sahur/buka. Sumber: https://www.kapanlagi.com/feeds/kata-kata-lucu-tentang-puasa-kumpulan-humor-menghibur-di-bulan-ramadhan-09526a155b.html · https://www.instagram.com/p/DVZebKnE2Sg/
- **Visual+teks:** kucing ngantuk sahur, bedug/kentongan, teks "mokel" ironis.
- **Kenapa lucu:** pengalaman kolektif Ramadhan.
- **Risiko:** TINGGI kalau menyentuh hukum/akidah/agama lain; contoh meme sahur setelah subuh memicu koreksi agama. Sumber: https://www.instagram.com/p/DVVnu4bibD_/
- **Sticker.ly:** Sedang, musiman.
- **Vonis:** Gel.2 musiman, whitelist: sahur ngantuk, lapar, buka, tarawih ngantuk. Hindari fatwa palsu.

### 17. Politik satire ringan
- **Figur/template:** pejabat, kebijakan, "timpa" sejarah palsu.
- **Kenapa lucu:** kritik dibungkus absurd.
- **Risiko:** **paling tinggi.** Kasus meme Prabowo-Jokowi mahasiswa ITB 2025: ditangkap, dijerat pasal kesusilaan/manipulasi UU ITE, SAFEnet mengecam kriminalisasi. Sumber: https://safenet.or.id/en/the-creator-of-the-jokowi-prabowo-meme-must-not-be-criminalized/ · https://ejournal.aripi.or.id/index.php/jupenkei/article/download/476/416/2449
- **Sticker.ly:** Sedang, tapi tidak relevan — risikonya bukan bahan.
- **Vonis:** **Hindari auto-generate.** Kalau mau, manual kurasi, tanpa wajah pejabat, tanpa AI deepfake, kritik kebijakan umum saja. Bot yang bisa dipicu siapa saja = Kholik yang tanggung jawab.

### 18. Template klasik (mesin diagram)
- **Figur:** Drake Hotline Bling (tolak/pilih, dari video 2015), Distracted Boyfriend (foto stok Antonio Guillem 2015, meme 2017), Two Buttons/Daily Struggle (komik Jake Clark 2014), Change My Mind, Bernie, Gru's Plan, Expanding Brain. Sumber: https://memefile.com/memes/distracted-boyfriend/ · https://www.memish.app/dictionary/drake · https://looimg.com/en/meme-gallery?view=templates
- **Visual+teks:** template kosong + label 2-3 kotak. Ini genre paling "bot": input tema → label otomatis.
- **Kenapa lucu:** struktur pilihan langsung kebaca.
- **Fungsi:** `/drake.libur` (kuliah ❌ rebahan ✅), `/template.pilih`, debat receh.
- **Risiko:** copyright foto stok/video; Change My Mind membawa beban politik AS. Pakai untuk tongkrongan, bukan komersial.
- **Sticker.ly:** Banyak sebagai gambar jadi; nilai bot ada di generator label.
- **Vonis:** **Gel.1 sebagai mesin**, bukan dataset.

### 19. Teks-only / copypasta
- **Figur:** copypasta gula-kopi yang sintaksnya rusak, rant palsu ujungnya nyamuk, pujian lebay berantai. Sumber contoh: https://www.threads.com/@mc.rajeee/post/DZR97JwE3Bv · https://www.facebook.com/permalink.php?story_fbid=pfbid03LKN7ifoxMweShVeK4vJtqyDdYZhcHZYd6hqUFg2UoXtzwZSVEExXtD1DuYmDriul&id=61565571290516
- **Visual+teks:** dinding teks, emoji berlebihan, ALTERNATING case.
- **Kenapa lucu:** bait serius, payoff nonsense/spam.
- **Fungsi:** `/copypasta.libur`, troll grup.
- **Risiko:** spam mengganggu, sebagian copypasta seksual/kasar; batasi panjang + frekuensi.
- **Sticker.ly:** N/A.
- **Vonis:** Gel.2, fitur teks pendamping.

### 20. Sound / musik meme
- **Figur:** vine boom (dentuman dramatis, dari budaya Vine/TikTok), bruh, record scratch, chant brainrot, lagu viral musiman. Sumber: https://soundinstants.com/id/sound/vine-boom-sound
- **Visual+teks:** bukan stiker; pasangan audio buat gambar/video pendek.
- **Kenapa lucu:** timing; satu boom mengubah kalimat biasa jadi reveal.
- **Fungsi:** `/sound.boom`, stiker bersuara/video 2 detik.
- **Risiko:** copyright lagu (backsound TikTok rawan mute), volume kaget.
- **Sticker.ly:** N/A (stiker video ada, tapi hak audio abu-abu).
- **Vonis:** Gel.2, SFX pendek saja, hindari lagu utuh.

### 21. Emak-emak
- **Figur:** emak belanja, emak grup WA/Facebook, emak ikut tren joget. Trope emak antusias belanja/grup terdokumentasi di meme Indonesia. Sumber: https://www.instagram.com/reel/Dg9xA0kRWQo/ · https://www.facebook.com/permalink.php?story_fbid=pfbid02j5Cka2xxsgTGaLHAdsynB4iG6v6b5QSH6Frd8yFmpbXJYiJfYzSiBqKF2AzUJoDGl&id=61554646841353
- **Visual+teks:** foto/reaction emak + teks "gas habis, lauk warteg".
- **Kenapa lucu:** energi emak tidak bisa dilawan logika.
- **Fungsi:** grup keluarga, `/emak.libur` (libur = tetap masak).
- **Risiko:** stereotip gender/umur; jangan foto orang nyata tanpa konteks.
- **Sticker.ly:** Sedang.
- **Vonis:** Gel.2.

### 22. Ojol
- **Figur:** driver jaket hijau/kuning, order fiktif, titik antar di hutan/kuburan, "gaspool". Order fiktif adalah frustrasi nyata driver yang dijadikan komedi. Sumber: https://www.facebook.com/groups/268895321009496/permalink/1823011488931197/ · https://www.facebook.com/reel/1729199515493752/
- **Visual+teks:** komik panel / foto driver + notifikasi order.
- **Kenapa lucu:** harapan rezeki vs titik lokasi mustahil.
- **Fungsi:** `/ojol.fiktif`, `/ojol.libur` (libur tapi aplikasi bunyi).
- **Risiko:** rendah; logo perusahaan, jangan ejek kemiskinan driver.
- **Sticker.ly:** Sedikit-sedang.
- **Vonis:** Gel.2 lokal, kuat buat variasi Indonesia.

### 23. Warteg / kuliner rakyat
- **Figur:** warteg, nasi kucing, gorengan, mie instan akhir bulan, "4 sehat 5 milyar" (dark joke saldo). Sumber: https://www.telkomsel.com/jelajah/jelajah-lifestyle/30-dark-jokes-indonesia-dari-receh-sampai-gelap-banget
- **Visual+teks:** foto makanan burik + teks tanggal tua.
- **Kenapa lucu:** lapar mahasiswa itu universal lokal.
- **Fungsi:** `/warteg.libur`, gabung `/kampus.tanggal_tua`.
- **Risiko:** rendah.
- **Sticker.ly:** Sedikit sebagai genre sendiri.
- **Vonis:** Gel.2, jadikan sub-tema kampus, bukan genre mandiri dulu.

### 24. K-pop reaction
- **Figur:** idol NCT/SEVENTEEN/SHINee/ILLIT/H2H dll, ekspresi dipasangkan stiker WA lokal ("MEMANG", Irul Terkesima versi idol). Sumber: https://www.instagram.com/p/DbJGQMAjMMl/ · https://www.facebook.com/reel/1800000934429359/
- **Visual+teks:** crop wajah idol + slang Indonesia besar.
- **Kenapa lucu:** idol glamor membawakan reaksi receh grup.
- **Fungsi:** perang stiker, `/kpop.libur`.
- **Risiko:** copyright foto, fandom war, idol di bawah umur di grup baru — saring umur/pose.
- **Sticker.ly:** Sangat banyak.
- **Vonis:** Gel.2. Pasar besar, tapi bukan selera inti Kholik; masuk kalau bot dibuka ke teman cewek/fandom.

### 25. Drakor
- **Figur/template:** adegan nangis, tatapan romantis, second lead, "when yh" versi drama.
- **Visual+teks:** still drama + teks Indonesia lebay.
- **Kenapa lucu:** emosi sinetron Korea dipakai buat masalah receh.
- **Fungsi:** `/drakor.libur`, bucin ironis.
- **Risiko:** copyright still, mirip K-pop tapi bahan stiker lebih sedikit.
- **Sticker.ly:** Sedang.
- **Vonis:** Gel.2/3, gabung payung `/korea.*` bareng K-pop kalau perlu.

### 26. Sinetron / FTV / azab
- **Figur/template:** judul azab panjang ("Juragan Tahu Bulat, Mati Tergoreng Dadakan, Dikubur Anget-Anget"), hidup Indosiar: dihina → kaya → yang menghina kena azab. Judul azab viral dan jadi bahan meme; KPI pernah menegur tayangan azab. Sumber: https://bobobox.com/blog/id/10-judul-sinetron-azab-ngakak/ · https://www.hipwee.com/feature/fakta-di-balik-sinetron-azab-yang-gerogoti-indonesia-penulis-skenarionya-kini-ikut-buka-suara/?ref=artikel_menarik
- **Visual+teks:** poster judul saja, tanpa jenazah. Generator judul = mesin teks lucu.
- **Kenapa lucu:** moral cerita dibesar-besarkan sampai absurd.
- **Fungsi:** `/azab.libur` ("Suka Bolos Kuliah, Jenazahnya…"), `/ftv.kaya`.
- **Risiko:** agama/kematian; judul saja aman, visual jenazah jangan.
- **Sticker.ly:** Sedikit-sedang.
- **Vonis:** Gel.2 sebagai generator judul, bukan dataset gambar.

### 27. Horor lokal
- **Figur:** pocong, kuntilanak, kuyang, genderuwo; pocong nangis digebuk kuntilanak soal skincare, kuyang patah hati. Sumber: https://www.facebook.com/reel/2188258938755642/ · https://www.instagram.com/reel/DTH1R64EZht/
- **Visual+teks:** hantu folklore dalam masalah domestik modern.
- **Kenapa lucu:** yang seram jadi tetangga kos.
- **Fungsi:** `/pocong.libur`, malam Jumat, `/horor.kampus` (gedung kosong).
- **Risiko:** agama/kematian, gore, prank hantu ke orang nyata jangan ditiru.
- **Sticker.ly:** Sedang.
- **Vonis:** Gel.2, versi imut/domestik saja.

### 28. Jawa / daerah
- **Figur/template:** stiker Jawa ("wagu tenan cah", "tas tangi turu"), Sunda, Betawi, Minang, ejekan Depok/Bekasi, Ngawi. Pack daerah memang kategori stiker WA Indonesia. Sumber: https://techbanget.com/1799/cara-download-stiker-whatsapp/ · https://www.instagram.com/p/DTmbDSWESvX/ · https://apkcube.com/kumpulan-stiker-wa-lucu/com.kumpulanstikerwalucu.WAStickerApps
- **Visual+teks:** reaction + bahasa daerah pendek.
- **Kenapa lucu:** logat sendiri terasa lebih kena.
- **Fungsi:** `/jawa.libur`, `/ngawi.libur` (jembatan jomok-aman).
- **Risiko:** SARA daerah kalau ejekan kota/suku; pakai self-deprecating Jawa dulu (Kholik di Pekalongan/Ngawi lore).
- **Sticker.ly:** Sedang-banyak untuk Jawa/Sunda.
- **Vonis:** Gel.2, mulai Jawa saja.

### 29. Bonus yang ketemu di jalan
- **Kapibara/hewan chill, SpongeBob/Patrick, Barbie, kartun masa kecil:** bahan stiker WA populer, fungsi reaksi aman. Sumber: https://ikatandinas.com/stiker-wa-lucu/ · https://www.instagram.com/p/DTmbDSWESvX/ — Vonis: selipkan ke `/hewan.*` dan `/kartun.*` Gel.2, copyright kartun diperhatikan.
- **"Perang gambar" / stiker penutup percakapan** ("izin off mau tawuran", "bye teman-teman miskinku"): fungsi chat spesifik Indonesia. Sumber: https://www.instagram.com/p/Db4XvhCHY9w/ — Vonis: jadikan sub-perintah `/shitpost.off`, bukan genre.
- **Sigma/phonk edit, absolute cinema, side-eye:** bahasa reaction TikTok global; gabung ke moai/chad/shitpost, tidak perlu genre sendiri.

---

## REKOMENDASI BERPERINGKAT

### Gelombang pertama — wajib masuk (7 genre + 1 mesin)
Urutan bangun, dari paling aman/identitas ke paling liar:

1. **Kucing/hewan** `/kucing.*` — mode aman, bahan paling banyak, semua grup bisa terima. Pintu masuk bot.
2. **Kampus** `/kampus.*` — identitas Kholik mahasiswa; teksnya kita yang kuasai, tidak tergantung dataset.
3. **Brainrot anomali** `/brainrot.*` — paling segar 2025-2026, ada figur Indonesia (Tung Tung Sahur), chant-able.
4. **Absurd/shitpost WA** `/absurd.*` `/shitpost.*` — habitat asli stiker burik; filter kata kasar dua mode (aman/tongkrongan).
5. **Wojak + Chad** `/wojak.*` `/chad.*` `/doomer.*` — pasangan sarkas; gambar garis murah digenerate, teks kampus/libur nempel.
6. **Bapak/pantun** `/bapak.*` `/pantun.*` — mesin teks aman grup keluarga, kontras rasa.
7. **Moai** `/moai.*` — termurah, deadpan universal.
8. **Mesin template klasik** `/drake.*` `/template.*` — bukan dataset, generator label; satu mesin melayani semua tema (libur, kampus, warteg).

Jomok tetap jalan sebagai genre tongkrongan terpisah dengan gerbang mode, bukan dicampur ke mode aman.

Contoh peta tema pertama (satu tema, banyak genre — ini kekuatan perintah):
`/kucing.libur` · `/kampus.libur` · `/brainrot.libur` · `/absurd.libur` · `/wojak.libur` · `/chad.libur` · `/bapak.libur` · `/moai.libur` · `/drake.libur` · `/jomok.libur` (mode tongkrongan)

### Gelombang kedua — masuk setelah Gel.1 stabil
- **Anime reaction** `/anime.*` dan **K-pop/drakor** `/kpop.*` — bahan melimpah, tapi copyright + bukan identitas inti.
- **Gaming ML/FF/Roblox** `/ml.*` `/ff.*` — kuat di tongkrongan mabar; bocil hanya gaya bahasa.
- **Sepak bola/Timnas** `/bola.*` — event-driven.
- **Emak, ojol, warteg, Jawa** `/emak.*` `/ojol.*` `/warteg.*` `/jawa.*` — warna lokal; warteg/jawa bisa mulai sebagai sub-tema kampus/absurd.
- **Horor lokal + azab-judul** `/pocong.*` `/azab.*` — generator judul azab murah dan lucu; visual jaga sopan.
- **Agama-aman musiman** `/sahur.*` — hanya Ramadhan, whitelist ketat.
- **Dark humor ringan, copypasta, sound SFX, skibidi ironis** — fitur pendamping terfilter, bukan genre utama.

### Sebaiknya dihindari (atau gerbang keras)
- **Politik satire auto-generate** — risiko UU ITE nyata, kasus mahasiswa ITB 2025. Jangan beri perintah publik yang bisa menghasilkan wajah/nama pejabat.
- **Jomok eksplisit di mode umum** — asal konten dewasa + stereotip ras; kunci di mode tongkrongan dewasa, filter pose.
- **Foto anak/bocil nyata, idol/karakter terlihat di bawah umur yang diseksualisasi, ecchi** — risiko anak, tidak ada lucunya yang sepadan.
- **Dark humor gelap beneran** (kematian, self-harm, bencana, agama lain) — satu stiker salah grup bisa merusak nama bot/Kholik.
- **Agama di luar whitelist Ramadhan ringan** — fatwa palsu, ejekan akidah, SARA.
- **SARA daerah/suku/klub** — ejekan Depok/Bekasi/rival bola hanya self-deprecating atau antar teman yang sudah sepakat.
- **Komersialisasi bahan copyright** (anime, K-pop, game, foto stok Drake/Distracted, lagu TikTok) — tongkrongan oke, jualan jangan.

### Catatan arsitektur perintah (singkat)
- Pola: `/<genre>.<tema>` + alias tema lintas genre (`libur`, `mager`, `deadline`, `tanggal_tua`, `mabar`, `sahur`).
- Dua mode global: `aman` (kucing, kampus, bapak, moai, brainrot bersih) vs `tongkrongan` (+ jomok, shitpost kasar, doomer, dark ringan).
- Genre teks/mesin (pantun, azab, template, copypasta) tidak butuh panen gambar — bangun duluan sambil dataset gambar Gel.1 dikumpulkan agen lain.

## Sumber utama
- Jomok/Ngawi: https://id.wikipedia.org/wiki/Jomok_(meme_internet) · https://oppal.co.id/news/detail/ramai-istilah-jomok-apa-sebenarnya-dan-kenapa-meme-nya-bertebaran · https://mojok.co/liputan/urban/berkah-meme-jomok-perantau-ngawi-mas-amba-rusdi/
- Brainrot: https://originto.com/italian-brainrot-every-character-explained/ · https://genzdecoded.com/blog/tung-tung-tung-sahur/ · https://www.telkomsel.com/jelajah/jelajah-lifestyle/20-nama-nama-anomali-brainrot-viral-berapa-yang-asli-indonesia · https://rollingstoneindia.com/the-rise-and-flush-of-skibidi-toilet/
- Wojak/Chad/Moai: https://omniscient.computer/en/t/wojak/ · https://knowyourmeme.com/memes/gigachad · https://404meanings.com/moai-emoji-meaning/
- Template: https://memefile.com/memes/distracted-boyfriend/ · https://www.memish.app/dictionary/drake
- Indonesia lokal: https://berita.upi.edu/salikur-humor-kampus/ · https://www.brilio.net/amp/ragam/50-pantun-romantis-nyeleneh-ala-bapak-bapak-facebook-absurd-tapi-bikin-baper-260101o.html · https://bobobox.com/blog/id/10-judul-sinetron-azab-ngakak/ · https://ngakakboz.com/blog/foto-kucing-meme
- Risiko politik: https://safenet.or.id/en/the-creator-of-the-jokowi-prabowo-meme-must-not-be-criminalized/
