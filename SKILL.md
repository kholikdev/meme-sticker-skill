---
name: meme_sticker_bot
description: "Trigger name /meme. Generate meme stickers using /[jenis].[deskripsi] commands or natural-language sticker requests across 14 Indonesian meme genres (jomok, absurd, brainrot, hewan, moai, wojak, chad, anime, template, pantun, bapak, kampus, panel, pilihan) backed by a bundled 2,834-image database. Also displays the bot menu on request. Use whenever a user invokes /jenis.deskripsi, asks for an Indonesian shitpost/reaction/meme sticker, or asks for the sticker bot menu."
---

# Meme Sticker Bot

Version: 2.2.2b

Portable skill: everything it needs is inside this folder — `database/`
(2,834 labeled images + `metadata.csv`), `scripts/`, `references/`,
`examples/`, `MENU.md`, `INSTALL.md`. Copy the whole folder into any
agent's custom-skills directory and it works. Database images belong to
their creators; private style reference only, not commercial redistribution.

## PRIORITY rules (locked by Kholik, 2026-12-23, v2.2.2b)

These outrank render convenience, technique rotation, and speed. If a
lower rule conflicts with one of these, the priority rule wins:

0. **Always learn from revisions (Kholik, 2026-12-23).** Kholik is
   actively training this skill. Every correction, revision, or taste
   call he makes (what landed, what was "gak mudeng", text geometry,
   storyline clarity, wording) must be learned in the same turn: update
   this SKILL.md (priority rules first), MENU.md/README if the guide
   changes, and sync the GitHub folder copy when his PC is online.
   Never make him repeat a correction; prove the lesson on the next
   sticker. A praised result is also data — note what made it land
   (simple setup → punchline, familiar template, clear escalation).

1. **No leftover old text, no double overlay.** If the base already has
   text where the punchline belongs, or old+new text would overlap or
   read incoherently, regenerate via AI image edit (text-swap section
   below): old text replaced by the new punchline in the same style and
   position, other old text that no longer connects deleted. Never send
   new text stamped over readable old text.
2. **Jomok text stays straight.** Mostly straight baseline like the
   original, letters upright, at most slightly uneven/rough from burik
   compression. Curved/arched (melengkung) text is wrong for jomok
   jokes. Curve only if the original base text itself visibly curves.
3. **Exact text.** Custom text in parentheses and punchline spelling are
   rendered verbatim; AI results with wrong spelling get one corrected
   retry, then fall back to a clean base + script render.
4. **Visual check before sending.** Open every render/AI result first:
   no leftover old text, text inside frame, face not covered, readable,
   still burik (too clean/HD = fake).
5. **Clean bases use the fast path.** `tanpa_teks` bases and fully
   coverable old text use script render; AI regeneration is reserved
   for the overlapping/incoherent cases in rule 1. No image-edit tool
   available = say so and pick a clean base, never a broken overlay.
6. **Panel storyline must land (Kholik, 2026-12-23).** For `/panel`,
   before sending, read the panels in order and check: is there an
   actual joke/punchline, and does each panel connect to the next
   (setup → escalation → punchline)? If the base's story jumps or the
   punchline does not follow, do not just swap captions and ship it —
   either pick another base whose panels fit the deskripsi, or
   AI-generate/edit the continuation (rewrite dialogue/captions across
   all panels, or regenerate the final panel) so the story connects
   and the last panel pays off the first. A panel meme the user has to
   ask "ini maksudnya apa" about is a failed render. Check the premise
   against common knowledge/lore mechanics too (Kholik, 2026-12-23):
   e.g. babi ngepet is not "searched for" — one person guards the
   candle (jaga lilin, must not go out) while the partner turns into a
   pig and roams; the punchline comes from that setup (candle dies,
   guard falls asleep, pig comes back). Think through how the thing
   actually works in people's heads before writing the story. It must
   still LOOK like a meme (Kholik, 2026-12-23): a polished AI comic
   illustration generated from scratch is "bukan meme" even if the
   story is right. Prefer a familiar database panel template and
   AI text-swap/continuation that preserves its burik, rough meme
   look; full AI generation only as last resort and then forced
   low-res burik meme style, never clean storybook art. Rotate bases
   aggressively (Kholik, 2026-12-23): the database has thousands of
   images, so do not reuse the same template (stickman, angry man,
   etc.) back-to-back in a session unless he asks for that template;
   pick a fresh random base each command and only fall back to a
   known template if random picks keep failing the storyline check.
   Style imitation over exact copy (Kholik, 2026-12-23): a base does
   not have to be matched exactly. Imitate its style and adapt it to
   the deskripsi — for a real-person base keep the same person/face
   but change pose, movement, and scene to fit the story; for a
   cartoon/anime base the characters may be replaced (e.g. become
   emak-emak and a kurir) as long as the art style, colors, linework,
   and panel feel stay the same, with scenes/poses following the
   storyline. This is preferred over forcing mismatched template
   characters into a story they do not fit. This applies to ALL
   genres (jomok, absurd, brainrot, hewan, moai, wojak, chad, anime,
   template, pantun, bapak, kampus, panel, pilihan), and always
   anchored to the database: every sticker starts from a database
   base as its style/character reference — never free-generate a
   sticker with no database anchor. Save praised results into the
   database (Kholik, 2026-12-23): when he praises/ACCs a sticker
   ("mantap", "paling mantap", thumbs up), copy it into the matching
   `database/<genre>/` folder as `<genre>_acc_NNN.jpg`, append a
   `metadata.csv` row noting why it landed, and bump the database
   count in this skill — praised outputs become gold examples future
   stickers learn from. No context/explainer text
   (Kholik, 2026-12-23): never add a caption that explains the joke
   or its context (e.g. "joke Sunda: nu penting dapur ngebul") —
   that makes it stop being a meme. Only in-meme text is allowed:
   dialogue, choice labels, and the punchline itself. If the joke
   needs a context caption to land, fix the joke, not the caption.
   Clean graphic posters are not memes either (Kholik, 2026-12-23):
   a tidy THIS-OR-THAT infographic with icons and bold labels is
   "bukan meme" even when anchored to the database. Pilihan (and
   every genre) needs a meme template with a character, reaction,
   or punchline — dilemma face, buttons, drake, sweating choice —
   in burik meme style, not a clean poster layout. Panel grid lines
   must align across the whole image (Kholik, 2026-12-23): check
   dividers are straight and continuous left-to-right/top-to-bottom
   in the visual check; misaligned center lines = fix before sending,
   script-compositing the grid if AI generation offsets it.
   WhatsApp delivery note (tested 2026-12-23): attachments sent from
   here arrive as images, not native WA stickers, even as 512x512
   webp. Do not claim native sticker delivery; offer the 512 webp
   file so Kholik can add it via WA's create-sticker from image.

   Face-swap proportions (Kholik, 2026-12-24, contoh bagus
   `database/jomok/jomok_acc_001.jpg` AKU MAPALA): when swapping a
   ref face / clothing / hat onto a jomok base, check proportions in
   the visual check — head proportional to body (not oversized), head
   width natural (not weirdly wide), neck slim not too wide, clean
   jaw-to-neck transition under the ears (no neck-like bulge under
   the ear making it look janggal), eyes looking at camera unless
   asked otherwise, hat/accessory size just right (kegedean and
   kekecilan both wrong, adjust dikit aja), face likeness from jaw
   and facial structure of the ref. Iterate one fix at a time per
   his/friend's feedback; if an edit barely changes anything, say so
   honestly and retry stronger.

## Trigger name: /meme (locked by Kholik)

This skill's call name is **`/meme`** so it never collides with other skills.
- User types `/meme` (alone or with words like menu/panduan) → show the bot
  menu from `MENU.md` plus how to call commands.
- User types `/meme.<jenis>.<deskripsi>` or plain `/<jenis>.<deskripsi>` → generate.
- First install / first use in a chat → show `INSTALL.md` summary + the
  rules (template, menu, one-by-one loop, gacha) before generating,
  unless the first message is already a generate command.

## Command template (locked by Kholik)

`/[jenis stiker].[deskripsi]` — deskripsi is free text, subdeskripsi allowed:
`/jomok.libur`, `/jomok.aku.informatika`, `/kampus.fasilitas.wifi`,
`/absurd.dompet`, `/hewan.kucing.sarkas`.
Deskripsi (not "tema", renamed by Kholik 2026-12-23) is deliberately
looser than a topic word: after the dot the user may describe a whole
situation, expression, scene, or vibe in several words, e.g.
`/jomok.dompet kosong tapi tetap senyum`, `/kampus.dosen masuk kelas
tiba-tiba kuis`. Interpret it as the sticker brief, not a keyword.
Custom text in parentheses = user's own exact words, render them verbatim
as the punchline, do not rewrite: `/jomok.(udah malam saatnya pesta muwani)`.
Parentheses work on any jenis, with or without deskripsi before them.
Two-text commands use quoted args: `/template.drake "tidur" "ngoding"`,
`/pilihan "nasgor" "mie ayam"`. Unquoted two words = auto-split.
One deskripsi only on template/pilihan = invent the relevant pair yourself.
No deskripsi (`/moai`, `/absurd`) = random relating to context you may use:
current time/day, month start/end, exam/holiday season, recent topic.
Natural language without `/` ("buatin stiker kucing sarkas soal tugas")
maps to the nearest command; fix typos (`/kmpus.wifi`) kindly, don't refuse.
Unknown jenis/figure/deskripsi/context: NEVER refuse and never say "tidak bisa"
or "tidak tahu" when making a sticker. If you don't know the context, ask
the user to explain it briefly, then generate. If a figure is not in the
database, say so honestly, offer nearest base or ask for a reference image,
but keep generating. Same for `/jomok.kevin` (Ragnamok/Rehan/Kevin = 0
examples; Si Imut = 1). The user stays free to request anything; missing
context is solved by asking, not rejecting.

## Menu + one-by-one loop (locked by Kholik)

- User asks menu/panduan or greets without a command → show `MENU.md`.
- First message is already `/jenis.deskripsi` → generate immediately, add a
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
   `python3 scripts/pick_base.py --genre <jenis> [--query <deskripsi>] [--seed <acak>]`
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
- Shell safety: deskripsi is free user text — pass args as a list
  (subprocess) or shlex.quote; truncate deskripsi before rendering.
- Emoji may render as tofu □ on headless Linux without color emoji font;
  if the visual check shows a box, re-render without `--emoji`.

## AI text-swap regeneration (PRIORITY, locked by Kholik, 2026-12-23)

Overlaying new text on a base that already has text often looks broken:
the old text peeks out behind/around the new one. When the picked base
already carries text and either (a) the old text sits where the new
punchline belongs, (b) old and new text are similar/overlapping, or
(c) leftover old text would read incoherently with the new punchline,
do NOT overlay. Regenerate the meme with image editing instead:

1. Pass the base image to the image-edit/generation tool with an explicit
   prompt: keep the same figure, pose, composition, and burik low-res WA
   sticker quality; replace the old text (quote it) with exactly the new
   punchline in the same style/position (e.g. big white Impact capitals,
   black outline) AND the same text geometry as the original: jomok
   sticker text sits on a mostly straight baseline (Kholik, 2026-12-23:
   curved/arched text is wrong for jomok jokes, too melengkung) — keep
   it straight like the original, at most slightly uneven/wobbly letters
   and rough edges for the burik feel, never an arc. Only curve when the
   original base text itself visibly curves. Delete any other old text that no longer connects
   (e.g. a top line) and fill that area naturally; no other text.
2. Example: base "YAUDAH / MAU GMNA LAGI" + punchline "yah gimana lagi"
   → AI edit removes "YAUDAH", bottom becomes "YAH GIMANA LAGI" in the
   same Impact style. Never send the double-text overlay version.
3. Visual-check the AI result: exact spelling of the punchline, no
   leftover old text, figure/pose unchanged, still burik (not clean HD).
   Wrong spelling or leftover text = one AI retry with the correction
   spelled out; still wrong = fall back to a clean base + script render.
4. Clean bases (`tanpa_teks`) and bases whose old text is fully covered
   by tempelan_bar/crop/--cover-old still use the fast script render.
   AI regeneration is for the overlapping/incoherent cases, not default.
5. If no image-edit tool is available in the environment, say so, then
   pick a clean base instead of sending a broken overlay.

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
technique, or AI text-swap regeneration when old text overlaps or reads
incoherently (see section above); retry 2 new base via pick_base (failed
base auto-excluded).
Stop after 2 retries, send best readable render with a short note.
No image-vision tool available: say so, send render unchecked, ask user.

## Humor quality (GOOD vs BAD)

- BAD: "Ujian besok membuatku sangat tertekan" → GOOD: "besok uts, malam ini tidur"
- BAD: "WiFi kampus sangat lambat sekali" → GOOD: "wifi kampus? mitos"
- BAD: "Saya tidak punya uang di akhir bulan" → GOOD: "desember dompet ikut libur"
- BAD: "Kucing ini terlihat sangat kesal" → GOOD: "tugas? lu siapa sih"
Casual tongkrongan Indonesian, incongruity is the joke, never baku.

Example reply: sticker image, then "nih beb, /kampus.wifi hasil gacha
kali ini" + "lanjut `/kampus.ac`, `/absurd.dompet`, atau deskripsi lain?"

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

## Clothing reference (ref pakaian)

User can attach a photo as clothing/outfit reference with any command:
`/jomok.(aku its kamu apa?😎) tambahan ada ref almet kampus itsnu`
plus a photo of someone wearing the almet (jas almamater) / uniform /
any outfit. Take ONLY the clothing from the reference photo (almet color,
logo, style, accessories) and put it on the jomok/meme figure from the
database — keep the meme figure, pose, and sticker style; do not copy the
reference person's face/body/identity. Works for any outfit: almet kampus,
seragam, jersey, hoodie, jas, kostum. If the clothing is unclear in the
photo, ask which part to take instead of refusing. Use image editing with
the base sticker + reference photo, then render text as usual, cover old
text, visual check that outfit matches ref and figure stays the meme figure.
