"""Regression tests for the same local index and ranking code used by both search UIs."""
from pathlib import Path
import shutil
import subprocess
import unittest

SITE = Path(__file__).resolve().parents[2] / "nashiktourism"


@unittest.skipUnless(shutil.which("node"), "Node.js required to exercise client-side search")
class SearchLanguages(unittest.TestCase):
    def test_queries_and_privacy(self):
        check = r"""
const assert = require('assert').strict;
global.window = {};
global.document = {dispatchEvent() {}};
global.CustomEvent = class {};
global.fetch = async url => {
  assert.equal(url, '/search-index.json');
  return {ok: true, json: () => require('./search-index.json')};
};
require('./search.js');
const engine = window.NTSearch;
engine.load().then(() => {
  const urls = q => engine.search(q).map(r => r.doc.u);
  const first = q => urls(q)[0];
  const hindi = '/hi/kumbh-mela-2027/';
  const marathi = '/mr/kumbhmela-2027/';
  assert.equal(first('कुंभ मेला'), hindi);
  assert.equal(first('कुंभमेळा'), marathi);
  assert.equal(first('कुंभ मेळा २०२७।'), marathi);
  assert.equal(first('कुम्भ मेला 2027'), hindi);
  assert.ok([hindi, marathi].includes(first('कुंभ 2027')));
  assert.ok(urls('नाशिक').some(u => u.startsWith('/mr/')));
  assert.ok(urls('त्र्यंबकेश्वर').includes('/discover-nashik/trimbakeshwar/'));
  assert.equal(first('नाशिक ते त्र्यंबकेश्वर'), '/mr/trimbakeshwar-te-nashik-antar/');
  assert.equal(first('नाशिक से त्र्यंबकेश्वर'), '/hi/trimbakeshwar-se-nashik-doori/');
  assert.equal(first('स्नान तारखा'), '/mr/kumbhmela-2027-snan-tarkha/');
  assert.equal(first('कुंभमेळा parking'), '/kumbh-mela-2027/#parking-roads');
  assert.equal(first('Kumbh parking'), '/kumbh-mela-2027/#parking-roads');
  assert.ok(first('Trimbakeshwar timing').startsWith('/discover-nashik/trimbakeshwar/'));
  assert.deepEqual(urls('zzzzqq'), []);
  assert.deepEqual(urls('अज्ञातशब्द 2027'), []);
  assert.equal(engine.trackable('कुंभ २०२७'), 'कुंभ २०२७');
  for (const term of ['१२३४५६७८९०', '123 ४५६ 7890', 'x'.repeat(61) + '@example.test']) {
    assert.equal(engine.trackable(term), '[redacted]');
  }
}).catch(error => {console.error(error); process.exitCode = 1;});
"""
        subprocess.run(["node", "-e", check], cwd=SITE, check=True, timeout=20)
