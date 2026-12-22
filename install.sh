#!/usr/bin/env bash
set -e
DEST="${1:-$HOME/workspace/custom-skills/meme_sticker_bot}"
mkdir -p "$(dirname "$DEST")"
cp -r "$(dirname "$0")" "$DEST"
python3 -c "import PIL" 2>/dev/null || pip install --user Pillow
echo "Terpasang di $DEST"
echo "Daftarkan di router agent kamu, lalu ketik /meme buat lihat menu."
