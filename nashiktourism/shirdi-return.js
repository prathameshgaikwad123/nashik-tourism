// Only the visitor's estimates are used. No storage or network calls.
(function () {
  'use strict';
  var panel = document.getElementById('shirdi-return');
  if (!panel) return;
  var inputs = panel.querySelectorAll('input');
  var result = panel.querySelector('[role="status"]');
  var arrival = inputs[3];
  var stay = document.getElementById('shirdi-stay');
  function update() {
    if (stay) stay.hidden = true;
    if (!Array.prototype.every.call(inputs, function (el) { return el.validity.valid && (!el.required || Number.isFinite(el.valueAsNumber)); })) {
      result.textContent = 'Enter an arrival time, driving minutes and extra minutes to see your departure time.';
      return;
    }
    var duration = inputs[1].valueAsNumber + inputs[2].valueAsNumber;
    var start = inputs[0].valueAsNumber / 60000 - duration;
    if (start < 0) {
      result.textContent = 'These timings require leaving before the arrival day. Try a later arrival or plan an overnight stay.';
      if (stay) stay.hidden = false;
      return;
    }
    var hour = Math.floor(start / 60);
    result.textContent = 'Plan to leave Trimbakeshwar by ' + (hour % 12 || 12) + ':' +
      String(start % 60).padStart(2, '0') + (hour < 12 ? ' am' : ' pm') +
      ' IST. This estimate uses your inputs. Recheck traffic before you leave.';
    if (!arrival || !arrival.value) return;
    var windowMinutes = start - arrival.valueAsNumber / 60000;
    if (windowMinutes <= 0) {
      result.textContent = 'No time remains for a same-day visit. Try arriving in Trimbakeshwar earlier or returning to Shirdi later.';
      if (stay) stay.hidden = false;
      return;
    }
    result.textContent += ' Time in Trimbakeshwar including walks and queues: ' +
      Math.floor(windowMinutes / 60) + ' h ' + windowMinutes % 60 + ' min. Darshan is not guaranteed.';
  }
  panel.addEventListener('input', update);
  update();
  panel.hidden = false;
})();
