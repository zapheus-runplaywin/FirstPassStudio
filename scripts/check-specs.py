#!/usr/bin/env python3
"""Checks that the specifications in docs/specs still point at code and tests
that exist (Matt, 3 December 2026: "These specs will become the source of
truth"). The same check runs in FirstPass HQ, where the cross-product rules
live (docs/specs/game-day.md and docs/specs/sign-in-and-clubs.md there), and in
FirstPassVisionVantage.

A spec is a Markdown file in docs/specs. Each rule in it is a heading
`### <PREFIX>-<n> <title>` followed by bullet lines:

    - Decided: who decided it, when, and where (required)
    - Code: `path` or `path::text` (optional)
    - Tests: the same kinds of reference, `none` for a known gap, or
      `not testable: <reason>` for a rule no test can hold (required)
    - Guide: a link to the section of Studio's user guide
      (docs/user-guide/index.html, which the guide PDFs are built from) that
      tells the operator (optional)

This check fails when:
- a referenced file is missing, or a `path::text` file no longer contains the
  text (so renaming or deleting a test the spec relies on fails here, and the
  spec has to be looked at in the same pull request);
- a relative link in a spec leads nowhere, or to a section of the user guide
  that is no longer there (its id is gone from docs/user-guide/index.html);
- a rule id is repeated, has another file's prefix, or a rule lacks its
  Decided or Tests line;
- a test file is cited by no spec, so a feature can't arrive without a rule;
- a spec is missing from the index in docs/specs/README.md;
- the number of rules with `Tests: none` differs from the count recorded in
  docs/specs/README.md (`<!-- known-gaps: N -->`), so gaps only go down
  deliberately;
- AGENTS.md stops pointing at docs/specs.

Run by CI; scripts/test-check-specs.py tests it."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

RULE = re.compile(r'^### ([A-Z]+)-(\d+) (\S.*)$')
FIELD = re.compile(r'^- (Decided|Code|Tests|Guide|Superseded|Why|Not built):\s*(.*)$')
TICKS = re.compile(r'`([^`]+)`')
LINK = re.compile(r'\]\(([^)\s]+)\)')
PREFIX_LINE = re.compile(r'^\*\*Rule prefix:\*\* ([A-Z]+)\s*$', re.M)
GAPS = re.compile(r'<!-- known-gaps: (\d+) -->')

# Every test file under these folders must be cited by at least one spec.
TEST_FOLDERS = ['test', 'packages', 'plugins', 'scripts']
TEST_FILE = re.compile(r'(\.test\.(ts|tsx|mts|mjs|cjs|js)|^test-.*\.(py|sh))$')
SKIP_DIRS = {'node_modules', 'dist', 'out', 'coverage', '__pycache__'}
GUIDE = 'docs/user-guide/index.html'
GUIDE_ID = re.compile(r'\bid="([^"]+)"')


def test_files(root: Path) -> list[str]:
    found = []
    for folder in TEST_FOLDERS:
        base = root / folder
        if not base.exists():
            continue
        for path in base.rglob('*'):
            if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
                continue
            if path.is_file() and TEST_FILE.search(path.name):
                found.append(path.relative_to(root).as_posix())
    return sorted(found)


def source_text(path: Path) -> str:
    # A test title written in quotes in the code reads `Apple\'s`; the spec writes `Apple's`.
    return path.read_text(encoding='utf-8', errors='replace').replace("\\'", "'").replace('\\"', '"')


class Spec:
    def __init__(self, path: Path, root: Path):
        self.path = path
        self.name = path.relative_to(root).as_posix()
        self.text = path.read_text(encoding='utf-8')
        m = PREFIX_LINE.search(self.text)
        self.prefix = m.group(1) if m else None
        self.rules: list[dict] = []
        current = None
        for number, line in enumerate(self.text.splitlines(), 1):
            r = RULE.match(line)
            if r:
                current = {'id': f'{r.group(1)}-{r.group(2)}', 'prefix': r.group(1),
                           'title': r.group(3), 'line': number, 'fields': {}}
                self.rules.append(current)
                continue
            if line.startswith('## ') or line.startswith('### '):
                current = None
                continue
            if current is None:
                continue
            f = FIELD.match(line)
            if f:
                current['fields'].setdefault(f.group(1), []).append((number, f.group(2)))


def check(root: Path = ROOT) -> tuple[list[str], dict]:
    problems: list[str] = []
    specs_dir = root / 'docs' / 'specs'
    readme = specs_dir / 'README.md'
    if not readme.exists():
        return [f'{readme.relative_to(root)} is missing'], {}
    specs = [Spec(p, root) for p in sorted(specs_dir.glob('*.md')) if p.name != 'README.md']
    cited: set[str] = set()
    ids: dict[str, str] = {}
    gaps = 0
    rules = 0
    guide = root / GUIDE
    guide_ids = set(GUIDE_ID.findall(guide.read_text(encoding='utf-8'))) if guide.exists() else set()

    def ref_ok(where: str, ref: str) -> None:
        path, _, text = ref.strip().partition('::')
        target = root / path
        if not target.exists():
            problems.append(f'{where}: {path} does not exist')
            return
        cited.add(Path(path).as_posix().rstrip('/'))
        if text:
            if target.is_dir():
                problems.append(f'{where}: {path} is a folder, so it can\'t contain "{text}"')
            elif text not in source_text(target):
                problems.append(f'{where}: {path} no longer contains "{text}"')

    for spec in [*specs, None]:
        doc = spec.text if spec else readme.read_text(encoding='utf-8')
        name = spec.name if spec else readme.relative_to(root).as_posix()
        base = spec.path.parent if spec else readme.parent
        for number, line in enumerate(doc.splitlines(), 1):
            for target in LINK.findall(line):
                if re.match(r'^[a-z]+:', target) or target.startswith('#'):
                    continue
                file_part, _, anchor = target.partition('#')
                resolved = (base / file_part).resolve()
                if not resolved.exists():
                    problems.append(f'{name}:{number}: link to {file_part} leads nowhere')
                elif anchor and resolved == guide.resolve() and anchor not in guide_ids:
                    problems.append(f'{name}:{number}: the user guide has no section #{anchor}')
        if spec is None:
            continue
        if spec.prefix is None:
            problems.append(f'{name}: has no "**Rule prefix:** XXX" line')
        for heading in ('## Intent', '## Rules'):
            if not re.search('^' + re.escape(heading) + r'\s*$', spec.text, re.M):
                problems.append(f'{name}: has no "{heading}" section')
        if not spec.rules:
            problems.append(f'{name}: has no rules')
        for rule in spec.rules:
            rules += 1
            where = f'{name}:{rule["line"]} {rule["id"]}'
            if rule['id'] in ids:
                problems.append(f'{where}: id already used in {ids[rule["id"]]}')
            ids[rule['id']] = name
            if spec.prefix and rule['prefix'] != spec.prefix:
                problems.append(f'{where}: prefix should be {spec.prefix}')
            fields = rule['fields']
            if 'Decided' not in fields:
                problems.append(f'{where}: has no "- Decided:" line')
            if 'Tests' not in fields:
                problems.append(f'{where}: has no "- Tests:" line')
            for kind in ('Code', 'Tests'):
                for number, value in fields.get(kind, []):
                    refs = TICKS.findall(value)
                    if kind == 'Tests' and value.lower().startswith('not testable'):
                        if refs:
                            problems.append(f'{name}:{number} {rule["id"]}: "Tests: not testable" lists tests')
                        if not value[len('not testable'):].strip(' :,-'):
                            problems.append(f'{name}:{number} {rule["id"]}: "Tests: not testable" needs a reason')
                        continue
                    if kind == 'Tests' and value.lower().startswith('none'):
                        gaps += 1
                        if refs:
                            problems.append(f'{name}:{number} {rule["id"]}: "Tests: none" lists tests')
                        continue
                    if not refs:
                        problems.append(f'{name}:{number} {rule["id"]}: {kind} line names nothing in backticks')
                    for ref in refs:
                        ref_ok(f'{name}:{number} {rule["id"]}', ref)
            for number, value in fields.get('Guide', []):
                if 'user-guide/index.html#' not in value:
                    problems.append(f'{name}:{number} {rule["id"]}: Guide line has no link to a user guide heading')

    readme_text = readme.read_text(encoding='utf-8')
    for spec in specs:
        if f']({spec.path.name})' not in readme_text:
            problems.append(f'{spec.name} is not in the index in docs/specs/README.md')

    for rel in test_files(root):
        if rel not in cited:
            problems.append(f'{rel} is cited by no spec: add it to the rule it tests')

    m = GAPS.search(readme_text)
    if not m:
        problems.append('docs/specs/README.md has no "<!-- known-gaps: N -->" count')
    elif int(m.group(1)) != gaps:
        problems.append(f'docs/specs/README.md records {m.group(1)} known gaps but the specs have {gaps} '
                        '"Tests: none" rules: update the count (it should only go down)')

    agents = root / 'AGENTS.md'
    if not agents.exists() or 'docs/specs/' not in agents.read_text(encoding='utf-8'):
        problems.append('AGENTS.md must point at docs/specs/')

    return problems, {'specs': len(specs), 'rules': rules, 'gaps': gaps}


def main() -> None:
    problems, counts = check(ROOT)
    for p in problems:
        print('FAIL ' + p)
    if problems:
        sys.exit(f'{len(problems)} spec problem(s). See docs/specs/README.md, "Changing a spec".')
    print(f'PASS {counts["specs"]} specs, {counts["rules"]} rules, {counts["gaps"]} known gaps: '
          'every reference leads somewhere')


if __name__ == '__main__':
    main()
