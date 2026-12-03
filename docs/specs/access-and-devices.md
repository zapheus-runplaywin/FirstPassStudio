# Who may change things: access, devices and the phone link

**Rule prefix:** DEV

## Intent

Studio runs on a venue's network, among phones and laptops it doesn't know. Anyone there may see a graphic (a browser
source must just work), but changing the score, the scene or the settings, or reading anything private, is for this Mac
and the devices the operator has allowed on it. The security review of 24 October 2026
(`docs/security-review-2026-10-24.html`, nine decisions, S1 to S9, re-checked 13 November 2026) set these rules.

## Rules

### DEV-1 Only this Mac can change things, ticked every time Studio opens
Reading is always open. With "Only this Mac can change things" ticked, changes from other devices are refused with a
plain message unless the device is paired; the computer's own addresses always count as local, and Studio sends no CORS
header. The tick is set again every time Studio opens, so unticking it lasts only until Studio quits.
- Decided: switch, 24 October 2026 (#215, architecture review D3); every launch, security review S2, 27 October 2026 (#323)
- Code: `access.ts`, `desktop/main.ts::Only this Mac can change things`
- Tests: `test/access.test.mts::refusal: only when the setting is off, the request changes something, and it comes from elsewhere`, `test/access.test.mts::Studio sends no CORS header, and with remoteChanges off still takes changes from this computer`, `test/app-hardening.test.mts::every launch ticks "Only this Mac can change things" again`
- Guide: [Links and other devices](../user-guide/index.html#s10-6)

### DEV-2 A change from another website's page is refused
A change (over HTTP or the scene socket) that comes from a web page on another site, or from a page pointing its own
name at the Mac, is refused; Studio still takes its own pages' changes, including over the secure link's https name.
- Decided: security review S1, 24 October 2026 (#239); a page's own name, 27 October 2026 (#311)
- Code: `access.ts::function crossSite`, `server.ts`
- Tests: `test/access.test.mts::Studio refuses changes from another site over HTTP and WebSocket, and still takes its own`, `test/access.test.mts::a refused socket that hangs up straight away closes just that connection, and Studio keeps running`

### DEV-3 Private reads stay on this Mac while it is locked
Backups, the athlete register, the Production Planner, the log, the sponsor reports, the competition setup, recordings
and the Socials pictures are private reads: with the lock on they answer only this Mac and allowed devices. Every graphic,
the scoreboard and the fixture board stay open.
- Decided: security review S2, 24 October 2026 (#240); widened at the 13 November 2026 re-check (#570)
- Code: `access.ts::const PRIVATE`
- Tests: `test/access.test.mts::privateRead: backups, the athlete register, the Production Planner, the log, sponsor reports and the setup, on GET only`
- Guide: [Links and access](../user-guide/index.html#sr-2)

### DEV-4 A device asks, and the Mac allows it
A phone or computer asks to be added (which works while the lock is on); the Mac allows or denies it, and an allowed
device gets its own key, to score or for everything. A browser is paired with an HttpOnly, SameSite=Strict cookie. A
device unused for 90 days drops off the list. The devices list answers only this Mac.
- Decided: 28 October 2026 (#340, #344)
- Code: `devices.ts`, `access.ts`
- Tests: `test/access.test.mts::Pairing: a device asks, the Mac allows or denies, and an allowed device gets its own key`, `test/access.test.mts::Pairing: a device unused for 90 days drops off the list`, `test/access.test.mts::Pairing a browser: allowed to score or for everything, with an HttpOnly SameSite=Strict cookie`
- Guide: [Links and other devices](../user-guide/index.html#s10-6)

### DEV-5 Stream Deck links carry this Mac's key, and every documented link works
Stream Deck links always need this Mac's key; each Stream Deck has its own link set and key, renewed or removed without
touching the others; the plugin asks to pair once and signs every press, and a signature counts once and for a minute.
Every control link the Devices tab documents (`public/openapi.yaml`), with every value it lists, is a link Studio knows,
so a renamed link can't leave a key doing nothing on stream night.
- Decided: 27 and 28 October 2026 (#315, #337, #338, #341, #343)
- Code: `access.ts`, `public/openapi.yaml`, `public/links.ts`
- Tests: `test/access.test.mts::Link sets: each has its own key, given a new one or removed without touching the others`, `test/access.test.mts::Pairing the plugin: it signs each press, a signature counts once and for a minute, and the old header retires`, `test/stream-deck-links.test.mts`, `test/devices-links.test.mts`
- Guide: [Links for everything else](../user-guide/index.html#s9-2)

### DEV-6 The secure phone link: Studio over https on PIVT's domain
Turned on, Studio points its own name under PIVT's domain at this Mac in Route 53, gets a certificate by the DNS check
and answers on https within moments of starting; its https pages count as its own. The Socials tab's QR code opens the
pair page by that link, and goes on only to Studio's own pages. On a phone, Studio shows just Socials, Remote and
Commentator.
- Decided: 8 and 9 November 2026 (#538, #542, #545, #549, #553)
- Code: `securelink.ts`, `route53.ts`, `acme.ts`
- Tests: `test/securelink.test.mts::turned on, Studio points its name at the Mac, gets a certificate and answers on https`, `test/phone-link.test.mts`
- Guide: [Links and other devices](../user-guide/index.html#s10-6)

### DEV-7 The Remote on a phone does what the Output page does
The Remote shows what's on air, the game, the sequence playing and the run order; its Play next, Skip, Next step, Pause
and Stop do what the Output page's do, each sequence's key plays and stops it, and it scores while the scoreboard is on
Manual. A phone that isn't allowed to change things is pointed at pairing.
- Decided: 8 November 2026 (#539, #540)
- Code: `public/remote.ts`
- Tests: `test/remote.test.mts`
- Guide: [The Remote on a phone](../user-guide/index.html#s9-4)

### DEV-8 Files people add are served as plain files
Added files are served with headers that stop a browser running one as a Studio page, an image whose bytes don't match
its name is refused, and browser sources point only at http(s) pages. Logos and fonts added on Competitions setup are
served the same way, and two uploads of one name at once both finish.
- Decided: security review S3, 24 October 2026 (#242); 27 October 2026 (#299, #309)
- Code: `uploads.ts`
- Tests: `test/uploads.test.mts`
