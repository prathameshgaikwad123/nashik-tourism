// Only known route keys can prefill the editable city. Leave consent and other fields alone.
(function () {
  'use strict';
  var input = document.querySelector('#enquiryForm [name="travelling_from"]');
  if (!window.URLSearchParams) return;
  var key = new URLSearchParams(location.search).get('origin');
  if (!key) return;
  // The local stay guides own the labelled handoff to the English form.
  if (!input) {
    var link = document.querySelector('#trip-enquiry a[href^="/kumbh-mela-2027/plan-my-trip/"]' +
      ':not([href$="#trip-budget"])');
    if (link && /^(surat|ahmedabad|indore|hyderabad|bengaluru|delhi)$/.test(key)) {
      link.href = '/kumbh-mela-2027/plan-my-trip/?origin=' + key + '#trip-enquiry';
    }
    return;
  }
  if (input.value) return;
  var cities = JSON.parse(input.dataset.origins || '{}');
  if (Object.prototype.hasOwnProperty.call(cities, key)) input.value = cities[key];
})();
