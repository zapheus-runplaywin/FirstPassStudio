# Parked and not built

**Rule prefix:** PARK

## Intent

Some things were looked at and deliberately not built, or built differently. They are written down so a later change
doesn't build them by accident, or undo a choice without knowing it was one. Building any of them is a decision for
Matt first.

## Rules

### PARK-1 No cloud version of Studio without a design for sign-in, tenancy and PlayHQ first
Studio runs on the club's Mac. Moving any of it to the cloud waits for a design of authentication, tenancy and how
PlayHQ would be read from a server, and for licensing to be real. Until then the stream keys stay in a file that never
leaves the Mac and is never sent to a page (moving them to the Keychain is parked with this), while newer secrets (the
HQ sign-in tokens, AI caption keys and the Facebook token) go in the Keychain, never that file.
- Decided: security review S8 and S9, 24 October 2026 (#238); plan `docs/saas-migration-plan-2026-10-24.html` (#246); HQ tokens, the 13 November 2026 re-check (R4)
- Code: `docs/security-review-2026-10-24.html`, `docs/saas-migration-plan-2026-10-24.html`
- Tests: not testable: nothing is built

### PARK-2 The smaller Stream Deck ideas wait until Matt asks
From the Bitfocus Companion review, the Mark moment key was built (REC-4). Live values on keys, and hold-to-confirm on
Fade to black, Reset scores and All off (which Matt likes), are not built; dial support isn't needed.
- Decided: Matt, 17 November 2026 (Companion review, locked in; build only when asked)
- Tests: not testable: nothing is built

### PARK-3 The pay-per-view livestream is a plan only
A pay-per-view livestream (Mux, a paywall, Stripe, bonded mobile links) has a plan and a lab review, and nothing is built.
It is the lowest priority, after HQ, Vantage and Vision (HQ's PRD-4).
- Decided: Matt, 16 November 2026 (priorities; plan and review kept in the project files)
- Tests: not testable: nothing is built

### PARK-4 OBS and a second scoreboard were replaced, and stay replaced
Studio's own Output page replaced OBS as how Studio is used, and a second scoreboard per Studio was removed: one
scoreboard per Studio (BOARD-1), more outputs instead (OUT-1).
- Decided: 19 October 2026 (#79, #84)
- Superseded: Studio's pages as OBS browser sources only, 12 to 19 October 2026; Scoreboard 2, removed 19 October 2026 (#79)
- Tests: `test/pages.test.mts`, `test/outputs-multi.test.mts`
