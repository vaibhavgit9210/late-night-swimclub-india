# Late Night Swimclub India

Nine always-on TV channels of free Indian film. There is nothing to pick. You switch the TV on, something is already playing, and everybody else who is awake sees the same scene.

**Live: https://vaibhavkumar.is-a.dev/late-night-swimclub-india/**

![A teak TV set with its shutters closed, floating over a stepwell at night, next to the list of nine channels](og.png)

| CH | Channel | What is on |
|---|---|---|
| 1 | Late Night Swimclub | The strangest things in the cupboard: hell with a union, an invisible Kishore Kumar, a taxi with feelings |
| 2 | Bhoot Bangla | Havelis, candles, women in white saris |
| 3 | Dishoom | Dara Singh vs everything |
| 4 | Bombay After Dark | Taxis, cabaret, Dev Anand in trouble |
| 5 | Dadaji Talkies | Silent gods and the first talkies, 1913 to 1939 |
| 6 | Sarkari TV | Films Division newsreels, cartoons and advice |
| 7 | Jadoo | Flying gods and trick photography |
| 8 | Parallel | Ghatak, Ray and other reasons to cry |
| 9 | Kal Exam Hai | Real IIT and IISc lectures from NPTEL |

145 tapes, about 181 hours, in Hindi, Bengali, Telugu, Tamil, Marathi, Punjabi and English.

![The guide: all nine channels on a timeline](docs/guide.png)

## How it works

- No server and no build step. `index.html` is the whole site. `lineup.js` is the list of tapes.
- The timetable is worked out from the clock, so every visitor gets the same answer without asking anybody. Each channel plays all its tapes once per round, in a new order each time, with a 24 second card in between.
- Nothing is hosted here. Every tape streams from the [Internet Archive](https://archive.org), starting at the minute the channel has reached. Old tapes on a free library can take 5 to 60 seconds to start.
- You can pause, go back 15 seconds, start the film from the beginning, or open anything from the last three hours in the guide. LIVE brings you back to everyone else.

## Why it is free

- Films: Indian copyright lasts 60 years from the January after release ([Copyright Act 1957](https://copyright.gov.in/Documents/CopyrightRules1957.pdf), section 26). Everything here was released in India by 1965.
- Films Division: the same 60 years, as government work (section 28).
- NPTEL lectures: CC BY-NC-SA. The site has no ads and makes no money, which that licence needs.

Other countries count differently, and a song or a story inside a film can have its own, longer rights. If a tape is yours and should not be here, [open an issue](https://github.com/vaibhavgit9210/late-night-swimclub-india/issues) and it goes off air.

## Change what airs

Edit `lineup.js`, then run `node tools/check.mjs tapes`. It tests the timetable and asks archive.org whether every file is still there.

Before adding a tape:

1. It was first released in India at least 61 calendar years ago, or its owner put an open licence on it.
2. It is not a streaming rip and not a new restoration.
3. Somebody has watched pieces of it. Titles on the archive can be wrong: "Yoga for Health (1950)" turned out to be a modern advert.

## Keys

1 to 9 channel, up and down to surf, left and right 15 seconds, space pause, D dubki (random channel), G guide, F full screen, M mute, L live, S from the start, backspace last channel.

## Credits

The idea of an always-on archive TV is [SPELUNKR's Late Nite Swimclub](https://spelunkr.tv/late-nite-swimclub). This one is written from scratch: code, pixel art, copy. Fonts: Jersey 10, Handjet and Khand, all SIL OFL (`licenses/`).
