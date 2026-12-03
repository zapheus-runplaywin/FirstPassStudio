# Recordings, practice games and 4K replay

**Rule prefix:** REC

## Intent

Every game Studio puts on air is recorded as what happened (what PlayHQ said, each scoreboard action and what went to
air), not as video, so the night can be practised, demonstrated, replayed over a 4K video of the game, and turned into
markers for a video editor. A recording holds nothing private, and nothing played back is ever mistaken for a live night.

## Rules

### REC-1 Every PlayHQ game on air is recorded, then tidied after 60 days
Each PlayHQ game on air is one file in Recordings, from when it's due on the scoreboard to a set time after full time
(10 minutes unless another is set, 0 to 60). It holds what PlayHQ said, each scoreboard action and what went to air (the
scene, the board, a graphic's reads), only when it changed, starting with the last of each already known; never a
Studio page's reads or a private answer. Each line is a gzip member of its own, so a file reads up to its last write.
Going off air ends it. A recording with no game, or older than 60 days, is tidied away, and recording can be turned off.
The night's other games followed in the background get recordings of their own.
- Decided: 30 October 2026 (#390, #411; plan `docs/game-recording-replay-plan-2026-10-29.md`, #387); other games, 9 November 2026 (#555)
- Code: `recorder.ts::const KEEP_DAYS = 60`
- Tests: `test/recorder.test.mts::the recorder keeps only changes, starts with what it already knows, and tidies away what has no game or is old`, `test/recorder.test.mts::a recording follows its game: due before the start, stopped after full time or by the next game`, `test/recorder.test.mts::each game followed in the background gets a recording of its own`
- Guide: [Recordings](../user-guide/index.html#s3-13)

### REC-2 A practice game plays a recording as if it were live, and is never a night
A practice game plays a recording back as if live: PlayHQ isn't asked anything, the recording answers with its times
moved to now, the scoreboard follows it, game-timed sequences run, pausing stops its clock, and stopping puts the
scoreboard back as it was. A demo plays a recording as one of another competition's games, with athletes changed by
hand. Nothing a practice or demo does is recorded as a night.
- Decided: 30 October 2026 (#392, #394, #397); line-ups, 4 November 2026 (#510); sequences, 4 November 2026 (#512)
- Code: `practice.ts`
- Tests: `test/practice.test.mts`
- Guide: [Redo a night's production](../user-guide/index.html#s3-13-redo)

### REC-3 A 4K replay puts the night back as it went to air, and leaves the live setup alone
A replay puts a recorded night's on-air layer back on the pages exactly as it went to air (the scene, the scoreboard and
a graphic's reads from the recording), following a HyperDeck's timecode or the timecode coming into the UltraStudio. The
live scene and scoreboard are left as they were and can't be changed while it runs, and Stop puts them back. Studio only
reads from a HyperDeck. The strip under every page's tab bar says when a practice game or a replay runs.
- Decided: 30 October 2026 (#398, #400, #402); the strip, review finding 9, 30 October 2026 (#421)
- Code: `replay.ts`, `hyperdeck.ts`, `sditimecode.ts`, `public/studiobar.ts`
- Tests: `test/replay.test.mts::a replay puts the recorded night on the pages, leaves the live setup alone and stops cleanly`, `test/playback-strip.test.mts`
- Guide: [Put 4K graphics on a recorded game](../user-guide/index.html#s3-13-4k)

### REC-4 Mark moment is off until turned on
The Mark moment key lets the producer mark a moment in the game being recorded, noting the quarter and the clock; it is
off until turned on, and a mark is somewhere a replay can jump to.
- Decided: Matt, 17 November 2026 (Companion review: optional, off by default, the same format as Vantage's moments); built 18 November 2026 (#598)
- Code: `recorder.ts`
- Tests: `test/recorder.test.mts::the Mark moment key is off until turned on, then notes the quarter and the clock in the game being recorded`, `test/replay.test.mts::a mark the producer made is in the jump list by its quarter and clock, in order with what went on air`
- Guide: [Markers for a video editor](../user-guide/index.html#s3-13-markers)

### REC-5 Video markers: what went to air for anyone, FirstPass stats only by the FirstPass route
A recorded game becomes a file that marks its moments in a video editor, lined up by the video's first timecode (with
the replay's sync) or by how far into it the first quarter starts. What went to air (quarters, goals, the producer's
marks) is for anyone who may read recordings; the game's FirstPass stats come only from the FirstPass route, naming only
the athletes HQ says may be named and leaving out a substitution's detail (Vantage's EVT-12).
- Decided: Matt, 22 November 2026 (#600)
- Code: `videomarkers.ts`
- Tests: `test/videomarkers.test.mts::FirstPass stats name only the athletes HQ allows, and leave out a substitution detail`, `test/videomarkers.test.mts::the FirstPass markers route is a FirstPass route: refused from the venue network like the rest`, `test/videomarkers.test.mts`
- Guide: [Markers for a video editor](../user-guide/index.html#s3-13-markers)
