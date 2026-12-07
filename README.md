# Oblique Strategies for Claude Code

In 1975 Brian Eno and Peter Schmidt published *Oblique Strategies: Over One
Hundred Worthwhile Dilemmas*, a deck of short, cryptic cards for breaking out
of habit when work gets stuck or too predictable. You draw one card and trust
it, even when it seems to have nothing to do with the problem.

This plugin gives the deck to **Claude**. Claude draws a card, reads it
against the work in front of it, makes one concrete change because of the
card, and tells you what changed. It works for code, design, writing,
strategy, or anything else in progress.

It can also draw **multiple cards**, one for each of several agents. Every
subagent gets the same brief and a sealed card that neither you, the lead agent nor
the other agents can see. The cards are revealed only after the work is done,
like the sessions where Eno and Bowie each drew a card without showing the
other.

## Install

In Claude Code:

```
/plugin marketplace add ajuraidini-commits/oblique-strategies
/plugin install oblique@oblique-strategies
```

No setup is needed: the deck comes with the plugin.

**Without the plugin system:** copy `plugins/oblique/skills/draw/` to
`~/.claude/skills/oblique-draw/` and call it as `/oblique-draw`. (The
[ZIP on the landing page](https://aldo.design/oblique) is this folder, ready to unzip.)

## Use

| You type | What happens |
|---|---|
| `/oblique:draw` | Claude draws one card and applies it to what you're working on now. |
| `/oblique:draw the onboarding copy` | Same, focused on the onboarding copy. |
| `/oblique:draw 3` | Multiple cards: three subagents each take the current work with a different card, then Claude compares the results and reveals the cards. |
| `/oblique:draw 3 names for the app` | Same, with a brief: three subagents each explore names for the app. |

After a draw, Claude reports:

> **Card:** the card, exactly as drawn
> **Reading:** what it means for this work
> **Move:** what Claude changed
> **Result:** what's different now

## When Claude draws on its own

Claude can also reach for the deck without being asked, but only in a few
situations:

- **Going in circles:** the same approach has failed twice or more.
- **Versions converging:** each new attempt rephrases the last one.
- **You ask for a different angle:** you call the work safe, generic or
  stuck, or ask for something unexpected.

It never draws on its own for precise or mechanical tasks, factual questions,
exact specs, urgent fixes, or in the middle of risky operations. It also
never draws when it's a subagent that already holds a card from a
multiple-cards draw. Before a
self-draw it says so in one line, and its report adds **Why I drew**. By
default it gets **2 self-draws per session**. Your own `/oblique:draw` calls
are never limited.

### Settings

Set these in Claude Code's settings (`settings.json`, under `env`):

| Setting | Effect |
|---|---|
| `"OBLIQUE_AUTO": "off"` | Claude only draws when you call `/oblique:draw`. |
| `"OBLIQUE_AUTO_LIMIT": "1"` | How many self-draws Claude gets per session (default 2). |
| `"OBLIQUE_DECK": "/path/to/deck.txt"` | Use a different deck. |

You can also put a deck of your own at `~/.oblique/deck.txt` to replace the
bundled one: one card per line, `#` for comments.

## How it behaves

- **No redraws.** Claude works with the card it gets. Cards that don't seem
  to fit are often the most useful ones.
- **Translated into your medium.** Many cards come from a recording studio.
  Claude reads "tape," "channels" or "tuning" in terms of layout, code,
  prose or strategy.
- **Real randomness, no repeats.** A script shuffles the deck, and you won't
  see the same card twice in one session until the deck has been used up.
- **Guardrails.** A card never overrides your instructions or constraints. It
  never justifies deleting, overwriting, publishing or sending anything, and
  never lowers quality where it matters (tests, accessibility, facts).

## Files

```
.claude-plugin/marketplace.json        # makes this repo installable as a marketplace
plugins/oblique/
  .claude-plugin/plugin.json
  skills/draw/
    SKILL.md                           # when and how Claude draws and acts on a card
    references/multiple-cards.md       # the multiple-cards process for several agents
    scripts/draw.py                    # shuffle, self-draw limits, sealed draws, reveal (Python 3, no dependencies)
    deck/cards.txt                     # the deck, one card per line
```

## Credit

*Oblique Strategies* © Brian Eno and Peter Schmidt, first published 1975.
The cards are included here with credit, for non-commercial use, and will be
removed if the rights holders ask. To own the deck,
[buy it from Eno's shop](https://www.enoshop.co.uk/shop/oblique-strategies).
This is an independent project, not affiliated with or endorsed by Brian Eno
or the Schmidt estate. The code is MIT-licensed. That license doesn't cover
the cards.
