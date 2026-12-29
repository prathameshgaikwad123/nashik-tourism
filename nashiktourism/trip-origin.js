// Only known route keys can prefill the editable city. Leave consent and other fields alone.
(function () {
  'use strict';
  var input = document.querySelector('#enquiryForm [name="travelling_from"]');
  if (!window.URLSearchParams) return;
  var key = new URLSearchParams(location.search).get('origin');

  // The local stay guides own the labelled handoff to the multilingual form.
  if (!input) {
    var link = document.querySelector('#trip-enquiry a[href^="/kumbh-mela-2027/plan-my-trip/"]' +
      ':not([href$="#trip-budget"])');
    if (link) {
      var origin = /^(surat|ahmedabad|indore|hyderabad|bengaluru|delhi)$/.test(key) ? 'origin=' + key + '&' : '';
      if (document.documentElement.lang.startsWith("mr")) link.textContent = "प्रवासाचे पर्याय पाहा व मराठीत चौकशी करा";
      link.href = '/kumbh-mela-2027/plan-my-trip/?' + origin + 'lang=' + document.documentElement.lang.split('-')[0] + '#trip-enquiry';
    }
    return;
  }
  if (!key || input.value) return;
  var cities = JSON.parse(input.dataset.origins || '{}');
  if (Object.prototype.hasOwnProperty.call(cities, key)) input.value = cities[key];
})();
