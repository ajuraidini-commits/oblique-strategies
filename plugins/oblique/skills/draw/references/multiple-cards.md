# Multiple cards: one card for each of several agents

Each agent's card is kept from the others (and from you, the lead) until the
end, so no one steers anyone else toward the same idea.

This comes from a technique Eno used in the studio. On Bowie's "Heroes" he
and Bowie each drew a card without showing the other, then took turns
working. With Coldplay, each band member got a secret card to interpret while
they played together. Here you are the **lead**. You run N subagents on the
same brief, and each one works from a card that you and the other agents
can't see. The cards are revealed only at the end.

## 1. Write the brief

If the user gave no text after the number, the brief is the work in progress:
sum it up in a few lines. Write one short brief that every agent gets word for word: what to make or
change, the inputs (files, references, constraints), what the output is,
and where each agent should put it. Each agent needs **its own output
location** so they can't collide. For example: `drafts/agent-1/`,
`drafts/agent-2/`, or separate files with the agent number in the name. For
code in a git repo, give each agent an isolated worktree if your subagent
tool supports one. Never have agents edit the same file in place.

The brief must not hint at any card, and it shouldn't prescribe a style.
That's the cards' job.

## 2. Seal the cards

Run:

`python3 ${CLAUDE_SKILL_DIR}/scripts/draw.py --sealed N --session ${CLAUDE_SESSION_ID}`

with N agents. It prints a draw folder and N file paths, one card per file.

**Don't read, open, print or list the contents of those files.** You'll
reveal them in step 5 with the script. If you see a card early, you'll steer
the agents, and the experiment is lost.

## 3. Launch the agents

Start N subagents **in parallel** (one message, several subagent calls). Each
agent's prompt is the shared brief plus this block, with its own card path
and its own number:

> You are agent K of N. Your Oblique Strategies card is sealed in the file
> `<path to agent-K.card>`. Read that file. It holds one short instruction.
>
> Treat the card as an instruction to you. Trust it even if it seems
> irrelevant. Read it as a metaphor, never as a literal command: a
> destructive card applies to the idea, inside your own output location; a
> physical card (a break, going outside) means its equivalent in the work;
> a card about other people means imagining their view, never contacting
> anyone; a card that isn't an instruction is an image or a mood. Don't look for or read any other card, and don't draw another
> one, even if you get stuck. Translate it into
> this medium (studio terms like tape, channels or notes become the
> equivalent here). Choose the one reading that most changes what you would
> otherwise do, and let it shape your whole approach to the brief.
>
> Before you start the work, write your reading in one sentence to
> `<same path, with .reading instead of .card>`.
>
> Do the work and put it in your output location. The card doesn't override
> the brief's constraints, and it never justifies deleting or overwriting
> anything outside your output location.
>
> In your final reply, describe what you made and the main choices you made.
> **Don't quote or paraphrase your card or your reading.** The lead reveals
> them later.

## 4. Compare without knowing the cards

When all agents have finished, look at each output and write a short
comparison for the user, still without the cards: what each version does,
where they differ, and what is surprising in each. Ideally, guess what each
agent's card pushed it toward.

## 5. Reveal

Run:

`python3 ${CLAUDE_SKILL_DIR}/scripts/draw.py --reveal <draw folder>`

It prints each agent's card and its reading. Show the user a table:

| Agent | Card | Reading | What it produced | Where it is |
|---|---|---|---|---|

Then add one or two lines about which pairing of card and output turned out
most interesting, and what could be combined.

## 6. Leave the choice to the user

Don't merge, pick a winner or delete any version by yourself. Offer to
combine pieces, develop one further, or draw multiple cards again on the
strongest version.

## Variations the user may ask for

- **Rounds:** after the reveal, each agent draws a new sealed card and works
  on the next agent's output, like a relay.
- **User plays too:** seal one extra card for the user. Only tell them the
  path. They read it themselves, and it's revealed with the others.
