# Rancangan Perintah Meme Bot (v3, draft untuk persetujuan Kholik)

Sistem generate meme pakai perintah ala bot. Skill `jomok_sticker_maker`
diperluas jadi mesin multi-genre: tiap perintah memilih genre → figur/base
dari database → teknik teks default genre itu → punchline dari tema →
render script → cek visual wajib → kirim stiker satuan (pack bila diminta).

Database: jomok 454 (`~/workspace/projects/meme_jomok_dataset/final/`) +
genre baru v3 (`~/workspace/projects/meme_bot_dataset/`, 248 gambar baru terlabel,
metadata gabungan `metadata.csv`, kolom `genre` membedakan).

## 1. Format perintah

```
/<genre>[.<tema>][.<subtema>] ["teks argumen" ...] [opsi]
```

Contoh:
- `/jomok.libur` — stiker jomok tema libur
- `/jomok.kampus.wifi` — jomok sarkas fasilitas kampus, fokus wifi
- `/absurd.random` — absurd acak dari database
- `/brainrot.tungtung` — figur Tung Tung Sahur, punchline bebas
- `/hewan.kucing.sarkas` — kucing bernama, nada sarkas
- `/template.drake "kuliah pagi" "kuliah siang"` — template dua panel,
  teks dari argumen kutip
- `/jomok` — tanpa tema: random relate konteks (lihat aturan parsing)

### Aturan parsing
1. **Genre** = segmen pertama setelah `/`, huruf kecil, dari daftar genre
   terdaftar (§2). Alias diterima: `/jmk`→jomok, `/abs`→absurd,
   `/br`→brainrot, `/tpl`→template, `/hw`→hewan.
2. **Tema bebas** = segmen setelah titik berikutnya; boleh kata apa pun
   (libur, kampus, wifi, dompet, hujan, tahun-baru, tugas, mantan...).
   Tema bukan daftar tertutup — agen mengarang punchline dari tema +
   genre + fungsi chat. Subtema (segmen ketiga) mempersempit fokus.
3. **Argumen teks dalam kutip** = teks persis yang harus muncul
   (template dua panel butuh 2 argumen; satu argumen = punchline persis).
   Tanpa argumen, agen mengarang punchline 1–5 kata (genre paragraf/
   copypasta boleh panjang, itu genrenya).
4. **Tanpa tema** (`/jomok`, `/absurd`) = random relate konteks: pilih
   tema dari waktu/musim/situasi yang sedang dibahas (malam+libur →
   jam tidur berantakan; Desember → dompet/hujan/tahun baru). Bila tidak
   ada konteks, ambil fungsi reaksi paling umum genre itu.
5. **Opsi ekor** (opsional, bebas urutan): `pack` = buat 4–6 stiker
   sekaligus; `burik2` = burik maksimal; `polos` = tanpa emoji tempel;
   nama figur (`rusdi`, `amba`, `fuad`, `king`, `erwin`, `ricardo`)
   memaksa figur di genre jomok.
6. **Fallback genre belum ada data**: jangan mengarang figur lore yang
   belum terverifikasi (Ragnamok, Rehan Wangsaff, Kevin masih 0 contoh).
   Pilihan: (a) pakai genre terdekat yang datanya ada dan bilang terus
   terang, (b) tawarkan panen data genre itu dulu. Genre terdaftar tapi
   datanya tipis (<10) ditandai `tipis` di §2.
7. **Keamanan**: absurditas diarahkan ke figur lore/situasi, bukan orang
   atau kelompok nyata; tanpa SARA/porno/foto anak; politik hanya satire
   ringan soal fasilitas/kebijakan umum, bukan menyerang tokoh/partai
   tertentu kecuali Kholik eksplisit minta dan tetap ringan.

## 2. Genre terdaftar (gelombang pertama)

| Genre | Isi | Data | Teknik teks default |
|---|---|---|---|
| `jomok` | Rusdi/Amba/Fuad/Suki/King Nasir/Ricardo/Erwin, lore Ngawi | 454 | crop_kalimat, crop_kata, tempelan_bar, bebas |
| `absurd` | surreal/shitpost acak, edit tidak nyambung | 33 | bebas, crop_kata, emoji tempel |
| `brainrot` | tung tung sahur, tralalero, ballerina cappuccina, skibidi | 34 | impact, label nama, bebas |
| `hewan` | kucing/hewan bernama + caption manusia | 34 | bebas kecil, dialog_caption |
| `moai` | stone face, deadpan, anti-joke | 27 | teks_bebas_kecil, tanpa_teks |
| `wojak` | wojak/doomer + chad/gigachad kontras | 30 | impact_atas_bawah, dialog |
| `anime` | anime reaction berteks Indonesia | 30 | teks_bebas_kecil, crop_kalimat |
| `template` | drake, two buttons, distracted bf, change my mind | 30 | teks argumen per panel |
| `pantun` | pantun bapak-bapak, plesetan receh | 30 | crop_kalimat, tempelan_bar |

Catatan riset (RISET_GENRE.md, 29 genre dinilai): urutan bangun yang
disarankan riset = kucing/hewan → kampus → brainrot → absurd/shitpost →
wojak+chad → bapak/pantun → moai → mesin template klasik. `kampus`
disarankan naik jadi genre sendiri (identitas Kholik mahasiswa), bukan
cuma tema; alias `/kucing` untuk `/hewan.kucing`. Jomok dikunci mode
tongkrongan dewasa (asal kontennya dewasa + stereotip ras) — jangan
dipakai di konteks umum/keluarga.
Gelombang kedua: `anime` (data v3 sudah ada, tinggal aktifkan), `bola`/
Timnas (event), `gaming` (ML/FF/Roblox), `emak`/`ojol`/`warteg`/Jawa,
`horor` lokal + judul azab, agama-aman musiman Ramadhan (whitelist),
K-pop/drakor, dark humor ringan/copypasta/SFX terfilter.
Dihindari/gerbang keras: politik satire auto-generate (risiko UU ITE
nyata), jomok eksplisit di mode umum, foto anak/bocil nyata, dark humor
gelap, agama di luar whitelist, SARA daerah/klub, komersialisasi bahan
berhak cipta.

## 3. Daftar perintah gelombang pertama (32)

Format: perintah — arti | base | teknik | contoh punchline → hasil diharapkan.

### jomok
1. `/jomok.libur` — tema libur | Amba teler/Rusdi | crop_kalimat | "LIBUR JANGAN DIGANGGU" → reaksi santai libur.
2. `/jomok.kampus` — sarkas fasilitas kampus | King/Rusdi/Amba | crop_kata (`--big-word` kata sarkas) | "WIFI KAMPUS LEMOT BANGET WAK".
3. `/jomok.kampus.<fasilitas>` — wifi/ac/parkiran/proyektor/toilet/lab | bebas | "proyektornya nyala gak sih".
4. `/jomok.aku.<identitas>` — seri AKU identitas-flexing | Rusdi seri AKU | tempelan_bar | "AKU INFORMATIKA".
5. `/jomok.admin` — meta-admin grup WA | King | crop_kalimat | "INI PERINTAH ADMIN BENERIN WIFI".
6. `/jomok.info` — gaya King "ada info ... tak pakcik" | King flexing | crop_kata | "ADA INFO TAHUN BARU TAK PAKCIK".
7. `/jomok.curhat` — curhat sepele figur kekar | Fuad/Amba | bebas kecil | "capek bal gua".
8. `/jomok.gombal` — gombal jomok | Amba senyum | bebas | "my istri mana yh".
9. `/jomok.sarkas` — sarkas umum tema bebas dari konteks | Rusdi datar | bebas + emoji | "desember dompet ikut libur 😭".
10. `/jomok.erwin` — Erwin Coek pake nanya | Erwin kostum | impact | "PAKE NANYA".
11. `/jomok.forensik` — label panah bukti forensik | figur closeup | label_panah | panah ke senyum "PURA PURA FOKUS".

### absurd
12. `/absurd.random` — ambil pola absurd acak database, punchline baru | edit_absurd | bebas | teks tidak nyambung gambar.
13. `/absurd.<tema>` — tema dibuat surreal | figur_lain absurd | crop_kata paragraf | denial panjang beda font.
14. `/absurd.nama` — figur anonim dikasih nama lore tempelan | figur anonim | tempelan_bar | "Ryan BATAGOR" gaya baru.

### brainrot
15. `/brainrot.tungtung` — Tung Tung Sahur | figur brainrot | impact/label | nama + ancaman lucu sahur.
16. `/brainrot.tralalero` — Tralalero Tralala | hiu berkaki | bebas | caption Indonesia absurd.
17. `/brainrot.random` — figur brainrot acak | campuran | label nama | punchline 1–3 kata.
18. `/brainrot.<tema>` — brainrot tema bebas | figur acak | crop_kalimat | mis. tema kampus versi brainrot.

### hewan
19. `/hewan.kucing` — kucing bernama caption manusia | kucing meme | bebas kecil | "tugas? lu siapa sih" versi kucing.
20. `/hewan.kucing.sarkas` — kucing sarkas | kucing judes | dialog_caption | sarkas fasilitas/teman.
21. `/hewan.random` — hewan bernama acak (lalat amelia gaya) | hewan | label nama | nama acak + situasi sepele.

### moai
22. `/moai` — deadpan anti-joke | moai | teks_bebas_kecil/tanpa teks | "🗿" + kalimat datar.
23. `/moai.<tema>` — tema dijawab datar | moai | bebas | mis. /moai.tugas → "kerjain besok 🗿".

### wojak / chad
24. `/wojak.doomer` — doomer curhat malam | doomer | dialog_caption | curhat relate jam 2 pagi.
25. `/wojak.chad` — gigachad flexing/yes | gigachad | impact | "YES." + klaim lebay.
26. `/wojak.vs` — kontras wojak vs chad dua panel | kolase | teks argumen 2 | "/wojak.vs "aku" "dia"".

### anime
27. `/anime.reaksi` — anime reaction teks Indonesia | anime reaction | bebas kecil | reaksi chat (kaget/malu/ngakak).
28. `/anime.<emosi>` — malu/kaget/nangis/sombong | per emosi | crop_kalimat | punchline chat Indonesia.

### template
29. `/template.drake "A" "B"` — tolak A pilih B | drake | teks per panel | argumen wajib 2.
30. `/template.dua-tombol "A" "B"` — dilema dua tombol | two buttons | teks tombol | argumen wajib 2.
31. `/template.random` — template klasik acak, teks dikarang dari konteks | template_klasik | per template | relate situasi chat.

### pantun
32. `/pantun` — pantun bapak-bapak receh | bapak/figur pantun | crop_kalimat | "ikan sepat ikan gabus..." varian baru.
33. `/pantun.<tema>` — pantun tema bebas | idem | tempelan_bar | pantun 2 baris tema itu.

(Bonus lintas genre: `/<genre>.pack` atau opsi `pack` di ekor perintah
mana pun = 4–6 stiker satu tema, contact sheet + zip satuan.)

## 4. Alur eksekusi agen (untuk skill v3)

1. Parse perintah (§1). Genre tidak dikenal → tawarkan genre terdekat +
   daftar genre, jangan diam-diam mengganti.
2. Pilih base dari database genre itu: utamakan file yang
   `fungsi_humor`/figur-nya cocok tema; hindari base yang teks lamanya
   tidak bisa ditutup teknik terpilih.
3. Karang punchline: pola bahasa dari `teks_terbaca` genre itu
   (kapital/ejaan/chat slang khas genre), 1–5 kata kecuali genre paragraf.
4. Render `scripts/make_sticker.py` (teknik default genre; `--big-word`
   untuk crop_kata sarkas). Template klasik dua panel: render per panel
   teks argumen.
5. Cek visual wajib: teks masuk frame, tidak menimpa wajah, sisa teks lama
   yang mengintip boleh (autentik) asal tidak membingungkan.
6. Kirim stiker satuan nama versi baru; pack = contact sheet + zip.
7. Catat perintah+tema yang sering dipakai ke memory agar `/<genre>` tanpa
   tema makin relate.

## 5. Yang menunggu keputusan Kholik

- Genre gelombang pertama di §2 (tambah/kurang: bola? gaming? emak?)
- Nama perintah: `/jomok.libur` titik, atau spasi `/jomok libur` juga diterima?
- Pack default berapa stiker (4 atau 6)?
- Brainrot: seberapa jauh (skibidi toilet ikut, atau italian brainrot saja)?
