# late-night-swimclub-india

Always-on archive TV with free Indian film, after SPELUNKR's Late Nite Swimclub. Repo `vaibhavgit9210/late-night-swimclub-india`, live at https://vaibhavkumar.is-a.dev/late-night-swimclub-india/ (Pages from `gh-pages`: push BOTH `main` and `main:gh-pages`).

- `index.html`: the whole site. CSS, player, timetable, guide and pixel art, with the fonts, icons and Hindi words inlined. No build step, edit it directly.
- `lineup.js`: `TAPES` (what each film is and which archive.org files it is made of), `CHANNELS`, `BUMPS` (the cards between programmes). The format is explained at the top of the file.
- `tools/check.mjs`: timetable invariants; with `tapes` it also checks every file on archive.org. Run it after any lineup change.
- `icon.svg`, `og.png`, `docs/`: made from the page itself.

## Timetable

Pure function of the clock from `EPOCH` (21 Dec 2026, midnight India). Channel `i`, round `n`: every tape once, shuffled with a seeded generator, and nothing returns until 60% of the others have been on. Shorts go before films. `BUMP` = 24 s card between programmes. **Any change to a channel's tapes, trims or order moves that whole channel's schedule.** Harmless, but people mid-film get cut off.

## Player

Two `<video>` elements, `act` on screen and `idle` loading the next reel. `mode` is one of off, tune, play, pause, rest, stuck. `lag` is how far behind the station clock the viewer is. The important functions are `show()` (put on whatever goes out at now - lag), `next()` (reel or programme finished), `rest()` (the card), `snag()` (three tries, then the "tape phans gayi" card).

- After a slow load the seek point is moved forward to where the channel has got to, so people stay together.
- At the end of a programme a viewer less than 90 s late is pulled back to live during the card.
- The TV ON button is what gives browsers the tap they need before playing sound. If one still refuses, it plays muted with an AWAAZ ON KARO button.
- `mute:1` tapes play a tanpura made with WebAudio, because the silent films have no sound or a soundtrack of unknown origin.
- `fill` squeezes copies that were stretched wide, `zoom` enlarges copies with black borders. Both use a 4:3 box (`video.box`) so full screen stays right.

Test hooks: `?at=2026-12-24T22:00` starts the station clock there. `?shot=off|tune|rest|stuck|guide|about` draws that state at a fixed time with no network, for screenshots.

## What may go on air

1. First released in India at least 61 calendar years ago (2026: up to 1965; the films of 1966 join on 1 Jan 2027), or openly licensed by the owner.
2. No streaming rips, no modern restorations or Blu-rays, no tape that itself forbids transmission.
3. **Look at frames from the middle before adding anything.** archive.org titles lie: `dli.MoI.films.001186`, "Yoga for Health (1950)", is a modern advert with today's actors; newsreel 236 contains 1971 material.

Rejected on purpose, do not add back: NPTEL Artificial Intelligence and Computer Networks (they say "transmission strictly prohibited" on screen), Hunterwali (1988), Azaad (that copy is the 1978 film), Nagarik (released 1977), restored copies of A Throw of Dice and Prem Sanyas, Kanoon (first reel missing), Parasakthi (120 of 188 minutes).

The site must stay free of ads and money: NPTEL's licence is non-commercial.

House rules: no em dashes in copy, Hinglish jokes, licence text in plain English, no fake viewer counts.
