# Following PlayHQ

**Rule prefix:** PHQ

## Intent

PlayHQ is where a netball competition's fixtures, ladders, line-ups and live scores already are, so Studio puts a game
on air without anyone typing it in: it finds tonight's game on the court, follows the scorer's tablet, and keeps going
when PlayHQ or the venue's internet doesn't. Studio is a guest of PlayHQ, so it reads only what it needs, as often as a
game needs, and never pretends a reading it doesn't have. When PlayHQ is wrong or behind, the operator can take over by
hand, and Studio never lets a late or made-up reading undo what the operator did.

## Rules

### PHQ-1 Studio starts with tonight's game on its court, and picks by game night
Studio follows a court and starts with the game on it, moves to the next game by itself when that game's scoring opens,
keeps a final on until it is finished, and says what it's doing when nothing is on the court. Scoreboard control picks
a game night, not a round, because divisions can be on different rounds the same night. A game picked by hand stays
picked when a new night starts. Next week's round before PlayHQ has its games shows the finals from the finals format,
or "teams to be decided".
- Decided: following a court and picking by date and time, 25 October 2026 (#251); game nights, 28 October 2026 (#334); a hand pick stays, 5 November 2026 (#531); finals before PlayHQ has them, 3 November 2026 (#492)
- Code: `games.ts`, `board.ts`, `server.ts`
- Tests: `test/journey-game-pick.test.mts`, `test/game-nights.test.mts`, `test/auto-select-hand-pick.test.mts`, `test/fixtures-tbd.test.mts`, `test/basics.test.mts`
- Guide: [Scoreboard control](../user-guide/index.html#s3-2)

### PHQ-2 Studio reads the live score on its own timer
The helper reads the followed game from PlayHQ on its own timer, so the board, the goal order and the game snapshot the
sequences' triggers read follow PlayHQ with no page open. The score and the scorer's clock and quarter follow PlayHQ's
live feed, and PlayHQ isn't asked about a game before its electronic scoring starts.
- Decided: architecture review decision D1, 24 October 2026 (#214); electronic scoring minutes, 13 October 2026 (#29)
- Code: `server.ts`, `playhq.ts`
- Tests: `test/helper-refresh.test.mts`, `test/follow-playhq.test.mts`, `test/teams-scoring.test.mts`, `test/health.test.mts`
- Guide: [PlayHQ](../user-guide/index.html#s6-1)

### PHQ-3 Being kind to PlayHQ
A game is read at the "Check PlayHQ every" setting (1 to 120 seconds) only while it's played, from 2 minutes before its start until 2 minutes after PlayHQ finishes it; every 30
seconds once its scoring opens before that; every 5 minutes otherwise. Fixtures and ladders are read every minute while
a game is on, every 5 minutes when none is, and afresh once when Refresh list asks. The same game asked for by several
graphics at once is one request to PlayHQ. The status board shows what talking to PlayHQ costs.
- Decided: every second at most, 25 October 2026 (#249); often only while a game is on, 13 November 2026 (#565); Refresh list once, 13 November 2026 (#578); cost line, 2 November 2026 (#462)
- Code: `playhq.ts::Being kind to PlayHQ`, `playhqnet.ts`
- Tests: `test/playhq-pace.test.mts::a game being played is read at Check PlayHQ every`, `test/playhq-pace.test.mts::with no game on, the fixtures and ladders are read every 5 minutes; Refresh list reads them afresh`, `test/playhq-outage.test.mts::the same game asked for by several graphics at once is one request to PlayHQ`, `test/playhqnet.test.mts`, `test/scoreboard.test.mts::settings with limits`
- Guide: [Data and bandwidth](../user-guide/index.html#s10-8)

### PHQ-4 When PlayHQ fails, graphics keep the last good reading and say why
Graphics keep the last good reading where there is one, marked stale with the reason, and every failure says what went
wrong in plain words: PlayHQ blocking a request, the internet down ("can't reach PlayHQ", never "fetch failed"), a
refused session (one new guest session and one retry, never a loop). Fixtures, up next and the game list keep showing
while PlayHQ is down. With no reading at all, a graphic shows no score rather than 0-0.
- Decided: 27 October 2026 (#292, #307, #310)
- Code: `playhq.ts`, `packages/playhq/src/transport.ts`
- Tests: `test/playhq-outage.test.mts::the ladder keeps showing the last good one while PlayHQ is down, marked stale with the reason`, `test/playhq-outage.test.mts::both the live feed and the game page failing gives no score rather than 0-0`, `test/playhq-outage.test.mts::a session that keeps being refused fails after one retry, not in a loop`
- Guide: [When something isn't right](../user-guide/index.html#s10-7)

### PHQ-5 A scorebench that isn't scoring live is told apart from PlayHQ failing
A scorebench off line doesn't make PlayHQ fail; it stops the score moving. Studio says so (the PlayHQ chip turns purple,
and the status board says why) from two signs: the live feed says the game isn't scored while it's under way, or nothing
new comes from the scorer for 4 minutes while its clock runs.
- Decided: 3 November 2026 (#490), after a scorebench's wifi dropped until quarter time that night
- Code: `board.ts`
- Tests: `test/playhq-not-live.test.mts`
- Guide: [When something isn't right](../user-guide/index.html#s10-7)

### PHQ-6 Catching up never invents goals or plays late celebrations
A scorebench back on line sends minutes of scoring at once. More than one goal or super shot for a team in one 5 second
check can't happen live, so it's a gap for both teams: no goals listed in a made-up order, and no super shot or moment
played for scoring that happened minutes ago. One super shot in a check is still a super shot. A quarter's score is kept
when PlayHQ catches up on that quarter.
- Decided: 3 November 2026 (#494, #496)
- Code: `board.ts`
- Tests: `test/playhq-catchup.test.mts`
- Guide: [When something isn't right](../user-guide/index.html#s10-7)

### PHQ-7 The operator's hand score is never undone by PlayHQ
Switching to Manual drops any PlayHQ reading still on its way, so it can't put PlayHQ's score over the one being scored
by hand. Going back to Follow PlayHQ keeps the hand score (and its goals) while PlayHQ is behind and its feed hasn't
changed; once PlayHQ catches up, or has anything new, the board follows it. The scorer's clock follows the Follow PlayHQ
or Manual switch.
- Decided: clock follows the switch, 13 October 2026 (#32); hand score kept, 3 November 2026 (#493); late reading dropped, 5 November 2026 (#529)
- Code: `board.ts`
- Tests: `test/follow-hold.test.mts`, `test/follow-playhq-late.test.mts::a PlayHQ reading that lands after switching to Manual leaves the hand score alone`
- Guide: [Switching to manual](../user-guide/index.html#s4-2)

### PHQ-8 The night's other games are followed in the background
While the scoreboard follows one court, Studio follows the night's other games being scored from PlayHQ's live feed, so
each gets a story of its own with nothing of it on air; picking one hands its goals to the scoreboard, and leaving it
hands them back. A failing read waits longer, and a switch on Scoreboard control turns it off.
- Decided: 9 November 2026 (#554)
- Code: `board.ts`
- Tests: `test/follow-others.test.mts`
- Guide: [Scoreboard control in detail](../user-guide/index.html#sr-12)

### PHQ-9 Line-ups follow the scoreboard's home and away, and are kept once a game is finished
The team lists, positions and lower thirds follow the scoreboard's home and away even when PlayHQ's game page lists the
teams the other way round, or files line-ups under the other team. Team lists are warmed up when a game is picked, fill
from the season squad when a line-up is incomplete, and a finished game's line-ups are kept in `game-cache.json` so a
restart doesn't read the season again. A game PlayHQ doesn't yet call finished is never kept there.
- Decided: home and away, 20 October 2026 (#99); warm up, 20 October 2026 (#120); squad fill, 13 October 2026 (#33)
- Code: `teams.ts`, `games.ts`
- Tests: `test/team-lists.test.mts`, `test/teamlist-warmup.test.mts`, `test/socials-team-counts.test.mts`, `test/api.test.mts`
- Guide: [During play](../user-guide/index.html#s5-3)

### PHQ-10 The shared PlayHQ client lives here and is published to npm
`@firstpass/playhq`, the PlayHQ client every FirstPass product uses, lives in `packages/playhq` in this repository.
Studio uses it from source; FirstPass HQ and Vantage install it from npm. A change bumps its version and adds a line to
its CHANGELOG, and the Publish packages workflow publishes any version npm doesn't have, with npm trusted publishing (no
token stored). Its built files are tested the way Studio loads them, with `require()` and with `import`.
- Decided: 13 November 2026 (#560, #561; FirstPassVisionVantage #29 removed its copy, its PKG-3)
- Code: `packages/playhq/src/index.ts`, `.github/workflows/publish-packages.yml`, `packages/playhq/CHANGELOG.md`
- Tests: `packages/playhq/test/api.test.ts`, `packages/playhq/test/transport.test.ts`, `packages/playhq/test/links.test.ts`, `packages/playhq/test/rules.test.ts`, `packages/playhq/test/keep.test.ts`, `packages/playhq/test-dist/require.test.cjs`, `packages/playhq/test-dist/import.test.mjs`
