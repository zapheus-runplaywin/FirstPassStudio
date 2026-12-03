# Specifications

These specs are the source of truth for what FirstPass Studio does and why (Matt, 3 December 2026). Each one
records the rules Matt has decided, who decided them and when, the code that carries them out, the tests that hold
them, and the section of the user guide that tells the operator. Nothing a decision depends on lives only in a chat,
a project note or a pull request.

<!-- known-gaps: 1 -->

## Rules that live elsewhere

Studio reads a club's games from FirstPass HQ, and FirstPass Vantage and Vision reach it over the venue link. Those
rules are written once, where the data lives, and Studio follows them:

- Who may read a game, and what Studio may read: HQ's [game-day.md](https://github.com/zapheus-runplaywin/FirstPassHQ/blob/main/docs/specs/game-day.md) (GAME-8 "Studio reads only what it streams", and GAME-4).
- Signing in and finding the club: HQ's [sign-in-and-clubs.md](https://github.com/zapheus-runplaywin/FirstPassHQ/blob/main/docs/specs/sign-in-and-clubs.md).
- Naming a child on a stream: HQ's [child-safety.md](https://github.com/zapheus-runplaywin/FirstPassHQ/blob/main/docs/specs/child-safety.md) (a verified parent's consent, CS-13).
- The FirstPass products, priorities and the all rights reserved licence: HQ's [product.md](https://github.com/zapheus-runplaywin/FirstPassHQ/blob/main/docs/specs/product.md) (PRD-3, PRD-4, PRD-6).
- The event model, the engine and how the venue link carries events: FirstPassVisionVantage's [events-and-engine.md](https://github.com/zapheus-runplaywin/FirstPassVisionVantage/blob/main/docs/specs/events-and-engine.md) and [venue-link.md](https://github.com/zapheus-runplaywin/FirstPassVisionVantage/blob/main/docs/specs/venue-link.md).
- The conventions every FirstPass app follows: HQ's `docs/new-app-conventions.md`.

A rule there is written here as "HQ's GAME-8" or "Vantage's VEN-2", never copied.

## How to use them

- **Before changing an area, read its spec.** The index below lists them. Read [firstpass-stats.md](firstpass-stats.md) for
  anything that touches FirstPass HQ, a child's name or the venue link, and [access-and-devices.md](access-and-devices.md)
  for anything that changes who on the network may see or change something.
- **A change that keeps every rule** adds its new rule, code and tests to the spec in the same pull request.
- **A change that would break or alter a rule is a decision, not a refactor.** Stop and get Matt's yes first. Then update
  the rule with a new `Decided` line, keep the old one as `Superseded`, and list it under a **Spec changes** heading in
  the pull request. A pull request that changes what a spec describes without that heading is drifting and must not merge.
- **When the code and a spec disagree, the spec wins:** the code is a bug or an undeclared change. Fix the code or ask
  Matt; never quietly edit the spec to match the code.

## The user guide and its PDFs

The user guide is `docs/user-guide/index.html`, which Studio serves at `/guide/` and the Docs tab shows. Both PDFs are
built from that page: the print PDF by `docs/user-guide/web-pdf/print.js`, and the web PDF by `build.py`, `render.js`
and `merge.py` in the same folder, from the screenshots `docs/user-guide/shots/run.js` takes on the made-up Elite
Netball League (see the READMEs there). A rule's **Guide** line links to the section of that page that tells the
operator, so the spec, the code, the tests and both PDFs meet at one heading: when a rule changes what an operator sees,
the same pull request changes that section, its screenshots if they no longer match, and both PDFs (the guide PDF pull
requests, such as #559 and #593, show the pattern).

## Where the older documents fit

The reviews and plans in `docs/` (the architecture and security reviews of 24 October 2026, the 4K, recording and
cloud plans, the sponsorship and sequence designs) are the record of how each decision was reached, and the specs cite
them. They are history: where one of them and a spec differ, the spec is what Studio does. `docs/ARCHITECTURE.md` stays
the map of the modules, and the user guide stays what the operator reads.

## Format

Each spec starts with `**Rule prefix:** XXX`, then `## Intent` (why the area exists, in Matt's terms) and `## Rules`.
Each rule is a heading `### XXX-n Title`, a short statement of the rule, then bullet lines:

| Line | What it holds |
| --- | --- |
| `- Decided:` | Who decided it, when, and the pull request or document (required) |
| `- Code:` | Files, or `path::text` naming text the file must contain |
| `- Tests:` | Tests that hold the rule, as `path` or `path::test title`; `none ...` for a known gap; `not testable: <reason>` when no test can hold it (required) |
| `- Guide:` | The user guide section, as a link to `../user-guide/index.html#<id>` |
| `- Superseded:` | An earlier rule this one replaced, and when |
| `- Why:` | The reason, where the rule alone doesn't say |
| `- Not built:` | What was decided but not built yet |

Pull request numbers are this repository's unless they say otherwise. Rule ids are never reused.

`scripts/check-specs.py` fails a pull request (in Tests) when a spec points at a file, a test or a guide section that no
longer exists, when a test file under `test/`, `packages/` or `plugins/` is cited by no spec, when a rule lacks its
Decided or Tests line, or when the number of known gaps (`Tests: none`) changes. `scripts/test-check-specs.py` tests the
check itself.

## Index

| Spec | Prefix | What it covers |
| --- | --- | --- |
| [playhq.md](playhq.md) | PHQ | Following PlayHQ: picking the game, how often it's read, outages, catching up, the shared PlayHQ package |
| [scoreboard-and-stories.md](scoreboard-and-stories.md) | BOARD | The one scoreboard, scoring by hand, the clock, game stories shared between Macs, the game's stats |
| [graphics.md](graphics.md) | GFX | The graphics pages: one list, every page works, fonts, 4K, chroma, team lists, finals, the fixture |
| [outputs-and-scenes.md](outputs-and-scenes.md) | OUT | Up to four outputs, HD or 4K, Blackmagic and NDI, sources, scenes, media |
| [sequences-and-run-order.md](sequences-and-run-order.md) | SEQ | Sequences, the ones that start by themselves, the run order |
| [sound.md](sound.md) | SND | Music, mics, ducking, where each output's sound goes |
| [switcher.md](switcher.md) | SW | The ATEM switcher |
| [access-and-devices.md](access-and-devices.md) | DEV | Who on the network may change things, pairing, the secure phone link, the Remote, uploads |
| [firstpass-stats.md](firstpass-stats.md) | FP | Signing in to a club's FirstPass HQ, FirstPass stats on the graphics, the venue link |
| [recordings-and-replay.md](recordings-and-replay.md) | REC | Game recordings, practice and demo games, 4K replay, Mark moment, video markers |
| [sponsors-and-viewers.md](sponsors-and-viewers.md) | SPN | Sponsors, ads, proof of play, live viewers |
| [socials.md](socials.md) | SOC | The Socials tab's pictures, AI captions, posting to Facebook and Instagram |
| [athletes-competitions-planner.md](athletes-competitions-planner.md) | ATH | Athletes and their photos, competition setups, the Production Planner |
| [studio-pages.md](studio-pages.md) | UI | Studio's own pages: the tab bar, the page kit, dialogs, unsaved changes, the guide |
| [stream-deck.md](stream-deck.md) | DECK | The Stream Deck plugins |
| [mac-app-and-data.md](mac-app-and-data.md) | APP | The Mac app, the data folder, iCloud Drive, backups, updates |
| [engineering-and-releases.md](engineering-and-releases.md) | ENG | Tests, TypeScript, releases, packages, workflows, the licence |
| [parked-and-not-built.md](parked-and-not-built.md) | PARK | What was decided against or parked, so it isn't built by accident |
