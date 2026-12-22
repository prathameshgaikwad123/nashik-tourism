// Only the visitor's estimates are used. No storage or network calls.
(function () {
  'use strict';
  var panel = document.getElementById('shirdi-return');
  if (!panel) return;
  var inputs = panel.querySelectorAll('input');
  var result = panel.querySelector('[role="status"]');
  function update() {
    if (!Array.prototype.every.call(inputs, function (el) { return el.validity.valid && Number.isFinite(el.valueAsNumber); })) {
      result.textContent = 'Enter an arrival time, driving minutes and extra minutes to see your departure time.';
      return;
    }
    var duration = inputs[1].valueAsNumber + inputs[2].valueAsNumber;
    var start = inputs[0].valueAsNumber / 60000 - duration;
    if (start < 0) {
      result.textContent = 'These timings require leaving before the arrival day. Try a later arrival or plan an overnight stay.';
      return;
    }
    var hour = Math.floor(start / 60);
    result.textContent = 'Plan to leave Trimbakeshwar by ' + (hour % 12 || 12) + ':' +
      String(start % 60).padStart(2, '0') + (hour < 12 ? ' am' : ' pm') +
      ' IST. This estimate uses your inputs. Recheck traffic before you leave.';
  }
  panel.addEventListener('input', update);
  update();
  panel.hidden = false;
})();
