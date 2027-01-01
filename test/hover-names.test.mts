// A name cut short on a Studio page shows in full as a tooltip on hover (public/studiobar.ts), so the operator never
// clicks a source just to read its name. Only cut names get one, and a source's shows its name without the type tag.
import test from 'node:test';
import assert from 'node:assert/strict';
import { startStudio } from './support/studio.mts';
import { openPage } from './support/browser.mts';

test('a cut source name shows in full on hover; a name that fits gets no tooltip', async t => {
  const studio = await startStudio(t, { competition: 'Thunder League' });
  const long = 'Live game stats with the shooting percentages for both teams'; // 60 letters, the most a name keeps
  await studio.post('/api/scene', { type: 'add', sources: [{ type: 'browser', name: long, url: 'title.html' }, { type: 'browser', name: 'Ad', url: 'title.html' }] });
  const page = await openPage(t, studio, '/output.html');
  if (!page) return;
  await page.setViewportSize({ width: 1440, height: 900 }); // the 13" Mac
  const name = (n: string) => page.locator('.sources li .name', { hasText: new RegExp(`^${n}page$`) }).first();
  await page.waitForSelector('.sources li .name');
  await name(long).waitFor();
  // Studio redraws the list on each scene update, which can put a new row under the pointer between the hover and the
  // read, so hover again until the row that's there has had its hover.
  let shown: string | null = null;
  for (const end = Date.now() + 5000; shown === null && Date.now() < end;) {
    await page.mouse.move(0, 0);
    await name(long).hover();
    shown = await name(long).getAttribute('title');
  }
  assert.equal(shown, long, 'the whole name, without its "page" tag');
  await name('Ad').hover();
  assert.equal(await name('Ad').getAttribute('title'), null, 'it fits: no tooltip');
});
