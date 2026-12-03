#!/usr/bin/env python3
"""Checks Studio stays "all rights reserved" (Matt, 22 November 2026, #601; HQ's
PRD-6 holds the same rule for every FirstPass repository).

LICENSE, and the copy published with @firstpass/playhq, must keep the PIVT Media
Pty Ltd copyright line and say no right to use, copy, modify or distribute is
granted. The app's package.json (and its lockfile entry) must say UNLICENSED
with private true, so npm never publishes the app or reads it as open source;
@firstpass/playhq is published, so it says UNLICENSED, and npm packs its LICENSE
with it; it is published without a provenance statement, which npm refuses from
a private repository.
Run by Tests (docs/specs/engineering-and-releases.md, ENG-6)."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
failures = []


def check(ok, message):
    print(('PASS ' if ok else 'FAIL ') + message)
    if not ok:
        failures.append(message)


for rel in ('LICENSE', 'packages/playhq/LICENSE'):
    path = ROOT / rel
    if not path.exists():
        check(False, f'{rel} exists')
        continue
    licence = path.read_text(encoding='utf-8')
    flat = ' '.join(licence.split())
    check('Copyright (c) 2026 PIVT Media Pty Ltd. All rights reserved.' in licence,
          f'{rel} has the PIVT Media Pty Ltd copyright line')
    check('for reference only' in flat, f'{rel} says the source is for reference only')
    check('No right or licence is granted to use, copy, modify, merge, publish, distribute' in flat,
          f'{rel} grants no right to use, copy, modify or distribute')
    check('Permission is hereby granted' not in licence and 'MIT License' not in licence,
          f'{rel} is not an open source licence')

app = json.loads((ROOT / 'package.json').read_text(encoding='utf-8'))
check(app.get('license') == 'UNLICENSED', 'package.json license is UNLICENSED')
check(app.get('private') is True, 'package.json is private, so npm never publishes the app')

lock = json.loads((ROOT / 'package-lock.json').read_text(encoding='utf-8'))
check(lock['packages'][''].get('license') == 'UNLICENSED', 'package-lock.json root entry license is UNLICENSED')

playhq = json.loads((ROOT / 'packages/playhq/package.json').read_text(encoding='utf-8'))
check(playhq.get('license') == 'UNLICENSED', '@firstpass/playhq is UNLICENSED')
# npm packs a LICENSE beside package.json whatever "files" lists, so the copy checked above is the one published.

# No provenance statement: npm refuses the whole publish (422) when a private repository asks for one.
check(playhq.get('publishConfig', {}).get('provenance') is False, "@firstpass/playhq's publishConfig turns provenance off")
workflow = (ROOT / '.github/workflows/publish-packages.yml').read_text(encoding='utf-8')
check('--provenance=false' in workflow and '--provenance ' not in workflow.replace('--provenance=false', ''),
      'Publish packages asks for no provenance statement')

if failures:
    sys.exit(f'{len(failures)} licence check(s) failed')
print('Studio is all rights reserved')
