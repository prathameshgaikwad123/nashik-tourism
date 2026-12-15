'use strict';

// Use a bounded number of independent viewport contexts on CI. Local runs
// remain serial by default so timing diagnostics are not affected by contention.
function widthWorkers(env = process.env) {
  const raw = env.QA_WIDTH_WORKERS ?? (env.GITHUB_ACTIONS === 'true' ? '2' : '1');
  if (!/^[1-4]$/.test(raw)) throw new Error('QA_WIDTH_WORKERS must be an integer from 1 to 4');
  return Number(raw);
}

// Preserve input order in results, while scheduling every width exactly once.
// Wait for all active workers to settle before the caller closes the browser.
async function mapWidths(widths, workers, run) {
  if (!Number.isInteger(workers) || workers < 1 || workers > 4) throw new Error('Invalid width worker count');
  const results = new Array(widths.length);
  let next = 0;
  const pool = Array.from({ length: Math.min(workers, widths.length) }, async () => {
    while (next < widths.length) {
      const index = next++;
      results[index] = await run(widths[index]);
    }
  });
  const settled = await Promise.allSettled(pool);
  const failure = settled.find(x => x.status === 'rejected');
  if (failure) throw failure.reason;
  return results;
}

module.exports = { widthWorkers, mapWidths };
