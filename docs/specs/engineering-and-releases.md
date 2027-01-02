# Engineering, releases and the licence

**Rule prefix:** ENG

## Intent

Studio is changed often, mostly by Claude sessions working from a pull request, and used live where a regression shows
on a club's stream. So every change is tested before it merges, the tests never reach anything real (PlayHQ, an AI, Meta,
a club's HQ, a switcher), what the build runs is pinned, and a merge reaches the installed apps as a new version without
anyone building by hand. The code belongs to PIVT Media Pty Ltd.

## Rules

### ENG-1 The tests run on every pull request, and again before each Mac app build
The Tests workflow runs on every pull request (and by hand): Studio's tests (type checked first, every page in a
browser, the Mac app on a virtual display), the PlayHQ package's tests and its built files, the Stream Deck plugin, the
NDI module, the licence and spec checks, and an audit of the packages that ship. It doesn't run again on main: the Mac
app build runs the Studio tests before it builds, and Security audit repeats the audits.
- Decided: every pull request, 21 October 2026 (#137); pull requests only, to save Actions minutes, 2 December 2026 (#615)
- Code: `.github/workflows/tests.yml`, `.github/workflows/mac-app.yml`, `.github/workflows/security-audit.yml`
- Tests: none: nothing checks the workflows' triggers yet

### ENG-2 Tests stand in for everything outside, and browser tests skip only where there is no browser
PlayHQ, the AI providers, Meta, a club's HQ, the ATEM, Route 53 and Let's Encrypt are stood in for (`test/support/`).
A test that opens a browser goes through `test/support/browser.mts`, so it skips where there is none (the Mac app build)
but fails in Tests, which requires one. A `.mts` test that needs `require` makes its own.
- Decided: 21 October 2026 (#139, #144); TypeScript tests, 13 November 2026 (#580, #582, #583, #586)
- Code: `test/support/browser.mts`, `test/support/playhq.mts`
- Tests: `test/browser-launch.test.mts`, `test/test-modules.test.mts`

### ENG-3 Every `any` says why
Studio is TypeScript. Data from outside (a request, a saved file, PlayHQ) comes in as unknown and is checked
(`check.ts`); an `any` is only for a value that can't be typed, with a comment starting "any:" on its line or the line
above it.
- Decided: the move to TypeScript, 13 and 14 November 2026 (#563, #566, #568, #571, #574, #579, #589)
- Code: `check.ts`
- Tests: `test/typescript-any.test.mts`

### ENG-4 Every merge reaches the installed apps as the next version
Every merge to main that changes more than docs runs the Mac app build, which tests, signs, notarises and publishes the
next patch version to the public FirstPassStudio-releases repository, where installed apps find their updates. A
`build-minor` or `build-major` label on a merged pull request raises that part instead. The release notes list the pull
requests merged since the last published version, and What's new reads them.
- Decided: publish on every merge, 19 October 2026 (#67); labels, 19 and 24 October 2026 (#83, #235); release notes, 19 October 2026 (#64)
- Code: `.github/workflows/mac-app.yml`
- Tests: `test/whatsnew.test.mts::the workflow command writes whatsnew.json from the releases and this build`
- Guide: [Updates](../user-guide/index.html#s10-5)

### ENG-5 What the build runs is pinned, and the shipped packages are audited
Every GitHub Action is pinned to a full commit (with its version in a comment), ffmpeg's sources are pinned by commit,
and installs run with `--ignore-scripts`. `npm audit` on the packages that ship (not the build tools) runs on every pull
request and every merge to main, and fails on a high or critical advisory. Dependabot opens grouped updates monthly, and
the ffmpeg updates and Caption prices workflows open pull requests weekly.
- Decided: security review S5 and S6, 24 October 2026 (#241, #243); a CVE check on every merge to main, Matt's rule (#615); Dependabot labels, 24 October 2026 (#231); weekly ffmpeg and caption price pull requests (such as #602 and #605)
- Code: `.github/workflows/security-audit.yml`, `.github/workflows/ffmpeg-updates.yml`, `.github/dependabot.yml`
- Tests: `test/app-hardening.test.mts::every GitHub Action is pinned to a full commit`

### ENG-6 All rights reserved
Studio and `@firstpass/playhq` belong to PIVT Media Pty Ltd and are all rights reserved: the source is for reference
only, the app's `package.json` is private and `UNLICENSED`, and the published package is `UNLICENSED` with its LICENSE
(HQ's PRD-6). The package is published without a provenance statement, which npm accepts only from a public repository.
- Decided: Matt, 22 November 2026 (#601); no provenance, Matt for FirstPassVisionVantage, 18 November 2026 (its #46), and this repository private from 2 December 2026 until Matt made it public again on 2 January 2027 (provenance stays off, so a publish works either way); `@firstpass/playhq` 0.2.1 replaces 0.2.0, which npm still shows as MIT, 3 December 2026 (#616); the LICENSE wording holds whether the repository is public or private, and 0.2.2 carries it to npm, 2 January 2027
- Code: `LICENSE`, `packages/playhq/LICENSE`, `package.json`, `packages/playhq/package.json`, `.github/workflows/publish-packages.yml::--provenance=false`
- Superseded: open source under the MIT licence, 19 October 2026 (#67), until 22 November 2026
- Tests: `scripts/test-licence.py`

### ENG-7 The specs are the source of truth, and a check keeps them joined to the code
`docs/specs` records every rule with its decision, code, tests and guide section; `scripts/check-specs.py` fails Tests
when a spec points at something that's gone, a test file is cited by no spec, or the known gaps change. A change that
alters a rule needs Matt's yes and a Spec changes section in its pull request.
- Decided: Matt, 3 December 2026
- Code: `scripts/check-specs.py`, `docs/specs/README.md`, `AGENTS.md`
- Tests: `scripts/test-check-specs.py`
