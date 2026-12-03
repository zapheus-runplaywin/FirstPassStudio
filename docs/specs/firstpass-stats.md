# FirstPass stats from the club's HQ, and the venue link

**Rule prefix:** FP

## Intent

When a club records a game in FirstPass Vantage, Studio can show the club's own stats on the stream (shooting, centre
pass to goal, the moments) on top of what PlayHQ gives. Those stats come from the club's FirstPass HQ, which decides who
may read a game and which athletes may be named (HQ's GAME-8, and a verified parent's consent for a child, HQ's CS-13).
Studio holds them only as long as it must, only on this Mac, and the moment HQ says no, Studio stops. The security
re-check of 13 November 2026 (`docs/security-review-2026-10-24.html`, #570) was done before Studio first read them.

## Rules

### FP-1 Each club's HQ is signed in to from this Mac, with the Studio role
The FirstPass HQ card on the Devices tab, on this Mac only, signs in to each club's HQ with Google, through PKCE and a
one-time `127.0.0.1` address; the Studio role is checked, and the refresh token is kept in the Mac's Keychain and nowhere
else. An account without the role keeps nothing, and HQ turning the check down says so rather than blaming the account.
The clubs list (`hqclubs.json`) keeps only clubs with a code, a name, an https address and a public key.
- Decided: 13 November 2026 (#575, #584, #585); the role message, 14 November 2026 (#591); the Keychain, security review S8 and the re-check's R4
- Code: `hqauth.ts`, `keychain.ts`, `hqclubs.json`
- Tests: `test/hqauth.test.mts::signing in: PKCE through a one-time 127.0.0.1 address, the role checked, the refresh token kept in the Keychain only`, `test/hqauth.test.mts::an account without the Studio role keeps nothing, and the card says why`, `test/hqauth.test.mts::the clubs list keeps only clubs with a code, a name, an https address and a public key`, `test/hqauth.test.mts::signing in is for this Mac only`
- Guide: [Links and other devices](../user-guide/index.html#s10-6)

### FP-2 Studio reads only the scoreboard's game, and only from a signed-in club
Studio matches the game on the scoreboard to a club's HQ game by its PlayHQ game id, catches up page by page, reads the
line-up, then follows the game's Realtime channel, filling a gap or a dropped channel with another catch-up. A game no
signed-in club recorded, a scratch game or no game at all is not followed, and with no club signed in HQ is never asked.
- Decided: 13 November 2026 (#577); what HQ lets Studio read is HQ's GAME-8
- Code: `hqstats.ts`
- Tests: `test/hqstats.test.mts::live events follow on; a gap, or the channel coming back, is filled by another catch-up`, `test/hqstats.test.mts::a game no signed-in club recorded, scratch games, and no game at all: nothing is followed`, `test/hqstats.test.mts::not signed in to any club: HQ is never asked`

### FP-3 When HQ says no, Studio stops serving at once
The Studio role is checked at sign-in, on every refresh and on every catch-up (once a minute). When the role is gone, or
HQ refuses a call because of it, Studio stops serving the game at once, signs the club out and deletes its stats. When HQ
refuses only one game (no longer a live or finished PlayHQ game), only that game is dropped. HQ out of reach is not a
refusal: Studio keeps what it holds and tries again.
- Decided: Matt, cross-product review fix, 15 November 2026 (#597; HQ #212)
- Code: `hqstats.ts`, `hqauth.ts`
- Tests: `test/hqstats.test.mts::the role gone in HQ: the next catch-up stops serving the game at once and deletes what was held`, `test/hqstats.test.mts::HQ refusing a game while the role is still there: only that game is dropped, and the club stays signed in`, `test/hqstats.test.mts::HQ out of reach, for the role check or a catch-up, keeps what is held and tries again`, `test/hqauth.test.mts::the Studio role removed while a game is followed: within one catch-up Studio stops serving it, signs out and deletes its stats`

### FP-4 FirstPass stats are private to this Mac, and kept for 30 days
FirstPass stats are a private read of their own: only this Mac, or a browser paired over the secure link and asking
over it, may read them, whatever the lock says. They are kept on this Mac only (never in iCloud Drive or a settings
backup), deleted 30 days after the game or when the club is signed out, and nothing secret (tokens, sign-in codes, keys)
reaches the log.
- Decided: security re-check, 13 November 2026 (#570, #572)
- Code: `firstpass.ts::const KEEP_DAYS = 30`, `access.ts`
- Tests: `test/firstpass.test.mts::only this Mac, or a browser paired over the secure link asking over it, may read them, whatever the lock says`, `test/firstpass.test.mts::the kept stats stay on this Mac: never in iCloud Drive or a settings backup`, `test/firstpass.test.mts::signing a club out deletes everything kept for it, and only it`, `test/firstpass.test.mts::nothing secret reaches the log: tokens, sign-in codes and keys are scrubbed`

### FP-5 The team totals rule: an athlete is named only when HQ says they may be
HQ's events are folded with `@firstpass/engine`, then only the club's side is shown. An athlete is named with their own
figures only when HQ's line-up says they may be (`may_publish`; for an athlete under 18, a verified parent's consent),
matched by name; everyone else counts in the team totals only. Shooting stats, Game stats and Commentator stats use
these figures, and elsewhere than this Mac fall back to PlayHQ's.
- Decided: 14 November 2026 (#590); the consent rule is HQ's GAME-8 and CS-13
- Code: `firstpassfigures.ts`
- Tests: `test/firstpassfigures.test.mts::only athletes HQ allows are named with their own figures; everyone counts in the team totals`, `test/firstpassfigures.test.mts::Game stats adds centre pass to goal for both teams from FirstPass`
- Guide: [Links and other devices](../user-guide/index.html#s10-6)

### FP-6 The events count as the engine counts them
A break snapshot from the same engine line is the starting point (one from another line waits for the events); a newer
break snapshot covers the events before it; a helper statistician's substitutions and corrections count, and after a
snapshot only what the helper recorded after it is applied (Vantage's EVT-3).
- Decided: 13 November 2026 (#577); the helper statistician, 18 November 2026 (#599)
- Code: `firstpassfigures.ts`, `hqstats.ts`
- Tests: `test/firstpassfigures.test.mts::a break snapshot from the same engine line is the starting point; one from another line waits`, `test/firstpassfigures.test.mts::after a break snapshot, only what the helper recorded after it was made is applied`, `test/hqstats.test.mts::a newer break snapshot covers the events before it`

### FP-7 The venue link: Vantage hands events to Studio, and Vision reads them
On the venue network, FirstPass Vantage sends a game's events to Studio and learns how far Studio has them, and FirstPass
Vision reads them from Studio. Only this Mac, and a FirstPass app allowed in Devices that collected its key over the
secure link, may use the venue link, and that key opens nothing else. HQ stays the record (Vantage's VEN-1 to VEN-3).
- Decided: 22 November 2026 (#600; FirstPassVisionVantage #49)
- Code: `venuelink.ts`, `devices.ts`
- Tests: `test/venuelink.test.mts::a FirstPass app reaches the venue link only: over the secure link, with a key collected over it`, `test/venuelink.test.mts::a FirstPass app is allowed on the Mac like any device, and its key opens nothing but the venue link`, `test/venuelink.test.mts`
- Guide: [Links and other devices](../user-guide/index.html#s10-6)
