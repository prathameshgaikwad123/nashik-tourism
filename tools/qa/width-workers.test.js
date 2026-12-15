'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const { widthWorkers, mapWidths } = require('./width-workers');
const delay = ms => new Promise(resolve => setTimeout(resolve, ms));

test('CI is bounded to two workers, local is serial, invalid overrides fail', () => {
  assert.equal(widthWorkers({}), 1);
  assert.equal(widthWorkers({ GITHUB_ACTIONS: 'true' }), 2);
  assert.equal(widthWorkers({ GITHUB_ACTIONS: 'true', QA_WIDTH_WORKERS: '1' }), 1);
  assert.equal(widthWorkers({ QA_WIDTH_WORKERS: '4' }), 4);
  for (const value of ['0', '5', '1.5', 'bad', '']) assert.throws(() => widthWorkers({ QA_WIDTH_WORKERS: value }));
});

test('every width is visited exactly once with bounded concurrency and ordered results', async () => {
  const widths = [320, 360, 390, 768, 1280];
  const visited = [];
  let active = 0, peak = 0;
  const result = await mapWidths(widths, 2, async w => {
    visited.push(w);
    peak = Math.max(peak, ++active);
    await delay(w === 320 ? 20 : 2);
    --active;
    return w * 2;
  });
  assert.equal(peak, 2);
  assert.deepEqual(visited.sort((a,b) => a-b), widths);
  assert.deepEqual(result, widths.map(w => w*2));
});

test('worker failure propagates after active contexts settle', async () => {
  let finished = false;
  await assert.rejects(mapWidths([320, 360], 2, async w => {
    if (w === 320) throw new Error('browser failed');
    await delay(5);
    finished = true;
  }), /browser failed/);
  assert.equal(finished, true);
});
