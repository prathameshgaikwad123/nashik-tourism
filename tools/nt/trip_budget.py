"""The quote-based budget calculator embedded in the existing trip enquiry page.

No rate dataset: confirmed Kumbh tariffs are not available. Visitors supply
their own all-in quotes; empty required prices are never assumed to be zero.
"""
CSS = """
    .budget-tool { border: 1px solid var(--border-strong); border-radius: var(--r-lg); background: #fff; padding: clamp(16px,3vw,28px); margin: 0 0 var(--s-6); }
    .budget-tool[hidden], .budget-tool [hidden] { display: none !important; }
    .budget-tool h2 { margin: 0 0 var(--s-2); }
    .budget-tool h3 { margin: var(--s-4) 0 var(--s-2); font-size: 1rem; }
    .budget-tool .budget-note { color: var(--stone-ink); font-size: 0.93rem; margin: 0 0 var(--s-4); }
    .budget-tool .budget-layout { display: grid; gap: var(--s-5); }
    @media (min-width: 900px) { .budget-tool .budget-layout { grid-template-columns: minmax(0,1.25fr) minmax(0,1fr); align-items: start; } }
    .budget-tool .budget-grid { display: grid; grid-template-columns: repeat(2,minmax(0,1fr)); gap: var(--s-3); }
    .budget-tool .field { min-width: 0; display: grid; gap: 5px; margin-bottom: var(--s-3); }
    .budget-tool label { font-size: 0.9rem; font-weight: 700; color: var(--ink); line-height: 1.4; }
    .budget-tool input { min-width: 0; width: 100%; min-height: 48px; padding: 0 var(--s-3); border: 1.5px solid var(--border-strong); border-radius: var(--r-md); background: #fff; font: inherit; color: var(--ink); }
    .budget-tool input:focus-visible, .budget-tool button:focus-visible { outline: 3px solid var(--focus); outline-offset: 2px; }
    .budget-tool .budget-summary { background: var(--stone); padding: var(--s-4); border-radius: var(--r-md); min-width: 0; }
    .budget-tool .budget-summary h3 { margin: 0 0 var(--s-3); }
    .budget-tool dl { margin: 0 0 var(--s-3); }
    .budget-tool dl div { display: flex; flex-wrap: wrap; gap: 4px 12px; justify-content: space-between; padding: 8px 0; border-bottom: 1px solid var(--border-strong); }
    .budget-tool dd { font-variant-numeric: tabular-nums; margin: 0; overflow-wrap: anywhere; }
    .budget-tool .budget-total { font-weight: 800; color: var(--ink); font-size: 1.1rem; }
    .budget-tool .budget-actions { display: flex; flex-wrap: wrap; align-items: center; gap: var(--s-3); }
    .budget-tool .budget-actions button { white-space: normal; }
    .budget-tool .budget-error { color: #8f3b0e; font-weight: 700; }
    @media (max-width: 380px) { .budget-tool .budget-grid { grid-template-columns: minmax(0,1fr); } }
"""
HTML = """
<section class="budget-tool" id="trip-budget" aria-labelledby="trip-budget-h" hidden>
  <h2 id="trip-budget-h">Kumbh trip budget calculator</h2>
  <p class="budget-note">Estimate your group's costs with accommodation, food and transport quotes you have received. Confirmed 2027 Kumbh prices are not available here. No market rate or price forecast is pre-filled. Enter 0 only for a cost you know is free or not needed.</p>
  <div class="budget-layout">
    <form id="tripBudgetForm" aria-label="Trip budget calculator">
      <h3>Trip details</h3>
      <div class="budget-grid">
        <div class="field"><label for="tb-people">Travellers</label><input id="tb-people" type="number" min="1" max="200" step="1" value="2" required inputmode="numeric" /></div>
        <div class="field"><label for="tb-days">Days in Nashik</label><input id="tb-days" type="number" min="1" max="90" step="1" value="3" required inputmode="numeric" /></div>
        <div class="field"><label for="tb-nights">Nights</label><input id="tb-nights" type="number" min="0" max="90" step="1" value="2" required inputmode="numeric" /></div>
        <div class="field"><label for="tb-rooms">Rooms / paid beds</label><input id="tb-rooms" type="number" min="0" max="200" step="1" value="1" required inputmode="numeric" /></div>
      </div>
      <h3>Your quoted costs (₹, including taxes)</h3>
      <div class="budget-grid">
        <div class="field"><label for="tb-stay">Per room / bed per night</label><input id="tb-stay" type="number" min="0" max="1000000" step="1" required inputmode="numeric" /></div>
        <div class="field"><label for="tb-food">Food per person per day</label><input id="tb-food" type="number" min="0" max="1000000" step="1" required inputmode="numeric" /></div>
        <div class="field"><label for="tb-transport">Local transport, entire group and trip</label><input id="tb-transport" type="number" min="0" max="1000000" step="1" required inputmode="numeric" /></div>
        <div class="field"><label for="tb-extras">Other costs, entire group (optional)</label><input id="tb-extras" type="number" min="0" max="1000000" step="1" inputmode="numeric" /></div>
      </div>
      <p class="budget-note">If meals are included with your stay, enter only additional food costs. Include return local fares in transport. Travel to and from Nashik is not included.</p>
      <p class="budget-error" id="tb-error" role="alert" hidden></p>
      <div class="budget-actions"><button class="btn btn-primary" type="submit">Calculate my budget</button><button class="btn btn-outline" type="reset">Reset</button></div>
    </form>
    <div class="budget-summary" aria-labelledby="tb-summary-h">
      <h3 id="tb-summary-h">Your estimated cost</h3>
      <p id="tb-status" role="status" aria-live="polite">Enter your quotes to calculate an estimate.</p>
      <dl id="tb-breakdown" hidden>
        <div><dt>Stay</dt><dd id="tb-out-stay"></dd></div>
        <div><dt>Food</dt><dd id="tb-out-food"></dd></div>
        <div><dt>Local transport</dt><dd id="tb-out-transport"></dd></div>
        <div><dt>Other costs</dt><dd id="tb-out-extras"></dd></div>
        <div class="budget-total"><dt>Group total</dt><dd id="tb-total"></dd></div>
        <div><dt>Average per person</dt><dd id="tb-per-person"></dd></div>
      </dl>
      <button type="button" class="btn btn-primary" id="tb-use" hidden>Use this budget in my enquiry</button>
      <p class="budget-note">An estimate based only on what you enter, not a booking quote or availability check. Values stay on this page until you choose to use the enquiry form.</p>
    </div>
  </div>
</section>
<noscript><p class="prose">The interactive budget calculator needs JavaScript. You can still send the enquiry below.</p></noscript>
"""
