# Bailey's Adventures — Gemini Cartoon Reels Sandbox

> [!IMPORTANT]
> **Isolated Side-by-Side Sandbox:** This repository (`dweber33/gemini-bailey-adventure-comic`) is a standalone duplicate of Meta Muse's production repo (`dweber33/meta-muse-bailey-adventure-comic`), adapted for a **Rolling 7-Day Instagram Cartoon Reels pipeline** (`1080×1920` clean keyframes + `episode.json` animation/voice/SFX scripts). All Gemini runs write **only** to this repo and `BaileyAdventureGeminiSandbox` on Google Drive — never touching Meta Muse's live workflow. See [`PIPELINE.md`](PIPELINE.md), [`weekly-plan.md`](weekly-plan.md), [`voice-bible.md`](voice-bible.md), [`build_reel_package.py`](build_reel_package.py), and [`examples/episode-2026-12-06.json`](examples/episode-2026-12-06.json).

The story home for Bailey — Daniel and Karen's small black-and-tan scruffy dog
with the big pointy ears — and her daily comic strip.

## What this is

Bailey stars in a hand-drawn comic strip, three chapters a day, sent to Karen
on Facebook Messenger:

- **6:00am ET** — a morning strip, starting from bed
- **12:00pm ET** — a daytime adventure
- **6:00pm ET** — the evening chapter

Each day's three strips form one connected story (morning → midday → evening,
cause and effect). At 6pm the day's three strips go up as one carousel on
Instagram: **[@baileyweberadventures](https://www.instagram.com/baileyweberadventures/)**.

## Files

- [`story-bible.md`](story-bible.md) — the source of truth. Every strip run
  reads it before generating and updates it afterward: today's plan, the last
  7 days, open threads, the cast, storytelling craft, story seeds, the
  calendar, and the production rules.
- [`arc-log.md`](arc-log.md) — the full day-by-day story: what happened, which
  strips ran, and what changed. The bible keeps only the last 7 days;
  everything lives on here.
- [`characters.md`](characters.md) — full character sheets: Bailey, her
  humans, her friends, her antagonists, and her toys.
- [`production-log.md`](production-log.md) — how each strip got made:
  pre-posting check results, fix rounds, and Instagram post IDs.

## How the story works

- Bailey is always the focus and the protagonist. Other characters support
  her story, never take it over.
- The 6am run plans the whole day before drawing anything: what Bailey wants,
  what's in her way, where the day turns, one laugh, one moment of heart, and
  how it ends.
- Friends keep their names, looks, and voices. New characters get a name and a
  one-line description in the bible.
- Every strip reflects the real weather for Kissimmee, FL (zip 34747), the
  season, and the holidays. Thanksgiving is Thu Nov 26, 2026; Christmas is
  Fri Dec 25, 2026.
- Real life is the best material. Daniel can add real moments to the bible's
  "Daniel's notes" section, and the Muse weaves them in.
- Every strip passes a pre-posting check before it goes out: six panels with
  scene titles only, every speech bubble's tail pointing at the right
  character, legible text, natural she/her for Bailey, Bailey looking like
  herself, and every panel transition audited for position, props, time and
  light, characters present, and cause and effect.
- If a strip fails the check, it gets fixed or regenerated until it passes.
  A strip is never held and never sent known-wrong.

## The shape rules (added Nov 20)

The adventures were getting predictable — wake up, meet someone new, do
something together, go home — so three levers now apply:

1. **Vary the shape.** Cliffhangers, two-day arcs, starting mid-action, a day
   told partly from another character's point of view, a mystery across all
   three strips. The arc shape is checked against the last 7 days, not just
   the theme or setting.
2. **Bring back old friends first.** Ruby, Daisy, Finn, Mittens, the Squirrel,
   Holly, and George Michael return in new situations before a new friend is
   introduced. A new friend at most once a week, only when the story earns it.
3. **Raise the stakes.** The antagonists (Vacuum Monster, Garbage Truck,
   Lightning) and real problems — a lost toy, a mystery to solve, something
   Bailey has to work at. Not every day ends cozy at home.

And from the Nov 20 story review:

- **Endings:** Bailey falls asleep in bed at most twice a week. (She did every
  night Nov 13–19.)
- **Words:** fewer, shorter speech bubbles, and a rest for the lines that
  became tics ("Best ___ ever!").
- **Titles** name the story, not the friend.

## Upcoming

- **Sat Nov 21 — "The Garden Digger."** A mystery across all three strips,
  picking up the Nov 20 cliffhanger.
- **Thanksgiving week** — Daisy's overdue pond visit, the Garbage Truck's
  debut, and Bailey's first visit with cousin George Michael are waiting in
  the bible's story seeds.
- **Thanksgiving special — Thu Nov 26, 2026.** An all-day arc: the three
  strips tell the full Thanksgiving story, morning to night — the feast, the
  family, and what Bailey's thankful for. The Official Thanksgiving Taste
  Tester arc (Nov 19) is the lead-in.
- **Christmas — Fri Dec 25, 2026.**

## Contributing

Daniel owns the story. To change something, edit `story-bible.md` (or
`arc-log.md` / `characters.md`) and commit — Muse syncs the working bible
from this repo after each day's strips, so edits here flow into the next
day's comics.
