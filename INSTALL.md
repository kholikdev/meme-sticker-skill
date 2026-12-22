# Cara pasang meme_sticker_bot (portable)

Skill ini membawa databasenya sendiri, bisa dipasang di mana mana.

1. Ekstrak `meme_sticker_bot.zip` ke `~/workspace/custom-skills/meme_sticker_bot/`
   Isinya: SKILL.md, MENU.md, scripts/make_sticker.py, references/,
   examples/, dan database/ (2.702 gambar terlabel + metadata.csv).
2. Daftarkan di router AGENTS.md:
   - Meme sticker bot perintah `/[jenis].[tema]` (jomok, absurd, brainrot, hewan, moai, wojak, chad, anime, template, pantun, bapak, kampus): `meme_sticker_bot` — database 702 gambar terbundel di dalam skill, tampilkan MENU.md, generate satu-satu dan selalu tanyakan perintah berikutnya.
3. Tes: jalankan satu perintah, mis. `/jomok.libur`, render pakai
   scripts/make_sticker.py dari base di database/, cek visual, kirim hasilnya,
   lalu tanyakan perintah berikutnya.

Tidak butuh dataset eksternal. Gambar database hak cipta pembuat masing-masing,
referensi pribadi belajar style, bukan redistribusi komersial.

## Pertama kali terpasang

Agent wajib menunjukkan ringkasan INSTALL.md ini + aturan main ke user:
nama panggilan `/meme` (ketik `/meme` = menu), template `/[jenis].[tema]`,
generate satu-satu dan selalu tanyakan perintah berikutnya, sistem gacha
anti-monoton. Setelah itu user tinggal ketik perintah.
