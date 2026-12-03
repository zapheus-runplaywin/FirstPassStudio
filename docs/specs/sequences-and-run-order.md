# Sequences and the run order

**Rule prefix:** SEQ

## Intent

A night has a shape (the countdown, the warm-up, each break, full time, the wrap) and one operator can't build it by
hand every time. Sequences play the scene's sources one after another, start by themselves from the game when asked,
and queue in a run order, so the night runs itself while the operator can always step in, stop or skip. A sequence must
never start by surprise: anything automatic can be turned off, and a moment that passed while Studio wasn't running is
left to the operator.

## Rules

### SEQ-1 A sequence plays sources one after another, with Next, Pause and Stop
A sequence plays the scene's sources in steps, with Next, Pause and Stop on the Output page, the /deck/sequence links
and the Stream Deck, and is saved. Steps can be scenes (a starting or reset point) and other sequences played in place.
- Decided: 21 October 2026 (#129, #151; design `docs/scene-sequences.html`, #126)
- Code: `sequences.ts`, `scene.ts`
- Tests: `test/sequences.test.mts`, `test/sequence-steps.test.mts`
- Guide: [Sequences](../user-guide/index.html#s3-7)

### SEQ-2 Sequences start by themselves from the game, and can all be turned off
A sequence can start N minutes before the game, at the breaks it is ticked for (a few seconds after the siren has stayed
at 0:00, once per break) and at full time (or when PlayHQ marks the game finished), with a pending start the operator
can Start now or Cancel. "Until the game moves on" and "repeat until" end a step at the right moment. With Automatic
sequences off nothing starts by itself, and the switch is remembered. A game picked part way through starts nothing.
- Decided: 21 October 2026 (#133)
- Code: `sequences.ts`
- Tests: `test/sequence-triggers.test.mts::with Automatic sequences off nothing starts by itself, the switch is remembered, and turning it off cancels a pending start`, `test/sequence-triggers.test.mts::a quarter moved on by the scorer counts as its siren, and a game picked part way through does not start anything`
- Guide: [The breaks](../user-guide/index.html#s5-6)

### SEQ-3 A pre-game sequence starts only if Studio was running at its moment
A sequence set to start N minutes before the game starts only when Studio was running at that moment. Opened inside the
window, it's left to the operator, who can start it by hand.
- Decided: 25 October 2026 (#252)
- Code: `sequences.ts`
- Tests: `test/sequence-startup.test.mts::opened inside the window: the moment already passed is skipped, a later one still starts`
- Guide: [Before the game](../user-guide/index.html#s5-2)

### SEQ-4 One run order, Output 1's
The run order is a queue of sequences and scenes for Output 1, shown whichever output tab is picked. Play next plays the
head; a sequence that ends plays the queue's head instead of its Then (its Then when nothing is queued); game triggers
move their sequence to the head; what is at the head leaves as it starts. Saved orders keep tonight's order under a
name, and the Production Planner can give a saved order to each game. A sequence that plays on other outputs too says
what each other output does after it.
- Decided: 31 October 2026 (#430); one run order, 2 November 2026 (#471); other outputs, 1 November 2026 (#449); saved orders per game, 4 November 2026 (#500)
- Code: `sequences.ts`, `public/output/runorder.ts`
- Tests: `test/run-order.test.mts`, `test/run-order-page.test.mts`, `test/run-order-outputs-page.test.mts`
- Guide: [Sequences](../user-guide/index.html#s3-7)

### SEQ-5 A sequence set to a removed output stays off
A sequence set to start on an output that has been removed stays off instead of starting on Output 1. One sequence can
play on two outputs together, each going on to its own scene or sequence after it.
- Decided: 26 October 2026 (#276); two outputs, 29 October 2026 (#351)
- Code: `sequences.ts`
- Tests: `test/outputs-scenes.test.mts`
- Guide: [A night, start to finish](../user-guide/index.html#s3-10)
