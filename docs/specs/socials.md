# Socials: pictures, captions and posting

**Rule prefix:** SOC

## Intent

After a night, a club wants pictures for Instagram and Facebook without a designer: results, ladders, top shooters, the
game's story, who's on the mic next week. The Socials tab makes them from what Studio already knows, in the
competition's look, and can write the caption and post them. Every number on a picture must be true for every game, and
nothing on a picture or in a caption may make a player look bad.

## Rules

### SOC-1 A night's pictures are made from what Studio already has, and one that can't be made is skipped
The Socials tab lists the season's game nights and makes one night's pictures from the fixture Studio already has
(every court): results, ladders, top shooters, the Production Planner's court and commentators, the sponsor strip, in a
template and colour set picked per competition (favourites starred, picture sets to list only some). Select all ticks
every picture the night can make; a picture that can't be made is skipped and the rest still save. Saving needs the Mac
app, and on a phone the pictures are handed to the phone to add to Photos.
- Decided: 29 October 2026 (#359, #361, #362, #363, #375); favourites, 30 October 2026 (#399); picture sets, 4 November 2026 (#517); skipping, 4 November 2026 (#526); phone, 8 November 2026 (#537, #538); carousel, 4 November 2026 (#522)
- Code: `socials.ts`, `public/socials.ts`, `public/social.ts`, `desktop/socials.ts`
- Tests: `test/socials.test.mts`, `test/socials-select.test.mts`, `test/socials-favourites.test.mts`, `test/socials-picture-sets.test.mts`, `test/socials-enlarge.test.mts`, `test/socials-carousel.test.mts`, `test/socials-phone.test.mts`, `test/app.test.mts`
- Guide: [Socials](../user-guide/index.html#s3-12)

### SOC-2 A picture fills its frame, keeps its words whole, and keeps a Story clear of Instagram
A picture grows into spare room without a name running out of its row, its title stays on one line at every size, team
names stay on one line, no text is too small to read, and a Story keeps its words and marks out of the top and bottom
200 pixels where Instagram draws its own bar and reply box.
- Decided: 29 and 30 October 2026 (#382, #386, #391, #393)
- Code: `public/social.ts`, `public/social-templates.css`
- Tests: `test/socials-fill.test.mts`, `test/socials-title.test.mts`, `test/socials-polaroid.test.mts`

### SOC-3 Totals come from PlayHQ's team counts, and night-wide numbers need every game whole
Team and night totals come from PlayHQ's own team counts, not the players added up, since PlayHQ can give a goal to a
team without naming the shooter and private players are left out of the line-ups. A number across the night (lead
changes, goals in a row, runs of 5) is shown only when Studio has every finished game's whole story, so no game is left
out of it.
- Decided: team counts, 4 November 2026 (#527); every game, Matt, 5 November 2026 (#557: "night totals must work for every game")
- Code: `socials.ts`, `socialstats.ts`
- Tests: `test/socials-team-counts.test.mts::Night in numbers and Game stats count the super shots PlayHQ gave a team without a shooter`, `test/socials-night-order.test.mts`, `test/socials-night.test.mts`, `test/socials-story.test.mts`, `test/socials-gamestats.test.mts`
- Guide: [Socials in detail](../user-guide/index.html#sr-13)

### SOC-4 Pictures worked out from the season
Results (Sharpshooter, Super shot leaders, On fire, Night in numbers and more), Upcoming (Form guide, Round preview, Byes,
Milestones, Finals race, Countdown, Season draw), Finals (Finals bound, the draw, Champions), Round in review with ladder
movers, hand picks and spotlights, and a Commentary team picture per called game are worked out from the season.
- Decided: 31 October 2026 (#424, #425); 4 November 2026 (#515, #516, #518, #519, #524); Commentary team, 29 and 30 October 2026 (#367, #403)
- Code: `socialstats.ts`, `socials.ts`
- Tests: `test/socials-results.test.mts`, `test/socials-upcoming.test.mts`, `test/socials-finals.test.mts`, `test/socials-review.test.mts`, `test/socials-handpicks.test.mts`, `test/socials-commentators.test.mts`
- Guide: [Socials in detail](../user-guide/index.html#sr-13)

### SOC-5 AI captions follow fixed rules, on this Mac's keys, at a known price
A caption is written by Claude, ChatGPT or Gemini from the picture's facts, with rules every provider gets and no club
can change: use only the facts given and never invent; celebrate players and teams and never mention a negative
statistic; speak of the losing team with respect; Australian English. The club adds its own writing guide and can see
and change what the AI is asked. Keys are checked, kept in the Mac's Keychain and never shown again; the Captions settings
answer this Mac only. Each caption's cost comes from `captionprices.json` (kept current by the Caption prices workflow), a model
whose price isn't known gets an amber warning, and the month's spend is shown. No test calls a real AI.
- Decided: 13 November 2026 (#573, #581); the club's guide, 14 November 2026 (#595); a weekly price list, 13 November 2026 (#573)
- Code: `captions.ts::const RULES`, `captionprices.json`, `.github/workflows/caption-prices.yml`
- Tests: `test/captions.test.mts::the Captions settings and keys answer this Mac only; a caption may be asked for by an allowed device`, `test/captions.test.mts::the price list has the default models, and a price for every model in it`, `test/socials-captions.test.mts`
- Guide: [Captions](../user-guide/index.html#s3-12-captions)

### SOC-6 Posting to Facebook and Instagram never happens by surprise
The competition's Facebook Page token is checked and kept in the Mac's Keychain, showing only its last four
characters, on this Mac only. A picture
posts now to both, a carousel can be held for later (Facebook holds it, Studio posts Instagram's part at its time), and
Story-sized pictures post as Stories. A held post whose time passed while Studio was closed is Missed and never posted
late on its own: Post now sends it. A post must fit what each service takes, including Instagram's daily limit.
- Decided: 14 November 2026 (#588, #592)
- Code: `posting.ts`
- Tests: `test/posting.test.mts::a held post whose time passed with Studio closed is Missed, never posted late on its own; Post now sends it`, `test/posting.test.mts::a post must fit what Facebook and Instagram take`, `test/socials-posting.test.mts`
- Guide: [Posting to Facebook and Instagram](../user-guide/index.html#s3-12-posting)
