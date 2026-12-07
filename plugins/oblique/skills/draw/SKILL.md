---
description: Draw a Brian Eno / Peter Schmidt Oblique Strategies card and act on it yourself, changing your own approach to the work. The user can call it (/oblique:draw as a plugin or /oblique-draw as a standalone skill; add a number such as 3 for multiple cards: one card for each of several subagents). You may also call it on your own, sparingly, when you are genuinely stuck on open-ended work (code, design, writing, strategy) as described in the skill.
when_to_use: Use on your own only when one of these is true. The same approach has failed twice or more (the same error or failing test after two fixes, a layout that keeps breaking the same way). Successive versions keep coming back the same (a third draft that is a rephrasing of the first two). The user says the work is too safe, generic, predictable or stuck, or asks for something different, unexpected or a fresh angle. Never use it for precise or mechanical tasks, factual questions, exact specs, urgent fixes, or work in the middle of a risky operation.
argument-hint: "[number of agents] [what to work on]"
allowed-tools: Bash(python3 ${CLAUDE_SKILL_DIR}/scripts/draw.py *)
---

# Oblique Strategies: draw a card and act on it

In 1975 Brian Eno and Peter Schmidt published *Oblique Strategies*, a deck of
short, cryptic instructions for getting out of a habit under pressure. You
draw a card when you're stuck or too sure of yourself, and you trust it even
when its relevance is unclear.

**The card is for you, Claude, not for the user.** You draw it, read it
against the work, and change what you do.

Arguments from the user, if any: `$ARGUMENTS`

## Who started this draw?

- **The user**, with the slash command (`/oblique:draw` when installed as
  a plugin, `/oblique-draw` when installed as a standalone skill): follow the user's arguments (see
  "Pick the mode"). The user's call is never limited.
- **You, on your own**: see "Drawing on your own" first, then do a single draw.

## Pick the mode (user-started draws)

The examples use `/oblique:draw`; as a standalone skill the same commands are
`/oblique-draw`, `/oblique-draw the homepage hero`, `/oblique-draw 3 ...`.

- **No number** (`/oblique:draw`, or `/oblique:draw the homepage hero`): a
  **single draw** applied to your own current work. Any text is the focus.
  With no text, the focus is whatever you and the user are working on now.
- **A number of 2 or more first** (`/oblique:draw 3`, or
  `/oblique:draw 3 explore names for the app`): **multiple cards**, one card
  for each of that many subagents. Read
  `${CLAUDE_SKILL_DIR}/references/multiple-cards.md` and follow it. Any text
  after the number is the brief every agent shares; usually there is none,
  and the brief is the current work.
- **`1` first** is the same as a single draw.

If nothing is in progress and the user gave no focus, ask in one line what
the card should be applied to, then draw.

## Single draw

1. **Draw.**
   - Started by the user:
     `python3 ${CLAUDE_SKILL_DIR}/scripts/draw.py --session ${CLAUDE_SESSION_ID}`
   - Started by you:
     `python3 ${CLAUDE_SKILL_DIR}/scripts/draw.py --auto --session ${CLAUDE_SESSION_ID}`

   The output is the card. If the script refuses a self-draw (it's turned
   off, or the session's limit is used up), don't draw. Carry on, or tell the
   user plainly that you're stuck and what you've tried. If the script says
   there's no deck, show that message to the user and stop. Never invent a
   card.
2. **Commit to that card.** Don't redraw, and don't swap it for one that
   "fits better." If it seems irrelevant, that's when it's most useful. One
   card per draw.
3. **Read it as a metaphor, against the work.** A card is a prompt for
   thinking, never a literal command to act on the world. Read it
   figuratively, in the terms of the work in front of you:
   - **Studio language** (tape, channels, tuning, notes, recordings):
     translate it into the medium. Tracks → layers, components or sections;
     notes → elements, words, lines of code; tuning → tone, calibration, fit;
     silence → whitespace, omission, restraint.
   - **Destructive words** (destroy, decay, remove, short circuit, discard,
     worst impulse): apply them to the idea, in a copy, a branch or a draft.
     Never delete, overwrite or break the user's actual work, files or data.
   - **Physical or personal actions** (take a break, go outside, wash up,
     breathe, earplugs, a massage, silence): you can't do them and shouldn't
     pretend to. Find their equivalent in the work: step back and reread the
     brief, look at it from outside, slow down, stop adding, change nothing.
   - **Cards about other people** (a friend, "unqualified" people, other
     sources): imagine that perspective, or consult reference material.
     Never contact anyone, and never send anything.
   - **Cards about revealing or giving away:** reveal more of the idea, the
     process or the intent. Never secrets, credentials or private data.
   - **Cards that aren't instructions** (a single word, a description of an
     artwork, a fragment): take them as an image or a mood and let that
     shape the work. Don't stall, and don't redraw.

   Pick **one** reading, preferably the one that pushes hardest against
   what you were going to do anyway. A reading that just confirms your
   current plan is too safe.
4. **Make one concrete move.** Change the work, don't just comment on it:
   cut, reorder, rewrite, rebuild, add, remove or reframe. Keep the move
   within the scope the user gave you.
5. **Report it, briefly:**

   > **Card:** the card, exactly as drawn
   > **Why I drew:** only for a self-draw: what you were stuck on, in one line
   > **Reading:** what the card means for this work, in one sentence
   > **Move:** what you changed
   > **Result:** what's different now, and whether it's better, worse or just different

   Then finish the current task, now changed by the card. **A card lasts for
   that task only:** when the next task starts, go back to your usual
   approach unless the user asks to keep the card in play. Don't keep
   mentioning the card afterward unless the user asks.

## Drawing on your own

You may draw without being asked, but rarely. A self-draw should feel like a
colleague reaching for the deck after the third failed attempt, not a habit.

**Draw only when one of these is true:**
- **You're going in circles:** the same approach has failed twice or more.
  For example: the same error or failing test after two fixes, or a layout
  that keeps breaking the same way.
- **Your versions keep converging:** a new attempt is a rephrasing of the
  last ones. For example: a third set of names, headlines or concepts that
  share the same idea.
- **The user asks for a different angle:** they call the work safe, generic,
  predictable or samey, say they're stuck, or ask for something unexpected
  without saying what.

**Never draw on your own when:**
- the task is precise or mechanical (a rename, a typo, a config change, a
  data cleanup), or has an exact spec to meet
- the user asked a factual question, or wants an answer rather than a piece
  of work
- the work is urgent (an outage, a broken build blocking others) or you're
  in the middle of something risky (a migration, a deploy, a data change)
- you're a subagent in a multiple-cards draw: you already hold a card
- you've already drawn for this same problem, or the user told you not to
- the project's CLAUDE.md or the user says to only draw when asked

**Before drawing, say so in one line**, for example: "I've tried two fixes
that failed the same way, so I'm drawing an Oblique Strategy." Then draw with
`--auto`. The script allows a limited number of self-draws per session
(2 by default) and refuses the rest. Treat a refusal as final.

If the user is unhappy with a self-draw's result, roll it back and carry on
the usual way.

## What a card can never do

A card changes your creative approach. It never changes your obligations:

- It never overrides the user's instructions, constraints, brand rules,
  deadlines or scope. When the literal reading conflicts with them, choose a
  metaphorical reading. Don't redraw.
- It never justifies destructive or hard-to-undo actions: deleting files or
  data, force-pushing, overwriting the user's originals, sending messages,
  publishing, or spending money. For a "destroy" or "remove" card, cut from
  a copy, a branch or a draft.
- It never lowers quality or safety where they matter: tests, accessibility,
  security, accuracy of facts. "Emphasize the flaws" can shape an aesthetic,
  but it doesn't mean shipping a bug.
- The user can always roll back. The card was an experiment, not a
  commitment made on their behalf.

## Settings (for the user)

Set these in Claude Code's settings under `env`:
- `OBLIQUE_AUTO=off`: Claude only draws when you call it (`/oblique:draw` or `/oblique-draw`).
- `OBLIQUE_AUTO_LIMIT=1` (or any number): how many self-draws Claude can make
  per session. The default is 2.
- `OBLIQUE_DECK=/path/to/deck.txt`: use a different deck.
