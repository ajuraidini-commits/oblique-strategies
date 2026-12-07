#!/usr/bin/env python3
"""Draw cards from the Oblique Strategies deck.

The deck is a plain text file, one card per line. Blank lines and lines
starting with '#' are ignored, leading bullets are stripped, and duplicate
cards are counted once. The first file found is used:
  1. the path in the OBLIQUE_DECK environment variable
  2. ~/.oblique/deck.txt (a personal deck that replaces the bundled one)
  3. deck/cards.txt next to this script's skill folder (the bundled deck)

Usage:
  draw.py                       Draw one card and print it.
  draw.py --session ID          Same, but never repeat a card within session ID
                                until the whole deck has been drawn.
  draw.py --sealed N            Draw N different cards for multiple agents
                                use. Each card is written to its own file and
                                ONLY the file paths are printed, so the caller
                                never sees the cards.
  draw.py --reveal DIR          Print the cards (and any readings the agents
                                left) from a sealed draw directory.
  draw.py --check               Report where the deck is and how many cards
                                it holds, without drawing.
  draw.py --auto --session ID   A draw Claude starts on its own. Refused if
                                OBLIQUE_AUTO is "off", or once the session has
                                used OBLIQUE_AUTO_LIMIT self-draws (default 2).
  draw.py --reset --session ID  Forget which cards were drawn in a session.
"""

import argparse
import json
import os
import random
import secrets
import sys
import time
from pathlib import Path

HOME = Path(os.environ.get("OBLIQUE_HOME", Path.home() / ".oblique"))
SESSIONS = HOME / "sessions"
DRAWS = HOME / "draws"
BUNDLED = Path(__file__).resolve().parent.parent / "deck" / "cards.txt"
PERSONAL = HOME / "deck.txt"


def find_deck():
    if os.environ.get("OBLIQUE_DECK"):
        return Path(os.environ["OBLIQUE_DECK"]).expanduser()
    if PERSONAL.is_file():
        return PERSONAL
    return BUNDLED


DECK = find_deck()
SETUP_HELP = f"""No deck found at {DECK}

The skill expects its deck at {BUNDLED}
(one card per line). If it is missing, reinstall or update the plugin.
To use a deck of your own instead, put it at {PERSONAL} or set OBLIQUE_DECK."""

rng = random.SystemRandom()


def load_deck():
    if not DECK.is_file():
        sys.exit(SETUP_HELP)
    seen, cards = set(), []
    for raw in DECK.read_text(encoding="utf-8").splitlines():
        line = raw.strip().lstrip("*-•").strip()
        if not line or line.startswith("#"):
            continue
        key = " ".join(line.lower().split())
        if key in seen:
            continue
        seen.add(key)
        cards.append(line)
    if not cards:
        sys.exit(f"The deck at {DECK} has no cards yet. Add one card per line.")
    return cards


def session_file(session_id):
    safe = "".join(c for c in session_id if c.isalnum() or c in "-_")[:80] or "default"
    return SESSIONS / f"{safe}.json"


def load_state(session_id):
    if not session_id:
        return {"drawn": [], "auto": 0}
    try:
        data = json.loads(session_file(session_id).read_text(encoding="utf-8"))
        return {"drawn": data.get("drawn", []), "auto": int(data.get("auto", 0))}
    except (OSError, ValueError):
        return {"drawn": [], "auto": 0}


def save_state(session_id, state):
    if not session_id:
        return
    SESSIONS.mkdir(parents=True, exist_ok=True)
    session_file(session_id).write_text(json.dumps(state, indent=2), encoding="utf-8")


def load_drawn(session_id):
    return load_state(session_id)["drawn"]


def save_drawn(session_id, drawn):
    state = load_state(session_id)
    state["drawn"] = drawn
    save_state(session_id, state)


def auto_allowed(session_id):
    """Check (and count) a draw Claude starts on its own. Returns a refusal or None."""
    if os.environ.get("OBLIQUE_AUTO", "on").strip().lower() in ("off", "0", "false", "no"):
        return "Self-draws are turned off (OBLIQUE_AUTO=off). Only the user can draw a card."
    try:
        limit = int(os.environ.get("OBLIQUE_AUTO_LIMIT", "2"))
    except ValueError:
        limit = 2
    state = load_state(session_id)
    if state["auto"] >= limit:
        return (f"This session has used its {limit} self-draw(s) (OBLIQUE_AUTO_LIMIT). "
                "Don't draw again on your own; carry on, or tell the user you're stuck.")
    state["auto"] += 1
    save_state(session_id, state)
    return None


def draw(n, session_id):
    cards = load_deck()
    if n > len(cards):
        sys.exit(f"Asked for {n} cards but the deck only holds {len(cards)}.")
    drawn = load_drawn(session_id)
    pool = [c for c in cards if c not in drawn]
    if len(pool) < n:  # deck exhausted for this session: reshuffle everything
        drawn, pool = [], list(cards)
    picks = rng.sample(pool, n)
    save_drawn(session_id, drawn + picks)
    return picks


def seal(n, session_id):
    picks = draw(n, session_id)
    stamp = time.strftime("%Y%m%d-%H%M%S") + "-" + secrets.token_hex(3)
    folder = DRAWS / stamp
    folder.mkdir(parents=True, exist_ok=True)
    paths = []
    for i, card in enumerate(picks, start=1):
        path = folder / f"agent-{i}.card"
        path.write_text(card + "\n", encoding="utf-8")
        paths.append(path)
    print(f"SEALED DRAW: {folder}")
    print("Give each agent ONE path. Do not open these files yourself.")
    for p in paths:
        print(p)


def reveal(folder):
    folder = Path(folder).expanduser()
    cards = sorted(folder.glob("agent-*.card"), key=lambda p: int(p.stem.split("-")[1]))
    if not cards:
        sys.exit(f"No sealed cards found in {folder}")
    for card in cards:
        name = card.stem
        print(f"{name}: {card.read_text(encoding='utf-8').strip()}")
        reading = card.with_suffix(".reading")
        if reading.is_file():
            print(f"  reading: {reading.read_text(encoding='utf-8').strip()}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--session", default="", help="session id for no-repeat draws")
    ap.add_argument("--sealed", type=int, metavar="N", help="multiple cards: one sealed card for each of N agents")
    ap.add_argument("--reveal", metavar="DIR", help="reveal a sealed draw")
    ap.add_argument("--check", action="store_true", help="report deck location and size")
    ap.add_argument("--auto", action="store_true", help="a draw Claude starts on its own")
    ap.add_argument("--reset", action="store_true", help="forget a session's drawn cards")
    args = ap.parse_args()

    if args.check:
        cards = load_deck()
        print(f"Deck: {DECK} ({len(cards)} unique cards)")
    elif args.reset:
        if args.session:
            session_file(args.session).unlink(missing_ok=True)
        print("Session history cleared.")
    elif args.reveal:
        reveal(args.reveal)
    elif args.sealed:
        if args.sealed < 1:
            sys.exit("--sealed needs a number of agents, 1 or more.")
        seal(args.sealed, args.session)
    else:
        if args.auto:
            refusal = auto_allowed(args.session)
            if refusal:
                print(refusal)
                sys.exit(3)
        print(draw(1, args.session)[0])


if __name__ == "__main__":
    main()
