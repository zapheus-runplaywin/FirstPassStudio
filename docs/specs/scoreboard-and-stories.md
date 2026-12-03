# The scoreboard and game stories

**Rule prefix:** BOARD

## Intent

The scoreboard is the one source of truth for the game on air: every graphic, sequence trigger and stat reads it. It
must be right under pressure (a nervous operator, a keyboard, a crash) and it must remember: each streamed game keeps
its story (every goal in order, the runs, the moments) so the stats after the game and the Socials pictures tell the
whole game, even when one Mac missed part of it and another Mac saw it.

## Rules

### BOARD-1 One scoreboard per Studio, scored by hand when needed
Each Studio has one scoreboard. By hand it scores +1, +2, -1 and -2, never below zero, sets and resets; a +2 press plays
the super shot and the goals go into the goal order. Quarters move on to extra time after the fourth and back; the
clock starts, stops, sets, adjusts and resets. The same actions are Stream Deck links, and an unknown link answers 404
and changes nothing. None of it needs a PlayHQ game.
- Decided: one scoreboard, 19 October 2026 (#79); super shot by itself, 14 October 2026 (#35)
- Code: `board.ts`, `server.ts`
- Tests: `test/scoreboard.test.mts::scoring by hand: +1, +2, -1, -2, never below zero, set and reset`, `test/scoreboard.test.mts::Stream Deck: unknown links answer 404 and change nothing`, `test/control-panel.test.mts`
- Guide: [The score](../user-guide/index.html#s4-3)

### BOARD-2 Keyboard scoring answers a plain key press only
On Scoreboard control, A and Z score home, K and M away, Shift makes it 2, and Space runs the clock. A key with ⌘, ⌥ or
⌃ held changes nothing, typing in a field changes nothing, and Space on a focused button presses that button instead.
- Decided: 30 October 2026 (#412)
- Code: `public/control.ts`
- Tests: `test/control-hotkeys.test.mts`
- Guide: [Keyboard](../user-guide/index.html#s11-1)

### BOARD-3 The score and clock survive a crash, a restart and going off air
The score, the clock and the lasting settings are kept over a restart; after a crash the scoreboard comes back with its
latest score and clock, and the last change before going off air or quitting is never lost.
- Decided: 29 October 2026 (#371); off air, 30 October and 2 November 2026 (#401, #467); how it is kept, 4 November 2026 (#508, `docs/ARCHITECTURE.md`)
- Code: `board.ts`, `savefile.ts`
- Tests: `test/scoreboard.test.mts::the score, clock and lasting settings are kept over a restart`, `test/app.test.mts::a helper that crashes mid-stream is started again by itself, with the score and clock it had`
- Guide: [Scoreboard control in detail](../user-guide/index.html#sr-12)

### BOARD-4 The court's name is PlayHQ's unless one is typed
The graphics show PlayHQ's name for the game's court unless one is typed on Scoreboard control, which lasts the night.
- Decided: 1 November 2026 (#454)
- Code: `board.ts`
- Tests: `test/court-name.test.mts`
- Guide: [Scoreboard control](../user-guide/index.html#s3-2)

### BOARD-5 Pages get the scoreboard over the socket, not by polling
A page that asks for the scoreboard over the scene socket gets it at once and again whenever it changes, so the
scoreboard, Scoreboard control, the goals and the countdown don't poll. The HTTP answers stay for browser sources and
the Stream Deck.
- Decided: architecture review decision D11, 24 October 2026 (#228)
- Code: `scene.ts`, `board.ts`
- Tests: `test/board-socket.test.mts`

### BOARD-6 Each streamed game keeps its story, and two Macs fill each other's gaps
The scoreboard keeps each streamed game's story (its goal order, stats, worm and moments) when it moves on. Studio Macs
share their stories over the network and through iCloud Drive; where one Mac missed goals (its internet dropped, or it
picked the game up part way) and another saw them one by one, the gap is filled from the other's story and the stats
worked out again, with no extra reading of PlayHQ. A Mac turned on part way through a game asks the other Mac for its
story so far and fills the gap there and then.
- Decided: 8 to 10 November 2026 (#536, #556, #558)
- Code: `stories.ts`, `board.ts`
- Tests: `test/stories.test.mts`, `test/story-gaps.test.mts`, `test/late-mac.test.mts`
- Guide: [After the game](../user-guide/index.html#s5-4)

### BOARD-7 The game's stats come from the scoreboard, with gaps shown as gaps
Game stats show points by quarter, quarters won, best quarter, super shots and goal runs, with extra time only after a
level score. The score worm draws the margin over game time with a gap where Studio didn't see the goals. Hot streaks
are 3 in a row (heating up), 5 (on fire) and 10 one each way (goal for goal), each played once per run.
- Decided: game stats and the worm, 21 October 2026 (#166, #170); extra time, 22 October 2026 (#173); hot streaks, 20 October 2026 (#122)
- Code: `board.ts`, `public/gamestats.ts`, `public/worm.ts`, `public/streak.ts`
- Tests: `test/gamestats.test.mts`, `test/worm.test.mts`, `test/streaks.test.mts`
- Guide: [After the game](../user-guide/index.html#s5-4)
