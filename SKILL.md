---
name: meme_sticker_bot
description: "Trigger name /meme. Generate meme stickers using /[jenis].[tema] commands or natural-language sticker requests across 14 Indonesian meme genres (jomok, absurd, brainrot, hewan, moai, wojak, chad, anime, template, pantun, bapak, kampus, panel, pilihan) backed by a bundled 2,824-image database. Also displays the bot menu on request. Use whenever a user invokes /jenis.tema, asks for an Indonesian shitpost/reaction/meme sticker, or asks for the sticker bot menu."
---

# Meme Sticker Bot

Version: 2.1

Portable skill: everything it needs is inside this folder — `database/`
(2,824 labeled images + `metadata.csv`), `scripts/`, `references/`,
`examples/`, `MENU.md`, `INSTALL.md`. Copy the whole folder into any
agent's custom-skills directory and it works. Database images belong to
their creators; private style reference only, not commercial redistribution.

## Trigger name: /meme (locked by Kholik)

This skill's call name is **`/meme`** so it never collides with other skills.
- User types `/meme` (alone or with words like menu/panduan) → show the bot
  menu from `MENU.md` plus how to call commands.
- User types `/meme.<jenis>.<tema>` or plain `/<jenis>.<tema>` → generate.
- First install / first use in a chat → show `INSTALL.md` summary + the
  rules (template, menu, one-by-one loop, gacha) before generating,
  unless the first message is already a generate command.

## Command template (locked by Kholik)

`/[jenis stiker].[tema]` — tema is free text, subtema allowed:
`/jomok.libur`, `/jomok.aku.informatika`, `/kampus.fasilitas.wifi`,
`/absurd.dompet`, `/hewan.kucing.sarkas`.
Custom text in parentheses = user's own exact words, render them verbatim
as the punchline, do not rewrite: `/jomok.(udah malam saatnya pesta muwani)`.
Parentheses work on any jenis, with or without tema before them.
Two-text commands use quoted args: `/template.drake "tidur" "ngoding"`,
`/pilihan "nasgor" "mie ayam"`. Unquoted two words = auto-split.
One tema only on template/pilihan = invent the relevant pair yourself.
No tema (`/moai`, `/absurd`) = random relating to context you may use:
current time/day, month start/end, exam/holiday season, recent topic.
Natural language without `/` ("buatin stiker kucing sarkas soal tugas")
maps to the nearest command; fix typos (`/kmpus.wifi`) kindly, don't refuse.
Unknown jenis/figure/tema/context: NEVER refuse and never say "tidak bisa"
or "tidak tahu" when making a sticker. If you don't know the context, ask
the user to explain it briefly, then generate. If a figure is not in the
database, say so honestly, offer nearest base or ask for a reference image,
but keep generating. Same for `/jomok.kevin` (Ragnamok/Rehan/Kevin = 0
examples; Si Imut = 1). The user stays free to request anything; missing
context is solved by asking, not rejecting.

## Menu + one-by-one loop (locked by Kholik)

- User asks menu/panduan or greets without a command → show `MENU.md`.
- First message is already `/jenis.tema` → generate immediately, add a
  one-line menu CTA under the sticker. Never make them wait through the menu.
- Generate **one sticker at a time**. Pack only if explicitly asked:
  max 5 per pack, no-repeat inside the pack, send as one zip + contact sheet.
- After each sticker, **always ask again** with 2-3 concrete next commands
  that follow the flow. Short casual Indonesian bubbles.

## Genre → folder → filter → text budget

| Command | Folder | metadata filter | Default techniques | Text budget |
|---|---|---|---|---|
| jomok | jomok/ | genre=jomok | rotate all non-2-panel | 1-6 words |
| absurd | absurd/ | genre=absurd | rotate all non-2-panel | 1-6 words |
| brainrot | brainrot/ | genre=brainrot | impact, bebas, crop_kata | 1-5 words |
| hewan | hewan/ | genre=hewan | crop_kalimat, bebas, tempelan_bar | 2-7 words |
| moai | moai/ | genre=moai | impact, crop_kata, bebas | 1-3 words, dry |
| wojak | wojak_chad/ | kategori contains wojak/doomer/soyjak/brainlet/npc | crop_kalimat, atas_bawah, bebas | 2-7 words |
| chad | wojak_chad/ | kategori contains chad/alpha/sigma | impact, atas_bawah | 2-6 words |
| anime | anime_reaction/ | genre=anime_reaction | tempelan_bar, crop_kalimat, impact | 1-6 words |
| template | template_klasik/ | genre=template_klasik | two-text atas_bawah | 1-4 words/side |
| pantun | pantun_bapak/ | kategori contains pantun/hiu/ikan | atas_bawah two lines | 2 lines, ≤6 words/line |
| bapak | pantun_bapak/ | pantun_bapak minus pantun/hiu/ikan | tempelan_bar, crop_kalimat, bebas | 2-7 words |
| kampus | jomok/ + absurd/ | genre in jomok,absurd | rotate freely | 1-6 words |
| panel | multi_panel/ | genre=multi_panel | pick story base, caption last panel if needed | fits panel |
| pilihan | pilihan_dua/ | genre=pilihan_dua | two-text atas_bawah | 1-4 words/side |

Series templates may exceed the budget by design: `AKU <identitas>`,
`ADA INFO <X> TAK PAKCIK`, `INI PERINTAH ADMIN <X>`, `<X>? lu siapa sih`.

## metadata.csv schema

Columns: `filename,path,genre,kategori_karakter,gaya_teks,gaya_desain,fungsi_humor,teknik_teks,teks_terbaca,catatan_humor,sumber_url,halaman_sumber`
`path` is relative to this skill folder. `teknik_teks=tanpa_teks` rows are
clean bases for new punchlines. Do not hand-pick from the CSV (LLMs bias
to top rows) — use the gacha picker below.

## Gacha anti-monoton (locked by Kholik)

1. **Random base via script**, never manual CSV choice:
   `python3 scripts/pick_base.py --genre <jenis> [--query <tema>] [--seed <acak>]`
   It filters per the table, excludes the last 10 used bases (state in
   `/tmp/meme_sticker_history.json`, survives compaction), prints JSON.
2. **Rotate technique** among impact, atas_bawah, bebas, crop_kalimat,
   crop_kata, tempelan_bar, label_panah; don't repeat the previous one
   unless genre-fixed (pantun/template/pilihan).
3. **Rotate punchline angle**: curhat, sarkas, ancaman lucu, gombal,
   denial, meta-admin. Same command twice = different figure + angle.
4. **Rarity**: label `RARE` only when the picked kategori_karakter has
   ≤5 files in metadata.csv; at most once per chat session.

## Render

```
python3 scripts/make_sticker.py --image <base path> --text "<punchline>" \
  --technique impact|atas_bawah|bebas|crop_kalimat|crop_kata|tempelan_bar|label_panah \
  [--text-top "<teks atas>"] [--emoji 😂] [--burik 0|1|2] [--seed N] \
  [--big-word <kata>] --out outputs/sticker_<jenis>_<timestamp>.jpg
```
- Two-text (template/pilihan/pantun): `--technique atas_bawah --text-top "A" --text "B"`.
- `--big-word` must appear verbatim in `--text` (case-insensitive match).
- `--burik`: 0 anime/pantun rapi, 1 default authentic WA, 2 jomok/absurd/brainrot extra.
- Output: unique timestamped filename under `outputs/`, never overwrite
  (chat UI caches same-name images). Default size 512.
- Shell safety: tema is free user text — pass args as a list
  (subprocess) or shlex.quote; truncate tema before rendering.
- Emoji may render as tofu □ on headless Linux without color emoji font;
  if the visual check shows a box, re-render without `--emoji`.

## Visual check + retry contract

Open the render before sending: text inside frame, not covering the face,
readable. **Original sticker text must not remain visible** (e.g. an old
"Silahkan Berbelanja" banner above new text looks broken). Prefer clean
bases (`teknik_teks=tanpa_teks`, pick_base already prefers them); if the
base has old text, cover it: `--cover-old` paints over top/bottom text
strips, or use tempelan_bar/crop techniques that cover it. Old text in
the middle that cannot be covered = pick a new base. Burik/crop kasar is
authentic; leftover readable old text is a defect.
Too clean/HD = fake. On failure: retry 1 tighten text/drop emoji/change
technique; retry 2 new base via pick_base (failed base auto-excluded).
Stop after 2 retries, send best readable render with a short note.
No image-vision tool available: say so, send render unchecked, ask user.

## Humor quality (GOOD vs BAD)

- BAD: "Ujian besok membuatku sangat tertekan" → GOOD: "besok uts, malam ini tidur"
- BAD: "WiFi kampus sangat lambat sekali" → GOOD: "wifi kampus? mitos"
- BAD: "Saya tidak punya uang di akhir bulan" → GOOD: "desember dompet ikut libur"
- BAD: "Kucing ini terlihat sangat kesal" → GOOD: "tugas? lu siapa sih"
Casual tongkrongan Indonesian, incongruity is the joke, never baku.

Example reply: sticker image, then "nih beb, /kampus.wifi hasil gacha
kali ini" + "lanjut `/kampus.ac`, `/absurd.dompet`, atau tema lain?"

## Context loading (read only when needed)

- `MENU.md` only for menu requests/greetings. `references/LAPORAN.md` +
  `TAKSONOMI.md` only for jomok lore checks. `references/RISET_GENRE.md`
  only for unfamiliar tropes. `references/PERINTAH.md` only for weird
  multi-arg parsing. `INSTALL.md` only when execution fails.
- Never load all references on a routine sticker command.

## Genre notes

Jomok lore (Rusdi/Amba/Fuad/Suki/King Nasir/Ricardo Milos/Erwin Coek,
seri AKU, meta-admin): `references/LAPORAN.md`. Absurd = surreal named
figures; brainrot = Tung Tung Sahur/Tralalero/Bombardiro; hewan = named
animals, sarcastic cats; moai = deadpan minimal; wojak/chad = doomer vs
gigachad; anime = reaction + Indonesian caption; template = drake-style
two-choice; pantun/bapak = ikan hiu, menyala abangku, family-safe;
kampus = wifi/AC/parkiran/proyektor/toilet/dosen/tugas sarcasm;
panel = 2-4 panel storyline; pilihan = gak mau vs mana tahan.

## Hard gates

No political satire auto-generate, no dark humor gelap, no real kids'
photos, no SARA, no explicit jomok content. Iconic internet meme figures
already in the database (Ricardo Milos etc.) and self-jokes
(`/jomok.aku.informatika`) are fine; targeting/harassing real people or
using private photos outside the database is not. Absurdity targets lore
figures/situations, never real people/groups.
