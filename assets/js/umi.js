// UMI Stuttgart – kleines Skript: Menü auf dem Handy, Platzhalter-Knöpfe
(function () {
  var t = document.querySelector('.menu-toggle');
  var n = document.getElementById('hauptmenue');
  if (t && n) {
    t.addEventListener('click', function () {
      var open = n.classList.toggle('open');
      t.setAttribute('aria-expanded', open ? 'true' : 'false');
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
  document.addEventListener('click', function (e) {
    if (!e.target.closest('.dd')) document.querySelectorAll('.dd.open').forEach(function (o) { o.classList.remove('open'); o.firstChild.setAttribute('aria-expanded', 'false'); });
  });
  // Knöpfe, deren Ziel noch fehlt (z. B. Gutschein-Shop), lösen nichts aus
  document.querySelectorAll('a[aria-disabled="true"]').forEach(function (a) {
    a.addEventListener('click', function (e) { e.preventDefault(); });
  });
})();

// Gutschein mit Wunschbetrag (ab 500 €): Betrag merken, damit die Danke-Seite ihn auf den Gutschein setzt, und bei Stripe vorbelegen
function umiWunsch(f){
  var v=parseInt(f.betrag.value,10);
  if(!(v>=500)){f.betrag.focus();return false;}
  try{localStorage.setItem('umi_gutschein',JSON.stringify({w:'500',b:String(v),m:f.dataset.motiv,t:Date.now()}));}catch(e){}
  location.href=f.dataset.url+'?client_reference_id='+encodeURIComponent(f.dataset.ref)+'&__prefilled_amount='+(v*100);
  return false;
}
