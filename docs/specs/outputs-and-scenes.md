# Outputs, sources and scenes

**Rule prefix:** OUT

## Intent

Studio is how the graphics get to air (the Output page replaced OBS on 19 October 2026, #84): its scene is the sources
(pages, images and videos) layered and faded, sent out of the Mac as fill and key or chroma, over Blackmagic or NDI, to
up to four places at once. Each output is the operator's to control on its own, and nothing a click does to one output
may blank another that is on air.

## Rules

### OUT-1 Up to four outputs, with Output 1 the primary
There are up to four outputs, each with its own number, colour, name and graphics (its sources' on and off). Output 1
always exists and is the primary: scenes, sequences, the sound and the old links act on it. An older `outputs.json`
becomes Output 1, two outputs can't share a way out, and an output's NDI sources take its name and follow a rename
unless "Use my own name" is ticked.
- Decided: 26 October 2026 (#253); colours, 26 October 2026 (#262); NDI names, 29 October 2026 (#353)
- Code: `outputs.ts::const MAX = 4`, `scene.ts`
- Tests: `test/outputs-multi.test.mts::outputs are added up to four, each off, with its own number, colour and NDI name; Output 1 stays`, `test/ndi-source-name.test.mts`
- Guide: [Video output](../user-guide/index.html#s3-9)

### OUT-2 An output set to Web links only is off everywhere
An output set to Web links only is never switched on, by the Output page, a Stream Deck link or an older
`outputs.json`, and what's on an output that isn't sending is not on air in the sponsors' report.
- Decided: 26 October 2026 (#290, #291)
- Code: `outputs.ts`
- Tests: `test/outputs-off.test.mts::an output set to Web links only is off, whatever turns it on`

### OUT-3 Hide all clears one output, and says which
Hide all clears only one output (the one the Sources list shows, else the one picked over the Scene View) and names it
on the button, so clearing a commentary monitor can't blank the output on air.
- Decided: 26 October 2026 (#277)
- Code: `public/output/sources.ts`
- Tests: `test/hide-all.test.mts`
- Guide: [The Output page in detail](../user-guide/index.html#sr-11)

### OUT-4 One HD or 4K switch for every output
Picture HD or 4K is one setting for every output. In 4K each NDI and Blackmagic output keeps the format saved for it and
sends the 2160p one at the same rate, drawn at twice the density; nothing else changes, and HD again is exactly as
before. What can't go to 2160p says why, and the Output page lists logos and videos too small to look sharp in 4K.
- Decided: Matt, 30 October 2026 (#388, #389; plan #387)
- Code: `outputs.ts`, `picturesize.ts`
- Tests: `test/output-quality.test.mts`, `test/picturesize.test.mts`
- Guide: [Video output](../user-guide/index.html#s3-9)

### OUT-5 Blackmagic and NDI formats are progressive, at exact rates
The Blackmagic output lists every 1080p format the device names, marking any it says it can't send, but starts with one
it can; its sound goes in the SDI by default. NDI sends 1080p at 23.98 to 120 fps and 720p at 25 to 60, each at its exact
rate; an unknown format falls back to 1080p50. An NDI sender that failed to start tries again on the next change, and
fill and key keep the full frame rate on a busy Mac.
- Decided: 1080p only, 20 October 2026 (#116); every 1080p format, 27 October 2026 (#326); NDI rates, 28 October 2026 (#328, #329); retry, 26 October 2026 (#280); SDI sound, 29 October 2026 (#383)
- Code: `outputs.ts`, `desktop/ndi.ts`, `desktop/decklink.ts`, `native/ndi/ndi.cpp`
- Tests: `test/decklink-modes.test.mts`, `test/ndi-formats.test.mts`, `test/ndi-retry.test.mts`, `native/ndi/timing-test.js`
- Guide: [Video output](../user-guide/index.html#s3-9)

### OUT-6 Scenes are saved looks of the one list of sources, and any output can play any scene
A scene is a saved on and off look for the one shared list of sources; the /deck/scene links go to it, and export and
import keep scenes. Each output has its own current scene and can play any scene; a video ending on one output turns it
off there only.
- Decided: 20 October 2026 (#111); any output, 26 October 2026 (#263)
- Code: `scene.ts`
- Tests: `test/scenes.test.mts`, `test/outputs-scenes.test.mts`
- Guide: [Scenes](../user-guide/index.html#s3-6)

### OUT-7 Removing media never removes what's on air
An unused file is removed straight away; a used one lists where it's used and goes only when forced; nothing on air (a
source showing it, the song playing) is removed. Videos and sound are sent in pieces, so a video waiting to play gives
its browser connection back and the controls stay quick with several outputs showing videos.
- Decided: 22 October 2026 (#199); quick controls, 26 October 2026 (#266)
- Code: `scene.ts`
- Tests: `test/media-remove.test.mts::nothing on air is removed: a source showing it, or the song playing`, `test/media-connections.test.mts`

### OUT-8 The Output page is one view that shows each output's work
The Output page is one view: the picture with the status board beside it, each output's settings behind Settings, each
source's settings under its row, sections in two columns that line up and fold (staying folded), and a Scene View that
pops out into its own window and comes back. It shows how hard each output is working, and an output's whole canvas can
be added to another program with one link, sharp at 4K and silent unless asked.
- Decided: one view, 31 October 2026 (#426, #429); folding, 26 October 2026 (#285); columns, 3 November 2026 (#497); pop out, 19 and 21 October 2026 (#91, #149); how hard it works, 26 October 2026 (#260); canvas, 2 November 2026 (#475)
- Code: `public/output.html`, `public/output/mode.ts`, `outputs.ts`
- Tests: `test/output-page.test.mts`, `test/output-columns.test.mts`, `test/output-folding.test.mts`, `test/popout.test.mts`, `test/outputs-perf.test.mts`, `test/output-canvas.test.mts`, `test/journey-output.test.mts`
- Guide: [The Output page](../user-guide/index.html#s3-3)
