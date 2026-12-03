# The ATEM switcher

**Rule prefix:** SW

## Intent

Many venues cut cameras on a Blackmagic ATEM. Studio drives it from the Output page, the Stream Deck, scenes and
sequences, so the graphics and the cut happen together. The switcher belongs to the production, so Studio changes
nothing on it until asked, says plainly what it can't do, and keeps going when the switcher drops off mid-night.

## Rules

### SW-1 Studio finds and drives the ATEM, and says when it can't
Studio finds the switcher on the network, connects once, and cuts, previews and keys from the Output page and the Stream
Deck. A smaller switcher's missing parts are said plainly, a switcher that's off says it isn't answering, and losing it
mid-night is reported without stopping Studio.
- Decided: 26 October 2026 (#267, #273); messages, 27 October 2026 (#295, #296, #308)
- Code: `switcher.ts`
- Tests: `test/switcher.test.mts`, `test/journey-switcher.test.mts`
- Guide: [Switcher](../user-guide/index.html#ref-switcher)

### SW-2 Scenes and sequences fire switcher actions only for the primary output
Sequence steps and scenes can cut cameras and switch keys. They fire only for what plays on the primary output, and a
step's actions still to come are called off as the sequence moves on or stops.
- Decided: 26 October 2026 (#268, #269, #275)
- Code: `switcher.ts`, `sequences.ts`
- Tests: `test/switcher-actions.test.mts`

### SW-3 Nothing on a key changes until "Set up this key for me" is pressed
Studio reads how each output's key is set up and says what doesn't suit the output, sends nothing until Set up this key
for me is pressed, and then changes only the key's inputs, type and Pre Multiplied Key (turning Straight off, so logos
and text key without a light fringe).
- Decided: 26 October 2026 (#279); Straight off, 28 October 2026 (#331)
- Code: `switcher.ts`
- Tests: `test/switcher-keys.test.mts`
- Guide: [Switcher](../user-guide/index.html#ref-switcher)

### SW-4 An output's graphics go with its cameras
An output on an upstream key names the cameras its graphics go with: Studio's own cuts take its key on with them and off
with any other camera in the same transition, and with Keys follow the camera on, a cut made on the switcher brings the
keys straight after.
- Decided: 26 October 2026 (#282)
- Code: `switcher.ts`
- Tests: `test/switcher-cameras.test.mts`

### SW-5 The stinger plays on the downstream key's output
The stinger plays on the output on a downstream key (Output 1 unless another is, and switched on), since only a
downstream key covers the whole picture; the cut lands under the stinger's bands, a double tap makes one cut, each
output keeps its own line-up, and what the music does under it goes by that output.
- Decided: 26 October 2026 (#270, #271, #283); music under it, 3 November 2026 (#481)
- Code: `switcher.ts`
- Tests: `test/switcher-stinger-output.test.mts`, `test/stinger-music-output.test.mts`
- Guide: [Switcher](../user-guide/index.html#ref-switcher)
