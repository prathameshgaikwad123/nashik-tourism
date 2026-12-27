// Section links, including incoming links from search and saved bookmarks,
// should expose their destination without requiring a second tap.
(() => {
  function reveal(hash) {
    if (!hash || hash === "#") return;
    let target;
    try { target = document.getElementById(decodeURIComponent(hash.slice(1))); }
    catch { return; }
    if (!target) return;
    const panel = target.closest("section.k-sec")?.querySelector(":scope > .inner > details.hub-panel");
    if (panel) panel.open = true;
    for (let n = target; n; n = n.parentElement) {
      if (n.tagName === "DETAILS") n.open = true;
    }
    if (panel || target.closest("details") || target.matches(".k-sec, #find-a-stay")) {
      // Some browsers ignore scroll-margin on fragment navigation.
      requestAnimationFrame(() => {
        const offset = parseFloat(getComputedStyle(target).scrollMarginTop) || 0;
        window.scrollTo({top: window.scrollY + target.getBoundingClientRect().top - offset});
      });
    }
  }
  window.addEventListener("hashchange", () => reveal(location.hash));
  document.addEventListener("click", e => {
    const a = e.target.closest('a[href^="#"]');
    if (a && a.hash && a.hash === location.hash && !e.defaultPrevented && !e.ctrlKey && !e.metaKey && !e.shiftKey && !e.altKey) {
      e.preventDefault();
      reveal(a.hash);
    }
  });
  reveal(location.hash);
})();
