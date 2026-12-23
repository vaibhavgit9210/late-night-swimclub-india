# Late Night Swimclub India

Old Indian films and cartoons, always on, like a real TV. Switch it on and something is already playing, and everybody else who is awake sees the same scene. In English or Hindi.

**Live: https://vaibhavkumar.is-a.dev/late-night-swimclub-india/**

![The name of the site next to its sixteen channels](og.png)

| | Channel | Hindi name | What is on |
|---|---|---|---|
| 1 | Golden Hits | सदाबहार हिट | Raj Kapoor, Dev Anand, Shammi Kapoor and the songs your parents still hum |
| 2 | Great Classics | यादगार फ़िल्में | Awaara, Pyaasa, Mother India, Mughal-e-Azam |
| 3 | World Cartoons | विदेशी कार्टून | Popeye, Superman, Bugs Bunny, Betty Boop, Big Buck Bunny |
| 4 | Indian Cartoons | भारतीय कार्टून | Government cartoons of the 1960s, and new ones by design students |
| 5 | Odd and Funny | अजब ग़ज़ब | Ghosts on strike, an invisible singer, a taxi with moods |
| 6 | Ghost Stories | भूत बंगला | Old mansions, candles, women in white saris |
| 7 | Action | ढिशूम | Dara Singh against everybody |
| 8 | Crime Stories | क्राइम और सस्पेंस | Detectives, gamblers, cabaret |
| 9 | Magic and Gods | जादू और देवता | Flying gods and tricks done without a computer |
| 10 | Art Cinema | कला फ़िल्में | Satyajit Ray, Ritwik Ghatak, student films |
| 11 | First Films | सबसे पुरानी फ़िल्में | Silent films and the first talkies, 1913 to 1939 |
| 12 | Telugu Classics | तेलुगु क्लासिक | Kings, saints and songs |
| 13 | Bengali Romance | बंगाली रोमांस | Uttam Kumar, Suchitra Sen |
| 14 | Government TV | सरकारी टीवी | Films Division newsreels and advice, 1942 to 1965 |
| 15 | Handmade | हाथ का हुनर | People making drums, saris, boats and gods by hand |
| 16 | Lectures | पढ़ाई | Real IIT and IISc classes from NPTEL |

369 films, cartoons, newsreels and lectures, about 357 hours.

![The TV with a cartoon playing, the channel list beside it and the schedule below](docs/tv.jpg)

## How it works

- No server and no build step. `index.html` is the whole site. `lineup.js` is the list of what is on.
- The timetable is worked out from the clock, so every visitor gets the same answer without asking anybody. Each channel plays everything it has once per round, in a new order each time, with a 24 second card in between.
- Nothing is hosted here. Every film streams from the [Internet Archive](https://archive.org) or from [D'source](https://dsource.in) at IIT Bombay, starting at the minute the channel has reached. Old films on a free library can take 5 to 60 seconds to start.
- You can pause, go back, start the film from the beginning, or open anything from the last three hours in the TV guide. Live brings you back to everybody else.
- Cannot decide? Surprise me picks a channel.

![The TV guide: every channel on a timeline](docs/guide.png)

## Why it is free

- **Indian films:** copyright lasts 60 years from the January after release ([Copyright Act 1957](https://copyright.gov.in/Documents/CopyrightRules1957.pdf), section 26). In 2026 that means everything released in India by 1965. The page works this out from the date, so films of the next year join by themselves every 1 January.
- **Films Division:** the same 60 years, as government work (section 28).
- **Old world cartoons:** past the same 60 years, and out of copyright in the United States, where they were made.
- **Big Buck Bunny, Sintel and the other new world cartoons:** © Blender Foundation, [studio.blender.org](https://studio.blender.org/films/), shared under [CC BY](https://creativecommons.org/licenses/by/4.0/).
- **Student cartoons and craft films:** from [D'source](https://dsource.in), made at IDC, IIT Bombay and NID Bengaluru, under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
- **Lectures:** [NPTEL](https://nptel.ac.in), CC BY-NC-SA. These last two need the site to make no money. It has no ads and never will.

Other countries count differently, and a song or a story inside a film can have its own, longer rights. If something is yours and should not be here, [open an issue](https://github.com/vaibhavgit9210/late-night-swimclub-india/issues) and it goes off air.

## Change what is on

Edit `lineup.js`, then run `node tools/check.mjs tapes`. It tests the timetable and both languages, and asks archive.org and dsource.in whether every file is still there.

Before adding anything:

1. It was first released in India at least 61 calendar years ago, or its owner put an open licence on it.
2. It is not a streaming rip, not a new restoration, and not recorded off a TV channel.
3. Somebody has looked at pieces of it. Titles on the archive can be wrong: "Yoga for Health (1950)" turned out to be a modern advert.

## Keys

1 to 16 channel, up and down for the next one, left and right 15 seconds, space pause, R surprise me, G TV guide, F full screen, M sound, L live, S start over, backspace last channel.

## Credits

The idea of an always-on archive TV is [SPELUNKR's Late Nite Swimclub](https://spelunkr.tv/late-nite-swimclub). This one is written from scratch: code, pixel art, words.

The English lettering is Jersey 10 and Handjet. The two Hindi pixel fonts were made for this site out of Khand and Mukta, with `tools/hindi-fonts.py`. All of them are under the SIL Open Font License (`licenses/`).
