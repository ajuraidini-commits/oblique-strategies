#!/bin/sh
# Builds oblique.zip: the skill as a standalone folder named "oblique-draw", ready to unzip into
# ~/.claude/skills/ (it then runs as /oblique-draw, keeping "draw" like the plugin's /oblique:draw). Output: dist/oblique.zip
# Copy it to the site at aldo-design/public/oblique/oblique.zip after any change to the skill or deck.
set -e
cd "$(dirname "$0")/.."
[ -f plugins/oblique/skills/draw/deck/cards.txt ] || { echo "Missing plugins/oblique/skills/draw/deck/cards.txt"; exit 1; }
tmp=$(mktemp -d)
cp -R plugins/oblique/skills/draw "$tmp/oblique-draw"
find "$tmp" -name '__pycache__' -prune -exec rm -rf {} +
mkdir -p dist
rm -f dist/oblique.zip
(cd "$tmp" && zip -rqX "$OLDPWD/dist/oblique.zip" oblique-draw)
rm -rf "$tmp"
echo "Built dist/oblique.zip"
