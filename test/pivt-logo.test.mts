// PIVT Media's logo (Matt, 16 December 2026): vivid royal purple (#8B5CF6) mark and MEDIA, with PIVT in white over a dark picture
// (studio/pivt.svg) or black over a light one (studio/pivt-light.svg). Every page that shows it picks the one that
// matches the FirstPass Studio logo beside it, and the ad's streaks and burst are in PIVT's purple, not the old
// violet-to-orange badge's colours or the short-lived gold.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

const read = (f: string) => fs.readFileSync(path.join(import.meta.dirname, '..', f), 'utf8');
const PURPLE = '#8B5CF6';

test('the two PIVT Media logos: purple mark, white or black PIVT, same shape', () => {
  const dark = read('public/studio/pivt.svg'), light = read('public/studio/pivt-light.svg');
  for (const [svg, ink] of [[dark, '#FFFFFF'], [light, '#000000']]) {
    assert.match(svg, /<title>PIVT Media<\/title>/);
    const fills = [...svg.matchAll(/<path fill="(#[0-9A-F]{6})"/g)].map(m => m[1]);
    assert.deepEqual(fills, [PURPLE, ink], 'purple first (the mark and MEDIA), then PIVT');
    assert.doesNotMatch(svg, /linearGradient|#9c2aff|#fb8131/i, 'nothing left of the old gradient badge');
  }
  const viewBox = (s: string) => s.match(/viewBox="([^"]+)"/)![1];
  assert.equal(viewBox(dark), viewBox(light), 'they swap without moving anything');
  const paths = (s: string) => [...s.matchAll(/ d="([^"]+)"/g)].map(m => m[1]);
  assert.deepEqual(paths(dark), paths(light), 'only the colour of PIVT differs');
  assert.equal(read('docs/posters/source/assets/pivt.svg'), dark, 'the posters use the same logo');
  const white = read('docs/posters/source/assets/pivt-white.svg');
  assert.deepEqual([...white.matchAll(/<path fill="(#[0-9A-F]{6})"/g)].map(m => m[1]), ['#FFFFFF', '#FFFFFF'], 'all white on the orange bands');
  assert.deepEqual(paths(white), paths(dark));
});

test('each page shows the PIVT Media logo that suits its background, as it does the FirstPass Studio one', () => {
  const ad = read('public/ad.ts');
  assert.match(ad, /\$<HTMLImageElement>\('pivt'\)\.src = dark \? 'studio\/pivt\.svg' : 'studio\/pivt-light\.svg'/);
  assert.match(read('public/ad.html'), /id="pivt" src="studio\/pivt-light\.svg"/, 'light until the script knows better, like the mark');

  assert.match(read('public/branding.html'), /id="pivt" src="studio\/pivt-light\.svg"/, 'branding starts in light mode');
  assert.match(read('public/branding.ts'), /if \(dark\) \{[^}]*'studio\/firstpass-studio\.svg'[^}]*\('pivt'\)\.src = 'studio\/pivt\.svg'/);

  assert.match(read('public/social.html'), /id="pivt" src="studio\/pivt\.svg"/, 'social pictures start dark, like the mark');
  assert.match(read('public/social.ts'), /if \(markLight\) \{[^}]*firstpass-studio-light\.svg[^}]*\('pivt'\)\.src = 'studio\/pivt-light\.svg'/);
});

test("the ad's colours are PIVT Media's purple", () => {
  const html = read('public/ad.html');
  assert.match(html, /--pivt-colour: #8b5cf6/i);
  assert.match(html, /rgba\(139,92,246,var\(--glow\)\)/, 'the glow is the same purple');
  assert.doesNotMatch(html, /#e09f00|224, *159, *0/i, 'nothing left of the gold');
  assert.doesNotMatch(html, /--violet|--purple|--magenta|155, *48, *255/, 'the old badge colours are gone, the glow included');
  assert.doesNotMatch(read('public/ad.ts'), /#9b30ff|#d9468f|#e09f00/i, 'and from the sparkles');
  assert.match(read('public/ad.ts'), /'#8b5cf6'/, 'the sparkles include PIVT purple');
});
