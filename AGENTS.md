# Agent notes for FirstPass Studio

Building a new FirstPass app, or changing how Studio signs in, finds clubs or checks access in FirstPass HQ? Follow the conventions guideline at `docs/new-app-conventions.md` in the `zapheus-runplaywin/FirstPassHQ` repo, the one copy for every FirstPass repo. Keep club and member details out of this repo: it has been public, and may be again.

## Specifications: the source of truth

RULE (Matt, 3 December 2026): the specifications in `docs/specs/` are the source of truth for what Studio does and why. They record every rule Matt has decided, who decided it and when, the code that carries it out, the tests that hold it, and the user guide section that tells the operator. Nothing a decision depends on lives only in a chat, a project note or a pull request.

- **Before changing an area, read its spec** (`docs/specs/README.md` lists them). Read `docs/specs/firstpass-stats.md` for anything that touches FirstPass HQ, a child's name or the venue link, and `docs/specs/access-and-devices.md` for anything that changes who on the network may see or change something. Rules that cross FirstPass products live once in FirstPass HQ's `docs/specs/` and are named here as "HQ's GAME-8".
- **A change that keeps every rule** adds its new rule, code and tests to the spec in the same pull request.
- **A change that would break or alter a rule is a decision, not a refactor.** Stop and get Matt's yes first. Then update the rule with a new `Decided` line, keep the old one as `Superseded`, and list it under a **Spec changes** heading in the pull request. A pull request that changes what a spec describes without a Spec changes section is drifting and must not merge.
- **When the code and a spec disagree, the spec wins:** the code is a bug or an undeclared change. Fix the code or ask Matt; never quietly edit the spec to match the code.
- **The user guide and its PDFs follow the rules.** A change an operator can see updates the guide section its rule's Guide line names (`docs/user-guide/index.html`), its screenshots (`docs/user-guide/shots/`), and both PDFs (`docs/user-guide/web-pdf/`), in the same pull request.
- `scripts/check-specs.py` (run by Tests, with its own tests in `scripts/test-check-specs.py`) fails a pull request when a spec points at a file, test or guide section that no longer exists, when a test file is cited by no spec, or when the count of known gaps changes.
