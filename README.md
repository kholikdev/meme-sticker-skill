<div align="center">

# Meme Sticker Bot
**Skill AI Agent Pembuat Stiker Meme Indonesia — Perintah `/[jenis].[deskripsi]`**

![Python](https://img.shields.io/badge/Python-3.x-2D2D2D?style=flat-square&logo=python&logoColor=white)
![Pillow](https://img.shields.io/badge/Render-Pillow-2D2D2D?style=flat-square)
![Database](https://img.shields.io/badge/Database-2.832%20Gambar%20Terlabel-E06D32?style=flat-square)
![Status](https://img.shields.io/badge/Status-Ready%20to%20Use-2D2D2D?style=flat-square)
![Version](https://img.shields.io/badge/Version-2.2.2b-E06D32?style=flat-square)

---

<img width="100%" alt="Preview Meme Sticker Bot - Contoh Stiker Hasil Generate" src="Docs/screenshots/preview_stiker.jpg" />

</div>

> **Premis Skill:**  
> Panggil skill ini dengan nama **`/meme`**, lalu generate stiker meme Indonesia satu-satu pakai perintah `/[jenis].[deskripsi]` — contoh `/jomok.libur`, `/kampus.wifi`, `/pilihan "nasgor" "mie ayam"`. Bagian deskripsi di belakang titik bebas dan leluasa — boleh situasi, ekspresi, atau kalimat pendek, bukan cuma satu kata, contoh `/jomok.dompet kosong tapi tetap senyum`. Databasenya **2.832 gambar terlabel** terbundel di dalam skill, base dipilih sistem **gacha anti-monoton** (acak per kategori, anti-ulang 10 terakhir), teks dirender gaya crop-cropan stiker WA yang burik autentik — bukan rapi ala AI.

---

## Cara Memanggil

| Perintah | Aksi |
| :--- | :--- |
| <kbd>/meme</kbd> | Tampilkan menu bot & panduan |
| <kbd>/jomok.libur</kbd> | Stiker jomok deskripsi libur |
| <kbd>/kampus.wifi</kbd> | Sarkas fasilitas kampus |
| <kbd>/pilihan "nasgor" "mie ayam"</kbd> | Perbandingan dua pilihan, gak mau vs mana tahan |
| <kbd>/panel.dompet</kbd> | Meme 2–4 panel ada jalan ceritanya |
| <kbd>/absurd</kbd> | Random, relate momen sekarang |
| <kbd>/jomok.(udah malam saatnya pesta muwani)</kbd> | Teks sendiri di dalam kurung, dipakai persis jadi punchline |
| Bahasa biasa | *"buatin stiker kucing sarkas soal tugas"* juga dilayani |

Generate **satu-satu**, dan setelah satu stiker jadi agent selalu menanyakan perintah berikutnya.

---

## Jenis Stiker

| Jenis | Isi | Jumlah Data |
| :--- | :--- | :---: |
| `/jomok` | Rusdi, Amba, Fuad, King Nasir, Ricardo Milos, Erwin Coek, lore Ngawi | 454 |
| `/absurd` | Shitpost absurd, figur dikasih nama lore | 324 |
| `/hewan` | Hewan bernama, kucing sarkas | 309 |
| `/brainrot` | Tung Tung Sahur, Tralalero, Bombardiro | 307 |
| `/panel` | Meme 2–4 panel beralur cerita | 267 |
| `/pilihan` | Dua pilihan template universal tolak vs terima | 342 |
| `/template` | Drake, Patrick, Doge dua pilihan | 212 |
| `/pantun` + `/bapak` | Pantun ikan hiu, jokes bapak-bapak | 179 |
| `/anime` | Reaksi anime teks Indonesia | 171 |
| `/moai` | Muka batu deadpan | 146 |
| `/wojak` + `/chad` | Doomer vs gigachad | 113 |
| `/kampus` | Sarkas wifi, AC, parkiran, dosen, tugas | — |

---

## Fitur

<details>
<summary><b>1. Sistem Gacha Anti-Monoton</b></summary>
<br>

- **Base acak per kategori** lewat `scripts/pick_base.py`, bukan dipilih manual dari CSV (AI bias ke baris atas).
- **Anti-ulang 10 terakhir** disimpan di file state, perintah yang sama dua kali hasilnya beda figur.
- **Rotasi teknik teks** (crop kalimat, crop kata, tempelan bar, Impact, label panah, dll) dan rotasi sudut punchline.
- **Rarity** terukur: label RARE hanya untuk karakter dengan ≤5 file di database.
</details>

<details>
<summary><b>2. Render Teks Gaya Stiker WA</b></summary>
<br>

- Teknik crop kalimat/kata/huruf dari stiker lain, tempelan bar, label panah merah, emoji tempel, level burik 0–2.
- Aturan visual: *too clean/HD = fake* — burik dan crop kasar itu wajib.
- **Prioritas v2.2.2b:** teks lama tidak boleh tersisa/nimpa dobel — kalau base sudah ada teks dan punchline bakal tabrakan atau sisa teksnya nggak nyambung, meme di-generate ulang pakai edit gambar AI (teks lama diganti teks baru style sama, teks lain yang nggak nyambung dihapus). Teks jomok tetap lurus, jangan melengkung.
- Visual check wajib dengan kontrak retry maksimal 2x.
</details>

<details>
<summary><b>3. Portable, Database Terbawa</b></summary>
<br>

- Satu folder berisi semua: `SKILL.md`, `MENU.md`, `INSTALL.md`, `scripts/`, `references/`, `examples/`, dan `database/` 2.824 gambar + `metadata.csv`.
- Copy folder ini ke direktori custom-skills agent mana pun, daftarkan di router, ketik `/meme`.
- Pertama kali terpasang, agent menunjukkan INSTALL.md + aturan main ke user.
</details>

---

## Cara Pasang

1. Clone/download repo ini.
2. Copy foldernya ke direktori custom-skills agent kamu, contoh `~/workspace/custom-skills/meme_sticker_bot/`, atau jalankan `./install.sh`.
3. Pastikan Python 3 + Pillow terpasang (`pip install Pillow`).
4. Daftarkan di router agent: skill `meme_sticker_bot`, trigger `/meme`.
5. Ketik `/meme` buat lihat menu, lalu generate pakai `/[jenis].[deskripsi]`.

Detail lengkap di [INSTALL.md](INSTALL.md).

---

## Galeri Preview

| Jomok (Rusdi, Amba, Fuad) | Absurd |
| :---: | :---: |
| <img src="Docs/screenshots/preview_jomok.jpg" alt="Preview kategori jomok" /> | <img src="Docs/screenshots/preview_absurd.jpg" alt="Preview kategori absurd" /> |
| **Brainrot (Tung Tung Sahur)** | **Hewan Bernama** |
| <img src="Docs/screenshots/preview_brainrot.jpg" alt="Preview kategori brainrot" /> | <img src="Docs/screenshots/preview_hewan.jpg" alt="Preview kategori hewan" /> |
| **Multi Panel Beralur** | **Pilihan Dua** |
| <img src="Docs/screenshots/preview_multi_panel.jpg" alt="Preview kategori multi panel" /> | <img src="Docs/screenshots/preview_pilihan_dua.jpg" alt="Preview kategori pilihan dua" /> |

---

## Roadmap

- [x] Dataset jomok 454 gambar terlabel + laporan style & teknik crop teks
- [x] Perluasan 11 kategori, total 2.824 gambar terlabel
- [x] Sistem perintah `/[jenis].[deskripsi]` + menu bot + generate satu-satu
- [x] Gacha anti-monoton + helper `pick_base.py`
- [x] Portable pack, database terbundel, tes instalasi fresh
- [x] Training 23 Des 2026: panel wajib alur/punchline nyambung + premis logika umum, tiru style database, tanpa teks konteks, bukan poster bersih, garis panel sejajar, hasil ACC disimpan ke database (8 contoh ACC, total 2.832 gambar)
- [x] v2.2.2b: aturan prioritas anti teks nimpa — generate ulang AI ganti teks, teks jomok lurus jangan melengkung, perintah jadi `/[jenis].[deskripsi]` biar belakang titik lebih leluasa
- [x] v2.2.1a: teks asli stiker wajib tertutup/terhapus, base bersih diprioritaskan
- [x] v2.1: teks custom pakai kurung, teks timpaan lebih besar (wrap 2 baris), agent nanya konteks bukan nolak

---

## Arsitektur & Spesifikasi Teknis

- **Trigger:** `/meme` (menu), `/[jenis].[deskripsi]` (generate)
- **Render:** Python 3 + Pillow (`scripts/make_sticker.py`)
- **Gacha:** `scripts/pick_base.py` + state anti-ulang `/tmp/meme_sticker_history.json`
- **Database:** 2.824 gambar JPEG maks 640px + `metadata.csv` (genre, karakter, gaya teks/desain, fungsi humor, teknik teks, transkrip, catatan humor, sumber)
- **Output:** stiker 512px, nama file unik anti-cache

---

## Catatan Hak Cipta

Gambar di `database/` adalah meme/stiker dari internet, hak cipta milik pembuat masing-masing. Repo ini untuk referensi pribadi belajar style meme dan riset, bukan redistribusi komersial. Kode script bebas dipakai.

---

<div align="center">

Dibuat oleh **[Kholik](https://github.com/kholikdev)**

</div>
