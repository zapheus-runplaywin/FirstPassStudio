# Studio's own pages

**Rule prefix:** UI

## Intent

The operator works in Studio's own pages (the Output page, Scoreboard control, the Planner, Socials, Recordings,
Competitions setup, Devices and the rest) under pressure, often on a 13 inch MacBook. The UI review of 30 October 2026
found the pages had drifted apart (a button looked different on each page, questions came in the browser's own boxes,
pages had two names), so each of these rules keeps one way of doing a thing, held by a test.

## Rules

### UI-1 Every page is built from one page kit
Every Studio page (the ones with the tab bar) is built from the page kit in `public/studio.css`; a page's own styles
carry only what is really its own, never another copy of the kit's button, section, heading or help text rules. Long
explanations wait behind Expand for info, with one line showing.
- Decided: review finding 1, 30 October 2026 (#413); Expand for info, 26 and 30 October 2026 (#285, #418, #419)
- Code: `public/studio.css`
- Tests: `test/studio-kit.test.mts`, `test/output-folding.test.mts`
- Guide: [The pages you work in](../user-guide/index.html#s1-2)

### UI-2 One tab bar, drawn from one list, in Matt's keyboard order
The tab bar on every Studio page comes from one list (`public/studiobar.ts`), in Matt's keyboard order (⌘1 to ⌘0), in
three groups (Run, Plan, Set up) with Docs apart, and the Mac app's Go menu reads the same list. The bar also carries the
status chips (on air, the game, PlayHQ, the run order).
- Decided: architecture review decision D8, 24 October 2026 (#217); new look, 31 October 2026 (#426, #431)
- Code: `public/studiobar.ts`
- Tests: `test/studiobar.test.mts`
- Guide: [The pages you work in](../user-guide/index.html#s1-2)

### UI-3 One name for each page
A page's tab label, its title and its heading agree, and the Go menu uses the tab's label as it is.
- Decided: review finding 6, 30 October 2026 (#416)
- Code: `public/studiobar.ts`
- Tests: `test/studio-names.test.mts`

### UI-4 Every question comes in Studio's own dialog
Every question a Studio page asks goes through `public/asktext.ts` (askConfirm, askChoice, askText, tell) with a named
button, never the browser's confirm, alert or prompt.
- Decided: review finding 3, 30 October 2026 (#414)
- Code: `public/asktext.ts`
- Tests: `test/ask-dialogs.test.mts`

### UI-5 A refused change says why, on whichever page asked
A change Studio refuses shows one banner under the tab bar with the reason and Pair this device, and it goes when a later
change is accepted; every page says Saved the same way.
- Decided: review findings 4 and 5, 30 October 2026 (#415)
- Code: `public/studio.ts`
- Tests: `test/studio-status.test.mts`
- Guide: [Links and access](../user-guide/index.html#sr-2)

### UI-6 Unsaved changes ask before they are lost
An editor with changes not saved asks Save, Don't save or Keep editing on Escape, on leaving the page (from a tab or the
Mac app's Go menu), and on switching or making a competition; a browser reload gets the browser's own question.
- Decided: 23 October 2026 (#202, #204); one way everywhere, 30 October 2026 (#417)
- Code: `public/unsaved.ts`
- Tests: `test/editor-unsaved.test.mts`, `test/setup-unsaved.test.mts`
- Guide: [Unsaved changes](../user-guide/index.html#sr-6)

### UI-7 Names cut short show in full, and graphics keep their see-through parts in dark mode
A name cut short on a Studio page shows in full as a tooltip on hover. A graphic shown in a frame on a Studio page keeps
its see-through parts in the dark theme. The Mac app zooms its pages from the View menu, with a chip that puts the zoom
back, and the off air page is in the brand.
- Decided: 1 November 2026 (#443, #447); finishing touches, 31 October 2026 (#426)
- Code: `public/studiobar.ts`, `public/studio.css`
- Tests: `test/hover-names.test.mts`, `test/dark-frames.test.mts`, `test/finishing.test.mts`

### UI-8 The user guide comes with Studio and reads with no internet
The user guide is served by Studio at `/guide/` (Help, the menu bar icon and the Docs tab), with every picture it shows
and its own Montserrat packed into the Mac app, so it reads at a venue with no internet. Nothing else of
`docs/user-guide` (the PDFs, the screenshot tools) can be read through it.
- Decided: 1 November 2026 (#439, #442)
- Code: `server.ts`, `docs/user-guide/index.html`
- Tests: `test/guide.test.mts`
- Guide: [The 1P menu](../user-guide/index.html#s2-3)
