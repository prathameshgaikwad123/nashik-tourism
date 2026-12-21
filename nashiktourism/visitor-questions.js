(() => {
  function reveal() {
    if (!location.hash.startsWith('#ask-')) return;
    const answer = document.getElementById(location.hash.slice(1));
    if (answer && answer.matches('.vq details')) {
      answer.open = true;
      answer.scrollIntoView({block:'start'});
    }
  }
  window.addEventListener('hashchange', reveal);
  reveal();
  const form = document.querySelector('#vq-filter');
  if (!form) return;
  const search = form.querySelector('input');
  const lang = form.querySelector('#vq-language');
  const topic = form.querySelector('#vq-topic');
  const groups = document.querySelectorAll('.vq-group');
  const status = document.querySelector('#vq-total');
  const norm = s => s.normalize('NFC').toLowerCase().replace(/\bnasik\b/g,'nashik');
  function filter() {
    const terms = norm(search.value).trim().split(/\s+/).filter(Boolean);
    let total = 0;
    for (const group of groups) {
      let subtotal = 0;
      for (const panel of group.querySelectorAll('details')) {
        const heading = panel.querySelector('summary').firstChild.textContent;
        let count = 0;
        for (const item of panel.querySelectorAll('li')) {
          const text = norm(heading + ' ' + item.textContent);
          item.hidden = !!((lang.value && item.lang !== lang.value) ||
            (topic.value && panel.dataset.topic !== topic.value) || !terms.every(t => text.includes(t)));
          if (!item.hidden) count++;
        }
        panel.querySelector('span').textContent = String(count);
        panel.hidden = count === 0;
        panel.open = count > 0 && Boolean(terms.length || topic.value);
        subtotal += count;
      }
      group.hidden = subtotal === 0;
      total += subtotal;
    }
    status.textContent = total ? total + (total === 1 ? ' question' : ' questions') : 'No matches. Clear a filter or try another spelling.';
  }
  form.addEventListener('input', filter);
  form.addEventListener('submit', event => {event.preventDefault(); filter();});
  form.addEventListener('reset', () => setTimeout(filter, 0));
  form.hidden = false;
  filter();
})();
