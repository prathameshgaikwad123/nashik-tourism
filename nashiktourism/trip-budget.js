/* Calculate from visitor-supplied quotes only. No storage, network, or market-price defaults. */
(function () {
  'use strict';
  var panel = document.getElementById('trip-budget');
  var form = document.getElementById('tripBudgetForm');
  var enquiry = document.getElementById('enquiryForm');
  if (!panel || !form || !enquiry) return;
  var el = function (id) { return document.getElementById('tb-' + id); };
  var money = new Intl.NumberFormat('en-IN', { style: 'currency', currency: 'INR', maximumFractionDigits: 2, minimumFractionDigits: 0 });
  var result = null;
  function clear(message) {
    result = null;
    el('breakdown').hidden = true;
    el('use').hidden = true;
    el('status').textContent = message;
    el('error').hidden = true;
    el('error').textContent = '';
  }
  function number(id) { return el(id).valueAsNumber; }
  function invalid(message) {
    el('error').textContent = message;
    el('error').hidden = false;
  }
  function refreshStay() {
    var dayOnly = number('nights') === 0;
    el('rooms').disabled = dayOnly;
    el('stay').disabled = dayOnly;
  }
  form.addEventListener('input', function () {
    refreshStay();
    clear('Quotes changed. Calculate again to update the estimate.');
  });
  form.addEventListener('reset', function () {
    clear('Enter your quotes to calculate an estimate.');
    // Reset fires before native values are restored.
    el('rooms').disabled = false;
    el('stay').disabled = false;
  });
  form.addEventListener('submit', function (event) {
    event.preventDefault();
    clear('Enter valid quotes to calculate an estimate.');
    refreshStay();
    if (!form.reportValidity()) return;
    var people = number('people'), days = number('days'), nights = number('nights');
    if (nights > days) { invalid('Nights cannot exceed the number of days in Nashik.'); return; }
    var rooms = nights ? number('rooms') : 0;
    var stayRate = nights ? number('stay') : 0;
    if (nights && rooms < 1) { invalid('Enter at least one room or paid bed for an overnight stay. Enter a zero rate only if the stay is free.'); return; }
    var food = number('food') * people * days;
    var transport = number('transport');
    var extras = el('extras').value === '' ? 0 : number('extras');
    var stay = nights * rooms * stayRate;
    var total = stay + food + transport + extras;
    if (![people, days, nights, rooms, stayRate, food, transport, extras, total].every(Number.isSafeInteger)) {
      invalid('Enter whole rupee amounts and valid trip details.'); return;
    }
    result = { people: people, perPerson: total / people };
    el('out-stay').textContent = money.format(stay);
    el('out-food').textContent = money.format(food);
    el('out-transport').textContent = money.format(transport);
    el('out-extras').textContent = money.format(extras);
    el('total').textContent = money.format(total);
    el('per-person').textContent = money.format(result.perPerson);
    el('breakdown').hidden = false;
    el('use').hidden = false;
    el('status').textContent = money.format(total) + ' estimated for your group of ' + people + '.';
    // The only analytics signal is a successful calculation. No quote, budget,
    // group size or other input is included; the site's consent gate applies.
    if (window.NTA) { try { window.NTA.track('trip_budget_calculated', { page_path: location.pathname }, { once: 'page' }); } catch (e) { /* optional */ } }
  });
  el('use').addEventListener('click', function () {
    if (!result) return;
    var budget = document.getElementById('budget');
    var group = document.getElementById('group');
    var options = budget.options;
    var index = result.perPerson < 10000 ? 1 : result.perPerson <= 25000 ? 2 : result.perPerson <= 50000 ? 3 : 4;
    // Use the existing select's four budget bands, not a newly submitted amount.
    if (options.length === 5) budget.selectedIndex = index;
    group.value = String(result.people);
    document.getElementById('trip-enquiry').scrollIntoView({ block: 'start' });
    document.getElementById('name').focus({ preventScroll: true });
  });
  refreshStay();
  panel.hidden = false;
})();
