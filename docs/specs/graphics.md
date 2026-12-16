# The graphics

**Rule prefix:** GFX

## Intent

The graphics are what viewers see, so every one of them must open and draw correctly on stream night, in any of the
competition's fonts and colours, at HD or 4K, keyed on a colour or over a picture, without the operator nursing it.
They are web pages Studio serves, listed once, so nothing is forgotten when a page is added or renamed.

## Rules

### GFX-1 One list of graphics, and every page opens without an error
Every graphics page is in one list (`public/pages.ts`), and the Output page, the Devices tab's links and the examples
read that list rather than keeping their own. Every page in `public/` opens in a real browser without a script error, a
console error or a failed request, and every script the pages load parses. Nothing a page asks for leaves the computer.
- Decided: architecture review decision D7, 24 October 2026 (#218); every page in a browser, 21 October 2026 (#144)
- Code: `public/pages.ts`, `public/pageoptions.ts`, `public/graphiclinks.ts`
- Tests: `test/pages-registry.test.mts`, `test/pages.test.mts`, `test/page-scripts.test.mts`, `test/api.test.mts`
- Guide: [Automatic layers](../user-guide/index.html#s3-5)

### GFX-2 Graphics on air reload only when the pages or the setup change
Every page reloads itself when Studio's page version changes, the output on air included. It changes when the pages or
the competition's setup change, and never for files Studio saves as the night goes on (a sequence saved, the athlete
register growing as line-ups are read).
- Decided: 27 October 2026 (#294)
- Code: `public/autoreload.ts`
- Tests: `test/page-reload.test.mts`

### GFX-3 Graphics fit between the title and the scoreboard, where their options say
Graphics and animations sit in the space between the title and the scoreboard. Last 10 goals goes where its up-and-down
and across options say, in either layout; the countdown has a mini size and nine positions, 100 pixels in from the
frame's edges; branding logos sit 100 pixels in from the edges.
- Decided: 19 October 2026 (#88, #89); Matt, 3 and 4 November 2026 (#503, #505, #502)
- Code: `public/fit.ts`, `public/goals.ts`, `public/countdown.ts`
- Tests: `test/goals-position.test.mts`, `test/countdown-mini.test.mts`
- Guide: [During play](../user-guide/index.html#s5-3)

### GFX-4 Any font measures like Montserrat
A font other than Montserrat (one on the Mac, or added as files) is measured and sized so its capitals match
Montserrat's and sit in a line box as tall as Montserrat's, centred the same way, with the setup's Text size on top. A
font file that unpacks to gigabytes is refused rather than freezing the graphics.
- Decided: 22 October 2026 (#178, #200); the size limit, 27 October 2026 (#318)
- Code: `fonts.ts`
- Tests: `test/fonts.test.mts`
- Guide: [Colours and font](../user-guide/index.html#s6-6)

### GFX-5 Graphics are sharp at 4K
A graphic opened bigger than 1920 x 1080 zooms by the whole number of times the frame fits, so it's laid out again sharp
rather than stretched; at 1920 x 1080 nothing changes. A 4K output draws the scene at twice the density instead, and the
canvases are sized for every real pixel.
- Decided: Matt, 30 October 2026 (#388, the 4K plan in `docs/4k-output-plan-2026-10-27.html`)
- Code: `public/zoom.ts`
- Tests: `test/page-zoom.test.mts`
- Guide: [Video output](../user-guide/index.html#s3-9)

### GFX-6 The chroma output's graphics are chroma key safe
For the chroma output every graphic goes out with nothing half see-through, so a key on a colour cuts it cleanly. It is
on by default with Chroma picked, only overrides how pages draw, and never changes a saved setting.
- Decided: 23 October 2026 (#203)
- Code: `public/chroma.ts`
- Tests: `test/chroma.test.mts`
- Guide: [Video output](../user-guide/index.html#s3-9)

### GFX-7 Finals formats play through to a champion
Each division has a finals format. Every format holds together, plays through to a champion, and works out its games
from PlayHQ's finals fixtures or the winners entered on Scoreboard control; every team plays on grand final day.
- Decided: 14 October 2026 (#43); grand final day, 19 October 2026 (#61)
- Code: `finals.ts`
- Tests: `test/finals.test.mts`
- Guide: [Finals](../user-guide/index.html#s6-4)

### GFX-8 The commentary desk has pages of its own
Commentator stats is a full-screen page for the commentary desk that keeps itself up to date, with wide team lists so
names aren't cut short; the fixture board shows the whole night with live scores, the streamed court and each
commentator's headshot "On the mic" where there's room.
- Decided: 28 October 2026 (#333); wider team lists, Matt, 1 November 2026 (#456); fixture board, 29 October and 1 November 2026 (#360, #445)
- Code: `public/commentatorstats.ts`, `public/fixtureboard.ts`
- Tests: `test/commentatorstats.test.mts`, `test/fixtureboard-photos.test.mts`
- Guide: [The Production Planner](../user-guide/index.html#s3-11)

### GFX-9 Position match ups say when the line-ups aren't there yet
Before the line-ups arrive, the position match ups say live scoring isn't active and start by themselves once it is.
- Decided: 20 October 2026 (#107)
- Code: `public/lineupwait.ts`
- Tests: `test/lineupwait.test.mts`
- Guide: [Before the game](../user-guide/index.html#s5-2)

### GFX-10 A preview shows the page at half size
The Output page's PVW button and the Devices tab's Preview buttons open the page in a 960 x 540 window, laid out at
1920 x 1080 and scaled to half.
- Decided: 22 October 2026 (#175)
- Code: `public/pvw.ts`
- Tests: `test/pvw.test.mts`
- Guide: [The Output page](../user-guide/index.html#s3-3)

### GFX-11 PIVT Media's logo is purple and suits the picture behind it
PIVT Media's logo is its vivid royal purple (#8B5CF6) mark and MEDIA with PIVT beside them: white PIVT over a dark
picture (`public/studio/pivt.svg`) and black PIVT over a light one (`public/studio/pivt-light.svg`). The branding logos,
the break ad and the social pictures each show the one that matches the FirstPass Studio logo they show beside it, and
the ad's streaks and burst are in PIVT's purple. FirstPass's own gold stays #F1C40F.
- Decided: Matt, 16 December 2026 (PIVT Media's mark in vivid royal purple #8B5CF6; FirstPass gold kept at #F1C40F)
- Superseded: Matt, 16 December 2026 (new PIVT Media logo, orange changed to gold #E09F00)
- Code: `public/ad.ts`, `public/branding.ts`, `public/social.ts`, `public/ad.html`
- Tests: `test/pivt-logo.test.mts`
- Guide: [Always on](../user-guide/index.html#s5-1)
