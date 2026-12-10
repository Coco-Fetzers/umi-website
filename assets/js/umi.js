// UMI Stuttgart – kleines Skript: Menü auf dem Handy, Platzhalter-Knöpfe
(function () {
  var t = document.querySelector('.menu-toggle');
  var n = document.getElementById('hauptmenue');
  if (t && n) {
    t.addEventListener('click', function () {
      var open = n.classList.toggle('open');
      t.setAttribute('aria-expanded', open ? 'true' : 'false');
      t.closest('.site-header').classList.toggle('menu-open', open);
    });
  }
  // Ausklappmenüs: Klick öffnet/schließt (Handy, Touch, Tastatur)
  document.querySelectorAll('.dd-btn').forEach(function (b) {
    b.addEventListener('click', function () {
      var dd = b.parentNode, open = !dd.classList.contains('open');
      document.querySelectorAll('.dd.open').forEach(function (o) { o.classList.remove('open'); o.firstChild.setAttribute('aria-expanded', 'false'); });
      if (open) { dd.classList.add('open'); b.setAttribute('aria-expanded', 'true'); }
    });
  });
  // Maus über ein Menü: alle anderen schließen (auch das zuletzt angeklickte)
  document.querySelectorAll('.dd').forEach(function (dd) {
    dd.addEventListener('mouseenter', function () {
      document.querySelectorAll('.dd').forEach(function (o) {
        if (o === dd) return;
        if (o.classList.contains('open')) { o.classList.remove('open'); o.firstChild.setAttribute('aria-expanded', 'false'); }
        if (o.contains(document.activeElement)) document.activeElement.blur();
      });
    });
  });
  document.addEventListener('click', function (e) {
    if (!e.target.closest('.dd')) document.querySelectorAll('.dd.open').forEach(function (o) { o.classList.remove('open'); o.firstChild.setAttribute('aria-expanded', 'false'); });
  });
  // Startseite: Kopfzeile über dem großen Foto durchsichtig, beim Scrollen hell
  var h = document.querySelector('.home .site-header');
  if (h) {
    var onScroll = function () { h.classList.toggle('scrolled', window.scrollY > 60); };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }
  // Knöpfe, deren Ziel noch fehlt (z. B. Gutschein-Shop), lösen nichts aus
  document.querySelectorAll('a[aria-disabled="true"]').forEach(function (a) {
    a.addEventListener('click', function (e) { e.preventDefault(); });
  });
})();

