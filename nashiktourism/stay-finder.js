(function () {
  'use strict';
  const get = id => document.getElementById('sf-' + id);
  const list = get('list');
  if (!list) return;
  const controls = get('controls');
  const filters = [...controls.querySelectorAll('input[type=checkbox]')];
  const rows = [...list.querySelectorAll('.sf-row')];
  const saved = get('saved');
  const more = get('more');
  let limit = 4;
  let onlySaved = false;
  function update() {
    const query = get('search').value.trim().toLowerCase();
    const area = get('area').value;
    const kind = get('kind').value;
    const source = get('source').value;
    let total = 0, count = 0;
    rows.forEach(row => {
      const chosen = row.querySelector('input').checked;
      if (chosen) count++;
      const match = onlySaved ? chosen :
        (!area || area === row.dataset.area) && (!kind || kind === row.dataset.kind)
        && (!source || source === row.dataset.source)
        && row.firstElementChild.textContent.toLowerCase().includes(query)
        && filters.every(f => !f.checked || row.dataset.tags.split(' ').includes(f.value));
      if (match) total++;
      row.hidden = !match || (!onlySaved && total > limit);
    });
    saved.textContent = onlySaved ? 'Back to results' : 'Saved (' + count + ')';
    saved.disabled = !onlySaved && !count;
    saved.setAttribute('aria-pressed', String(onlySaved));
    get('count').textContent = total ? total + (onlySaved ? ' saved' : total === 1 ? ' match' : ' matches')
      : onlySaved ? 'No saved stays' : 'No matches. Try fewer filters.';
    more.hidden = onlySaved || total <= limit;
  }
  function used() {
    // Nothing about the visitor's searches, selections or saved properties leaves this tool.
    if (window.NTA) { try { window.NTA.track('stay_finder_used', { page_path: location.pathname }, { once: 'page' }); } catch (e) { /* optional */ } }
  }
  function filter() { onlySaved = false; limit = 4; update(); used(); }
  controls.addEventListener('input', filter);
  list.addEventListener('change', () => { update(); used(); });
  get('reset').onclick = () => {
    filters.forEach(f => { f.checked = false; });
    get('area').value = get('kind').value = get('source').value = get('search').value = '';
    filter();
  };
  saved.onclick = () => { onlySaved = !onlySaved; update(); used(); };
  more.onclick = () => {
    const next = rows.filter(row => !row.hidden).length;
    limit += 6;
    update();
    used();
    rows.filter(row => !row.hidden)[next].querySelector('a').focus();
  };
  update();
  list.open = true;
  list.querySelector('summary').hidden = true;
  rows.forEach(row => { row.querySelector('label').hidden = false; });
  controls.hidden = get('local').hidden = false;
})();
