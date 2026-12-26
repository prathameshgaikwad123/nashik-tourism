(function () {
  'use strict';
  const get = id => document.getElementById('sf-' + id);
  const key = 'nt-stays-v1';
  function readSaved() {
    try {
      const names = JSON.parse(sessionStorage.getItem(key) || '[]');
      return new Set(Array.isArray(names) ? names : []);
    } catch (_) { return new Set(); }
  }
  const review = get('review');
  if (review) {
    const choices = [...review.querySelectorAll('input[type=checkbox]')];
    const field = review.querySelector('input[type=hidden]');
    function sync() {
      const included = choices.filter(c => !c.disabled && c.checked);
      field.disabled = !included.length;
      field.value = included.map(c => c.value).join(' | ');
    }
    function refresh() {
      const names = readSaved();
      for (const c of choices) {
        c.disabled = c.parentElement.hidden = !names.has(c.value);
        if (c.disabled) c.checked = false;
      }
      review.hidden = !choices.some(c => !c.disabled);
      sync();
    }
    refresh();
    window.addEventListener('pageshow', refresh);
    review.addEventListener('change', () => {
      sync();
      if (!field.disabled && window.NTA) window.NTA.track('stay_enquiry_selected', { page_path: location.pathname }, { once: 'page' });
    });
    review.closest('form').addEventListener('formdata', e => {
      sync();
      if (field.disabled) e.formData.delete(field.name);
      else e.formData.set(field.name, field.value);
    });
    return;
  }
  const list = get('list');
  if (!list) return;
  const controls = get('controls');
  const filters = [...controls.querySelectorAll('input[type=checkbox]')];
  const rows = [...list.querySelectorAll('.sf-row')];
  const saved = get('saved');
  const more = get('more');
  const nameOf = row => row.querySelector('strong').textContent;
  let available = true;
  function restore() {
    if (!available) return;
    const names = readSaved();
    rows.forEach(row => { row.querySelector('input').checked = names.has(nameOf(row)); });
    update();
  }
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
    get('ask').hidden = !available || !count;
    saved.disabled = !onlySaved && !count;
    saved.setAttribute('aria-pressed', String(onlySaved));
    get('count').textContent = total ? total + (onlySaved ? ' saved' : total === 1 ? ' match' : ' matches')
      : onlySaved ? 'No saved stays' : 'No matches. Try fewer filters.';
    more.hidden = onlySaved || total <= limit;
  }
  function used() {
    // Only record the action, never names or search terms.
    if (window.NTA) { try { window.NTA.track('stay_finder_used', { page_path: location.pathname }, { once: 'page' }); } catch (e) { /* optional */ } }
  }
  function filter() { onlySaved = false; limit = 4; update(); used(); }
  controls.addEventListener('input', filter);
  list.addEventListener('change', e => {
    const names = rows.filter(row => row.querySelector('input').checked).map(nameOf);
    try {
      if (names.length) sessionStorage.setItem(key, JSON.stringify(names));
      else sessionStorage.removeItem(key);
    } catch (_) {
      available = false;
      get('local').textContent = 'Storage unavailable. Your changes stay on this page only.';
    }
    update();
    used();
    if (e.target.checked && window.NTA) window.NTA.track('stay_saved', { page_path: location.pathname }, { once: 'page' });
  });
  get('ask').addEventListener('click', () => {
    if (window.NTA) window.NTA.track('stay_enquiry_opened', { page_path: location.pathname }, { once: 'page' });
  });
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
  restore();
  window.addEventListener('pageshow', restore);
  list.open = true;
  list.querySelector('summary').hidden = true;
  rows.forEach(row => { row.querySelector('label').hidden = false; });
  controls.hidden = get('local').hidden = false;
})();
