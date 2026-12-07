# The deck

The skill draws from `cards.txt` in this folder: one card per line, plain text.

- Blank lines and lines starting with `#` are skipped.
- Leading bullets (`*`, `-`, `•`) are stripped, so a pasted bulleted list works.
- Duplicate cards are counted once.

Anyone can replace the bundled deck with their own without touching the plugin:
put a file at `~/.oblique/deck.txt`, or set `OBLIQUE_DECK` to a path.
