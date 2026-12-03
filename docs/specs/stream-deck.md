# The Stream Deck

**Rule prefix:** DECK

## Intent

On stream night the producer's hands are on a Stream Deck, not a mouse. Studio's own plugin gives keys for its sources,
scenes, sequences, the run order, the switcher and replays, and each key shows what it does and lights while it's on,
whoever made the change. A key presses one of Studio's links, so Studio stays the one that decides what a press means
and who may press it (DEV-5).

## Rules

### DECK-1 Studio's plugin ships inside the Mac app and follows Studio live
The FirstPass Studio plugin is built with each Mac app build, packed inside the app and installed from the menu bar
icon. Its keys follow Studio over a live feed, so a key changes the moment its source, scene or sequence does, go dark
when Studio stops, and come back when it returns.
- Decided: 19 October 2026 (#69); with each app build, 20 October 2026 (#108)
- Code: `plugins/studio-deck/src/plugin.ts`, `plugins/studio-deck/src/lib/studio.ts`
- Tests: `plugins/studio-deck/test/source.test.ts::feed: follows updates, goes off air when Studio stops, and comes back`, `plugins/studio-deck/test/plugin.e2e.test.ts::real SDK and real Studio: key follows its source and toggles it`
- Guide: [The plugin](../user-guide/index.html#s9-1)

### DECK-2 A key's colour is its kind, and it shows what it does and which output it acts on
Seven kinds of key each have their own colour, dark while off and lit while on (the Switcher key in its tally colours,
red on program and green on preview), with the output's disc in its colour and number. A key names its two states the
same way (Off, then On, Playing, On air or Running), and there is no colour to pick in a key's settings: colour is the
kind.
- Decided: colour groups, 20 October 2026 (#106, #110); kinds look different, 21 October 2026 (#154); two states, 30 October 2026 (#420); output discs, 2 November 2026 (#461)
- Code: `plugins/studio-deck/src/lib/colours.ts`
- Tests: `plugins/studio-deck/test/colours.test.ts`, `plugins/studio-deck/test/outputs.test.ts`
- Guide: [The plugin](../user-guide/index.html#s9-1)

### DECK-3 Keys for scenes, sequences, the run order, the switcher and replays
Scene keys go to a scene, next, previous or back to saved, with a dot when something changed; Sequence keys play and
stop, count down a sequence about to start by itself, and show the time left; Play next, Skip, Clear and Load keys work
the run order (always Output 1's); Switcher keys press the ATEM; Replay keys play, pause, jump and stop a 4K replay,
reading Studio once a second for every key at an address, never once per key.
- Decided: 20 and 21 October 2026 (#112, #130, #159); run order, 31 October 2026 (#436); switcher, 26 October 2026 (#278); replays, 30 October and 2 November 2026 (#404, #468)
- Code: `plugins/studio-deck/src/actions`
- Tests: `plugins/studio-deck/test/scene.test.ts`, `plugins/studio-deck/test/sequence.test.ts`, `plugins/studio-deck/test/runorder.test.ts`, `plugins/studio-deck/test/switcher.test.ts`, `plugins/studio-deck/test/playback.test.ts::Replay keys: one read a second for every key on an address, never one per key`, `plugins/studio-deck/test/plugin.e2e.test.ts`
- Guide: [The plugin](../user-guide/index.html#s9-1)

### DECK-4 The plugin pairs once, then signs every press
The plugin makes its key pair once and keeps it, asks Studio to pair once, and then signs every press over its method,
path, query and time (DEV-5).
- Decided: 28 October 2026 (#341)
- Code: `plugins/studio-deck/src/lib/identity.ts`
- Tests: `plugins/studio-deck/test/identity.test.ts`, `plugins/studio-deck/test/plugin.e2e.test.ts::real SDK and real Studio: the plugin asks to pair, then signs every press`
- Guide: [Links for everything else](../user-guide/index.html#s9-2)

### DECK-5 The Timed Sequence plugin runs steps at a time of day
The Timed Sequence plugin's key, once armed, counts down to a set time of day and runs its steps with delays between
them (Studio's links, webhooks, apps, hotkeys); pressing it while running stops it; a missed schedule is reported, never
run late. Its tests run by hand in its folder (`npm test`); the Tests workflow doesn't run them.
- Decided: 13 October 2026 (#30)
- Code: `plugins/streamdeck/src`
- Tests: `plugins/streamdeck/test/controller.test.ts::restore: re-arms a future schedule, reports a missed one`, `plugins/streamdeck/test/sequence.test.ts`, `plugins/streamdeck/test/plugin.e2e.test.ts`
- Guide: [Timed keys and the icon pack](../user-guide/index.html#s9-3)
