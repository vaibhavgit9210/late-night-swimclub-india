# late-night-swimclub-india

Always-on archive TV with free Indian film and cartoons, in English and Hindi, after SPELUNKR's Late Nite Swimclub. Repo `vaibhavgit9210/late-night-swimclub-india`, live at https://vaibhavkumar.is-a.dev/late-night-swimclub-india/ (Pages from `gh-pages`: push BOTH `main` and `main:gh-pages`).

- `index.html`: the whole site. CSS, words in both languages, player, timetable, guide and pixel art, with the four fonts and the icons inlined. No build step, edit it directly.
- `lineup.js`: `TAPES` (what each film is and which files it is made of), `CHANNELS`, `BUMPS` (the cards between programmes). The format is explained at the top of the file.
- `tools/check.mjs`: timetable invariants, both languages complete, year rule; with `tapes` it also checks every file on archive.org and dsource.in. Run it after any lineup change.
- `tools/hindi-fonts.py`: makes the two Hindi pixel fonts and puts them into `index.html`. Only needed to change the letters themselves, they already hold all of Hindi.
- `icon.svg`, `og.png`, `docs/`: made from the page itself.

## Look and words (the owner's feedback, 23 Dec 2026)

Version 1 had a pixel art stepwell behind a wooden TV, a knob panel and a button called DUBKI. The verdict: the background is noisy, nobody understands DUBKI, make the site easy. Version 2 fixed that but also moved the words to the smooth system font. The verdict: "font are too crisp i was happy with the 8bit quality". So:

- Plain flat background, nothing decorative behind or beside the picture. Pixel art only as small channel icons, button signs and the logo.
- **All lettering is pixel type, in both languages.** See Lettering.
- Every button says what it does in plain words, in both languages. The random channel is **Surprise me / कुछ भी चला दो**.
- Short everyday words. Hindi must not guess the viewer's gender.
- Anything new needs an English and a Hindi text: `W` and `HOW` in `index.html`, `th`/`dh`/`byh` on a tape, `hi`/`hiTag` on a channel, `hi` on a card. `tools/check.mjs` fails if one is missing.
- The footer says "Inspired by SPELUNKR's Late Nite Swimclub" in both languages. The owner asked for it, keep it.

## Lettering

- `--big` is Jersey with NiteBig for Hindi: headings, buttons, channel names, numbers. Sizes `--b1` 18.667px, `--b2` 28px, `--b3` 37.333px.
- `--txt` is Handjet with NiteText for Hindi: everything else, at 17px or 25.5px.
- At those sizes one font pixel is 1, 1.5 or 2 screen pixels. Any other size smears, so do not invent one. Text over the picture grows in the same steps, with `round()`.
- On the Hindi page the Hindi font comes first in the stack, so that spaces and line heights are its own. NiteText has one weight: bold words inside Hindi text switch to `--big`.
- The English fonts were cut down to ASCII plus `· × é ₹ ‘ ’ “ ” … −`. Any other character falls back to a smooth font and stands out.
- Button signs are `SIGN` in `index.html`: nine rows of nine, in the colour of the text beside them.
- Khand, the source of NiteBig, draws `ब्ज़` as a blob. Write सब्जी, without the dot.

## Timetable

Pure function of the clock from `EPOCH` (21 Dec 2026, midnight India). Channel `i`, round `n`: every tape once, shuffled with a seeded generator, and nothing returns until 60% of the others have been on. Shorts go before films. `BUMP` = 24 s card between programmes. **Any change to a channel's tapes, trims or order, or to the order of the channels, moves the schedule.** Harmless, but people mid-film get cut off.

**Year rule:** a tape with a year is on air only if `y < this year - 60` (Indian time) or it has `cc`. So list next year's films early and they join by themselves on 1 January (Guide, 1966, joins on 1 Jan 2027). The years in "How it works" follow the same sum.

## Player

Two `<video>` elements, `act` on screen and `idle` loading the next reel. `mode` is one of off, tune, play, pause, rest, stuck. `lag` is how far behind the station clock the viewer is. The important functions are `show()` (put on whatever goes out at now - lag), `next()` (reel or programme finished), `rest()` (the card), `snag()` (three tries, then the "not loading" card).

- After a slow load the seek point is moved forward to where the channel has got to, so people stay together.
- At the end of a programme a viewer less than 90 s late is pulled back to live during the card.
- The "Turn on the TV" button is what gives browsers the tap they need before playing sound. If one still refuses, it plays muted with a "Turn on the sound" button.
- `mute:1` tapes play a tanpura made with WebAudio, because the silent films have no sound or a soundtrack of unknown origin.
- `fill` squeezes copies that were stretched wide, `zoom` enlarges copies with black borders. Both use a 4:3 box (`video.box`) so full screen stays right.
- Full screen is `#set` (picture and buttons together), so the buttons appear over the film when the mouse moves.

Language: `?lang=en|hi`, then the saved choice, then the browser's language, else English.

Test hooks: `?at=2026-12-24T22:00` starts the station clock there (`?at=2027-01-01T00:00+05:30` shows the new year films). `?shot=off|tune|rest|stuck|guide|about` draws that state at a fixed time with no network, for screenshots.

## What may go on air

1. First released in India at least 61 calendar years ago (the page does the sum), or openly licensed by the owner. Foreign cartoons must also be out of copyright in the United States.
2. No streaming rips, no modern restorations with new music, no tape that itself forbids transmission.
3. No copy recorded off TV with a channel's logo on it (broadcasters have their own 25 year right, section 37). Marks of old DVD companies are fine, and so is the small coloured फ़ि on government films: it looks like the Films Division's own logo.
4. **Look at frames from the middle before adding anything.** archive.org titles lie: `dli.MoI.films.001186`, "Yoga for Health (1950)", is a modern advert with today's actors; newsreel 236 contains 1971 material. Old DVD copies often hide adverts inside the first or last file: trim with `[name, in, out]`.

Rejected on purpose, do not add back: NPTEL Artificial Intelligence and Computer Networks (they say "transmission strictly prohibited" on screen), Hunterwali (1988), Azaad (that copy is the 1978 film), Nagarik (released 1977), restored copies of A Throw of Dice and Prem Sanyas, Kanoon (first reel missing), Parasakthi (120 of 188 minutes). Cartoons: Little Nemo 1911 and several others for racial caricature; Betty Boop's Snow White, Rudolph and Boo Bop because I could not confirm they are free; anything modern such as Motu Patlu or Doraemon is owned and stays out.

The site must stay free of ads and money: the NPTEL and D'source licences are non-commercial. D'source files are linked straight from dsource.in (no hotlink block, supports seeking).

House rules: no em dashes in copy, licence text in plain English, no fake viewer counts.
