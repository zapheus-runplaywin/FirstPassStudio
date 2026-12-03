# Sponsors and live viewers

**Rule prefix:** SPN

## Intent

Sponsorship pays for the stream, so a sponsor must get what they paid for and the club must be able to prove it. The
design (`docs/sponsorship.html`, with Matt's answers folded in, #181 and #182) puts each sponsor on the graphics at a
tier, plays their ads in sequences, says who a moment is "brought to you by", and counts what each sponsor got on
screen, on air, with the viewers watching.

## Rules

### SPN-1 Sponsors are kept once and shown at a tier in each competition
A sponsor is kept once and shown on competitions at a tier in each, with the competition's own tier names; an empty
tier's spots pull up, pull down or show the vacancy card. Logos and QR codes go with the sponsor, and competition
templates carry their sponsors.
- Decided: 22 October 2026 (#184, #188, #191)
- Code: `sponsors.ts`
- Tests: `test/sponsors.test.mts`
- Guide: [Tiers](../user-guide/index.html#s7-1)

### SPN-2 Sponsor spots sit on the existing graphics, and can be left off
The naming rights sponsor is on the scoreboard, title and countdown; the next sponsor in rotation is in the stat card
footers and the ticker; and the sponsor strip is on the end of night card. Each can be left off by a link option.
- Decided: 22 October 2026 (#187)
- Code: `public/sponsorspot.ts`
- Tests: `test/sponsor-spots.test.mts`
- Guide: [Spots and moments](../user-guide/index.html#s7-3)

### SPN-3 Ads play in turn, and moments name who brought them
An ads step plays the next ads in the sponsors' rotation, each as long as it is, with the house ad filling in when no
sponsor has one; an ad can be played by hand. The super shot, hot streak and game moment animations say who they're
"brought to you by": the moment's owner, or the Elite sponsors taking turns.
- Decided: 22 October 2026 (#192, #194)
- Code: `sponsors.ts`, `sequences.ts`, `scene.ts`
- Tests: `test/sponsor-ads.test.mts`, `test/sponsor-moments.test.mts`
- Guide: [Spots and moments](../user-guide/index.html#s7-3)

### SPN-4 Proof of play counts only what was on air
The report adds up which sponsor each graphic was given and how long it was on screen in the scene, on air, with the QR
time and the ad plays; overlapping places count once, nights run to 4 am, and a bad request can't break a night's
report. What's on an output counts only while it's sending and, for an output other than Output 1, only with Counts for
sponsors ticked; an ad on an output that doesn't count doesn't take a sponsor's turn.
- Decided: 22 October 2026 (#193); outputs, 26 October 2026 (#265, #272, #274); bad requests, 27 October 2026 (#316)
- Code: `exposure.ts`
- Tests: `test/sponsor-exposure.test.mts::a sponsor counts while its graphic is on in the scene, on air; overlapping places count once`, `test/outputs-sponsors.test.mts`, `test/outputs-off.test.mts`
- Guide: [Proof of play](../user-guide/index.html#s7-4)

### SPN-5 Live viewers are read from the streams and turned into viewer-minutes
A competition's streams on YouTube and Facebook are read, added up, recorded while on air, shown on the viewers graphic
(how many are watching and tonight's peak), and turned into viewer-minutes in the sponsor report.
- Decided: 22 October 2026 (#195, #198)
- Code: `viewers.ts`
- Tests: `test/viewers.test.mts`
- Guide: [Live viewers](../user-guide/index.html#s6-8)
