#!/usr/bin/env python3
"""Gacha base picker: random row from database/metadata.csv, no-repeat aware.
Usage: pick_base.py --genre jomok [--query wifi] [--seed N] [--exclude a.jpg,b.jpg]
Prints JSON {path, filename, genre, kategori_karakter, teknik_teks, teks_terbaca}.
History (last 10) stored in /tmp/meme_sticker_history.json and auto-excluded."""
import argparse, csv, json, os, random, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HIST = "/tmp/meme_sticker_history.json"
MAP = {  # command -> (genre values, kategori include substrings or None, kategori exclude)
 "jomok": (["jomok"], None, []), "absurd": (["absurd"], None, []),
 "brainrot": (["brainrot"], None, []), "hewan": (["hewan"], None, []),
 "moai": (["moai"], None, []), "anime": (["anime_reaction"], None, []),
 "template": (["template_klasik"], None, []), "panel": (["multi_panel"], None, []),
 "pilihan": (["pilihan_dua"], ["universal"], []),
 "wojak": (["wojak_chad"], ["wojak","doomer","soyjak","brainlet","npc","chudjak","tradwife","enjoyer"], []),
 "chad": (["wojak_chad"], ["chad","alpha","sigma"], []),
 "pantun": (["pantun_bapak"], ["pantun","hiu","ikan"], []),
 "bapak": (["pantun_bapak"], None, ["pantun","hiu","ikan"]),
 "kampus": (["jomok","absurd"], None, []),
}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--genre", required=True, choices=sorted(MAP))
    ap.add_argument("--query", default="")
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--exclude", default="")
    a = ap.parse_args()
    genres, inc, exc = MAP[a.genre]
    rows = [r for r in csv.DictReader(open(os.path.join(ROOT,"database/metadata.csv"), encoding="utf-8"))
            if r["genre"] in genres
            and (inc is None or any(k in r["kategori_karakter"] for k in inc))
            and not any(k in r["kategori_karakter"] for k in exc)]
    if a.query:
        q = a.query.lower()
        hit = [r for r in rows if q in (r["teks_terbaca"]+" "+r["catatan_humor"]+" "+r["kategori_karakter"]).lower()]
        if hit: rows = hit
    hist = []
    if os.path.exists(HIST):
        try: hist = json.load(open(HIST))
        except Exception: hist = []
    banned = set(hist[-10:]) | {x for x in a.exclude.split(",") if x}
    pool = [r for r in rows if r["filename"] not in banned] or rows
    clean=[r for r in pool if r['teknik_teks']=='tanpa_teks' or not r['teks_terbaca']]
    if len(clean)>=5: pool=clean
    rng = random.Random(a.seed)
    r = rng.choice(pool)
    hist = (hist + [r["filename"]])[-10:]
    json.dump(hist, open(HIST,"w"))
    print(json.dumps({k: r[k] for k in ("path","filename","genre","kategori_karakter","teknik_teks","teks_terbaca")}, ensure_ascii=False))

if __name__ == "__main__":
    main()
