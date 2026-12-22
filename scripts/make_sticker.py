#!/usr/bin/env python3
"""Render a jomok-style sticker: base photo + overlay text technique.

Techniques (from the 210-image dataset analysis):
  impact        typed Impact-style caps, white fill, black outline, bottom
  atas_bawah    top text + bottom text (--text-top / --text)
  bebas         small casual caption, mixed case, bottom-left
  crop_kalimat  each word in its own white crop box, slightly uneven
  crop_kata     words assembled from mismatched sizes/fonts, one word huge
  tempelan_bar  black bar pasted over the bottom, new text on the bar
  label_panah   red arrow + small label pointing into the frame

Optional: --emoji "😂" pasted big at text end, --burik 1|2 recompress.
Output is a square-ish WA sticker (longest side --size, default 512).
"""
import argparse, io, random, sys
from PIL import Image, ImageDraw, ImageFont

FONTS = {
    "condensed": "/usr/share/fonts/truetype/noto/NotoSansDisplay-CondensedBold.ttf",
    "sans": "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "dejavu": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "emoji": "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf",
}

def font(name, size):
    return ImageFont.truetype(FONTS[name], size)

def fit_font(draw, text, name, max_w, start):
    size = start
    while size > 12:
        f = font(name, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 4
    return font(name, 12)

def outlined(draw, xy, text, f, fill="white", outline="black", width=None):
    w = width or max(2, f.size // 9)
    draw.text(xy, text, font=f, fill=fill, stroke_width=w, stroke_fill=outline)

def paste_emoji(img, emoji, x, y, px):
    try:
        ef = ImageFont.truetype(FONTS["emoji"], 109)  # Noto Color Emoji fixed strikes
        layer = Image.new("RGBA", (140, 140), (0, 0, 0, 0))
        ImageDraw.Draw(layer).text((8, 8), emoji, font=ef, embedded_color=True)
        layer = layer.resize((px, px), Image.LANCZOS)
        img.paste(layer, (int(x), int(y)), layer)
    except Exception as e:
        print(f"emoji skipped: {e}", file=sys.stderr)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--image", required=True)
    ap.add_argument("--text", required=True)
    ap.add_argument("--text-top", default="")
    ap.add_argument("--technique", default="impact",
                    choices=["impact", "atas_bawah", "bebas", "crop_kalimat",
                             "crop_kata", "tempelan_bar", "label_panah", "pilihan"])
    ap.add_argument("--emoji", default="")
    ap.add_argument("--burik", type=int, default=1, choices=[0, 1, 2])
    ap.add_argument("--size", type=int, default=512)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--cover-old", action="store_true", help="cover original sticker text strips top/bottom")
    ap.add_argument("--layout", choices=["drake","buttons"], default="drake")
    ap.add_argument("--big-word", default="", help="crop_kata: word rendered huge (default: longest)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    rng = random.Random(a.seed)

    img = Image.open(a.image).convert("RGB")
    # center-crop to square-ish sticker frame, keep the figure
    w, h = img.size
    side = min(w, int(h * 1.05))
    img = img.crop(((w - side) // 2, 0, (w - side) // 2 + side, min(h, side)))
    img = img.resize((a.size, int(a.size * img.height / img.width)), Image.LANCZOS)
    W, H = img.size
    d = ImageDraw.Draw(img)
    text = a.text if a.technique == "bebas" else a.text.upper()
    if a.cover_old:
        # paint over original text strips (top banner + bottom caption area)
        from PIL import ImageDraw as _ID
        _d=_ID.Draw(img)
        _d.rectangle([0,0,W,int(H*0.185)],fill=img.getpixel((2,2)))
        _d.rectangle([0,int(H*0.86),W,H],fill="black")

    if a.technique in ("impact", "atas_bawah"):
        f = fit_font(d, text, "condensed", W * 0.94, int(H * 0.16))
        tw = d.textlength(text, font=f)
        outlined(d, ((W - tw) / 2 + rng.randint(-3, 3), H - f.size * 1.25), text, f)
        if a.technique == "atas_bawah" and a.text_top:
            t = a.text_top.upper()
            f2 = fit_font(d, t, "condensed", W * 0.94, int(H * 0.16))
            outlined(d, ((W - d.textlength(t, font=f2)) / 2, H * 0.02), t, f2)
    elif a.technique == "bebas":
        f = fit_font(d, text, "sans", W * 0.92, int(H * 0.11))
        outlined(d, (W * 0.04, H - f.size * 1.5), text, f, width=max(2, f.size // 10))
    elif a.technique == "crop_kalimat":
        words = text.split()
        rows, row, row_w = [], [], 0
        base = int(H * 0.11)
        for word in words:
            f = font("sans", base)
            ww = d.textlength(word, font=f) + 18
            if row and row_w + ww > W * 0.96:
                rows.append(row); row, row_w = [], 0
            row.append((word, ww)); row_w += ww + 6
        if row: rows.append(row)
        y = H - len(rows) * (base + 16) - 8
        for row in rows:
            x = (W - sum(w for _, w in row) - 6 * (len(row) - 1)) / 2
            for word, ww in row:
                dy = rng.randint(-3, 3)
                d.rectangle([x, y + dy, x + ww, y + dy + base + 10], fill="white")
                d.text((x + 9, y + dy + 3), word, font=font("sans", base), fill="black")
                x += ww + 6
            y += base + 16
    elif a.technique == "crop_kata":
        words = text.split()
        big = a.big_word.upper() if a.big_word else max(words, key=len)
        items = []
        for word in words:
            size = int(H * 0.17) if word == big else int(H * rng.uniform(0.07, 0.105))
            f = font(rng.choice(["condensed", "sans", "dejavu"]), size)
            items.append((word, f, d.textlength(word, font=f)))
        lines, line, lw = [], [], 0
        for it in items:
            if line and lw + it[2] > W * 0.95:
                lines.append(line); line, lw = [], 0
            line.append(it); lw += it[2] + W * 0.03
        if line: lines.append(line)
        total_h = sum(max(f.size for _, f, _ in ln) + 8 for ln in lines)
        y = H - total_h - 6
        for ln in lines:
            lh = max(f.size for _, f, _ in ln)
            x = W * 0.03
            for word, f, ww in ln:
                outlined(d, (x, y + (lh - f.size) + rng.randint(-4, 4)), word, f)
                x += ww + W * 0.03
            y += lh + 8
    elif a.technique == "tempelan_bar":
        # wrap long text to 2 lines instead of shrinking font tiny (v2.1)
        words, lines, cur = text.split(), [], ""
        for wd in words:
            if cur and len(cur) + 1 + len(wd) > 22 and len(lines) < 1:
                lines.append(cur); cur = wd
            else:
                cur = (cur + " " + wd).strip()
        lines.append(cur)
        f = font("sans", int(H * 0.085))
        while f.size > int(H * 0.055) and max(d.textlength(l, font=f) for l in lines) > W * 0.94:
            f = font("sans", f.size - 2)
        bar_h = int(f.size * 1.25 * len(lines) + H * 0.04)
        d.rectangle([0, H - bar_h, W, H], fill="black")
        y = H - bar_h + H * 0.02
        for l in lines:
            d.text(((W - d.textlength(l, font=f)) / 2, y), l, font=f, fill="white")
            y += f.size * 1.25
    elif a.technique == "label_panah":
        f = fit_font(d, text, "sans", W * 0.78, int(H * 0.11))
        lx, ly = W * 0.06, H * 0.78
        outlined(d, (lx, ly), text, f, width=max(2, f.size // 10))
        ax, ay = lx + d.textlength(text, font=f) + 14, ly - 6
        d.line([ax, ay + 46, ax + 52, ay], fill=(235, 30, 30), width=9)
        d.polygon([(ax + 52, ay - 4), (ax + 30, ay + 2), (ax + 48, ay + 22)],
                  fill=(235, 30, 30))

    elif a.technique == "pilihan":
        # universal gak mau (top) vs mana tahan (bottom), text in right panels
        def panel_text(t, box):
            x0,y0,x1,y1=box; words=t.split(); lines=[]; cur=""
            for wd in words:
                if cur and len(cur)+1+len(wd)>14: lines.append(cur); cur=wd
                else: cur=(cur+" "+wd).strip()
            if cur: lines.append(cur)
            f=font("sans", int(H*0.085))
            while f.size>24 and max(d.textlength(l,font=f) for l in lines)>(x1-x0)*0.92:
                f=font("sans",f.size-2)
            y=y0+((y1-y0)-f.size*1.2*len(lines))/2
            for l in lines:
                d.text((x0+((x1-x0)-d.textlength(l,font=f))/2,y),l,font=f,fill="black")
                y+=f.size*1.2
        if a.layout=="buttons":
            panel_text(a.text_top or "", (W*0.03,H*0.03,W*0.30,H*0.22))
            panel_text(text, (W*0.28,H*0.03,W*0.52,H*0.22))
        else:
            panel_text(a.text_top or "", (W//2,0,W,H//2))
            panel_text(text, (W//2,H//2,W,H))
    if a.emoji:
        paste_emoji(img, a.emoji, W * 0.80, H * 0.80, int(W * 0.18))

    if a.burik:
        small = 256 if a.burik == 1 else 160
        img = img.resize((small, int(small * H / W)), Image.BILINEAR)
        img = img.resize((W, H), Image.BILINEAR)
        buf = io.BytesIO()
        img.save(buf, "JPEG", quality=42 if a.burik == 1 else 26)
        img = Image.open(buf).convert("RGB")

    img.save(a.out)
    print(a.out, img.size)

if __name__ == "__main__":
    main()
