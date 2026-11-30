/* jump-to.js — "Jump to" dropdown for phones (#22).
   Traders and Encyclopedia hide their side menu below 780px. This builds a
   dropdown from that same menu (#sidebarNav: .sidebar-category headings become
   groups, .nav-pill links become options), so it never drifts from the menu.
   Shown only below 780px (styles in ../styles/site.css). */
(function () {
  // Height of the sticky bars above the dropdown: the site header, plus the
  // Encyclopedia's search bar where there is one.
  function stickyTop() {
    var h = 0;
    ['header', '.search-bar'].forEach(function (q) {
      var e = document.querySelector(q);
      if (e && getComputedStyle(e).display !== 'none') h += e.offsetHeight;
    });
    return h;
  }

  function build() {
    var nav = document.getElementById('sidebarNav');
    var main = document.querySelector('main.container');
    if (!nav || !main || document.getElementById('jumpTo')) return;

    var wrap = document.createElement('div');
    wrap.className = 'jump-wrap';
    var label = document.createElement('label');
    label.setAttribute('for', 'jumpTo');
    label.textContent = 'Jump to';
    var sel = document.createElement('select');
    sel.id = 'jumpTo';
    var first = document.createElement('option');
    first.value = '';
    first.textContent = 'Choose a section…';
    sel.appendChild(first);

    var group = null;
    Array.prototype.forEach.call(nav.children, function (n) {
      if (n.classList.contains('sidebar-category')) {
        group = document.createElement('optgroup');
        group.label = n.textContent.trim();
        sel.appendChild(group);
      } else if (n.tagName === 'A' && (n.getAttribute('href') || '').charAt(0) === '#') {
        var o = document.createElement('option');
        o.value = n.getAttribute('href').slice(1);
        o.textContent = n.textContent.replace(/\s+/g, ' ').trim();
        (group || sel).appendChild(o);
      }
    });

    sel.addEventListener('change', function () {
      var t = sel.value && document.getElementById(sel.value);
      if (!t) return;
      var offset = stickyTop() + wrap.offsetHeight + 8;
      var y = t.getBoundingClientRect().top + window.pageYOffset - offset;
      window.scrollTo({ top: y, behavior: 'smooth' });
      if (history.replaceState) history.replaceState(null, '', '#' + sel.value);
    });

    wrap.appendChild(label);
    wrap.appendChild(sel);
    main.insertBefore(wrap, main.firstChild);

    // Sit just under the sticky bars
    function place() { wrap.style.top = stickyTop() + 'px'; }
    place();
    window.addEventListener('resize', place);

    // Keep the dropdown on the section being read (placeholder above the first)
    var ids = Array.prototype.map.call(sel.querySelectorAll('option'), function (o) { return o.value; }).filter(Boolean);
    var ticking = false;
    function sync() {
      ticking = false;
      if (getComputedStyle(wrap).display === 'none') return;
      var line = stickyTop() + wrap.offsetHeight + 24, current = '';
      ids.forEach(function (id) {
        var t = document.getElementById(id);
        if (t && t.getBoundingClientRect().top <= line) current = id;
      });
      if (sel.value !== current) sel.value = current;
    }
    window.addEventListener('scroll', function () {
      if (!ticking) { ticking = true; requestAnimationFrame(sync); }
    }, { passive: true });
    sync();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', build);
  else build();
})();
