// Druckfassung aller Seiten als PDF für die Prüfung durch das Praxisteam. Aufruf: node _quelle/druckfassung.js <ziel.pdf>
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const ROOT = '/home/user/umi-website', BASE = 'http://umi.test/umi-website/';
const GROUPS = [
 ['Start und Über uns', ['', 'ueber-uns/', 'praxis/', 'ihr-besuch/', 'terminvereinbarung/', 'kosten/', 'karriere-stellenangebote-jobs/']],
 ['UMI Medizin', ['medizin/', 'ganzheitliche-sprechstunde/', 'internistische-sprechstunde/', 'sub-health-syndrom/', 'energie-check/', 'long-covid-sprechstunde/', 'umweltmedizin/', 'darmgesundheit/', 'medizin/kinder/', 'labordiagnostik/']],
 ['Apherese und Therapien', ['inuspherese-zentrum-stuttgart/', 'medizin/help-apherese/', 'medizin/regenerationskuren/', 'ganzkoerperhyperthermie/']],
 ['UMI Longevity', ['longevity/', 'longevity/check/', 'longevity/supplement-analyse/', 'longevity/infusionen/', 'longevity/nad-infusion/', 'longevity/regenerationskuren/', 'longevity/apherese-reset/', 'longevity/pflanzenwissen/', 'longevity/preise/']],
 ['Gutscheine', ['gutscheine/', 'einloesen/', 'gutscheinbedingungen/']],
 ['Rechtliches', ['impressum/', 'datenschutzerklaerung-umi-stuttgart-gmbh/']],
];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1100, height: 900 } });
  await p.route('http://umi.test/**', route => {
    let u = decodeURIComponent(new URL(route.request().url()).pathname).replace('/umi-website/', '');
    let f = path.join(ROOT, u); if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
    if (!fs.existsSync(f)) return route.fulfill({ status: 404, body: '' });
    route.fulfill({ path: f });
  });
  const all = GROUPS.flatMap(g => g[1]);
  const found = fs.readdirSync(ROOT, { recursive: true }).filter(f => f.endsWith('index.html') && !f.startsWith('_') && !f.startsWith('.git')).map(f => f.replace(/index\.html$/, ''));
  const missing = found.filter(f => !all.includes(f) && f !== 'leistungen/' && f !== 'medizin/apherese-programm/'); if (missing.length) { console.log('MISSING', missing); GROUPS.push(['Weitere Seiten', missing]); }
  let sections = '', toc = '', n = 0, footer = '', menu = '';
  for (const [gname, pages] of GROUPS) {
    toc += `<h3>${gname}</h3><ol start="${n + 1}">`;
    for (const pg of pages) {
      n++;
      await p.goto(BASE + pg, { waitUntil: 'load' });
      const d = await p.evaluate(() => {
        document.querySelectorAll('details').forEach(x => x.open = true);
        document.querySelectorAll('.person .ph, .team-row img').forEach(e => { const x = document.createElement('div'); x.className = 'x-platz'; x.textContent = 'X'; e.replaceWith(x); });
        document.querySelectorAll('img').forEach(i => { const f = i.closest('figure, .hero-img, .foto-grid > *, .foto-band > *'); (f && !f.querySelector('h2,h3,p,ul')) ? f.remove() : i.remove(); });
        document.querySelectorAll('.foto-grid, .foto-band').forEach(e => { if (!e.textContent.trim()) e.remove(); });
        document.querySelectorAll('a[href]').forEach(a => a.setAttribute('href', a.href));
        const m = document.querySelector('main');
        m.querySelectorAll('script').forEach(s => s.remove());
        return { title: document.title, h1: (m.querySelector('h1') || {}).innerText || document.title, html: m.innerHTML,
                 foot: [...document.querySelector('footer').querySelectorAll('h1,h2,h3,h4,p,li,div.small,span.eyebrow')].filter(e=>!e.querySelector('p,li,h3,h4')).map(e=>'<p style="margin:2px 0">'+e.textContent.trim()+'</p>').join(''), nav: '<ul>'+[...document.querySelector('header').querySelectorAll('a, .dd-head, h4, strong')].map(a=>'<li>'+a.textContent.trim().replace(/\s+/g,' ')+'</li>').join('')+'</ul>' };
      });
      if (!footer) { footer = d.foot; menu = d.nav; }
      const url = 'umi-stuttgart.de/' + pg;
      const h1 = d.h1.split('\n')[0];
      toc += `<li><a href="#s${n}">${h1}</a> <span class="u">${url}</span></li>`;
      sections += `<section class="druckseite" id="s${n}"><div class="kopf"><span class="nr">${n}</span> <b>${h1}</b><br><span class="u">${url} · Seitentitel: ${d.title}</span></div>${d.html}</section>`;
    }
    toc += '</ol>';
  }
  const css = `
  @page { size: A4; margin: 12mm 12mm 14mm 12mm; }
  body { background:#fff !important; font-size: 13px; }
  .druckseite { break-before: page; }
  .kopf { border-bottom: 2px solid #2f3a40; margin: 0 0 12px; padding: 0 0 6px; font-size: 14px; }
  .kopf .nr { display:inline-block; background:#2f3a40; color:#fff; border-radius: 4px; padding: 1px 7px; margin-right: 6px; }
  .u { color:#777; font-size: 11px; word-break: break-all; }
  section, .bg-dark, .bg-white, .bg-soft, .bg-paper, .banner, .hero { background: #fff !important; padding-top: 10px !important; padding-bottom: 10px !important; min-height: 0 !important; }
  .bg-dark *, .hero * { color: #222 !important; }
  .wrap { max-width: none !important; padding: 0 !important; }
  img { max-height: 55mm !important; width: auto !important; max-width: 100% !important; break-inside: avoid; }
  .card, .box, .note, .stoff, tr { break-inside: avoid; }
  .person .ph img, .team-row img { width:100% !important; height:100% !important; max-height:none !important; object-fit:cover; }
  .x-platz { border: 1px solid #999; height: 14mm; display:flex; align-items:center; justify-content:center; font-size: 28px; color:#999; } .team { grid-template-columns: repeat(3, 1fr) !important; }
  .btn, .btns a { border: 1px solid #999 !important; background: #fff !important; color: #222 !important; }
  .faq details > div { display: block !important; }
  .faq summary::after { content: "" !important; }
  .grid.g3, .grid.g4 { grid-template-columns: 1fr 1fr 1fr !important; } .grid { gap: 10px !important; } .card, .box { padding: 12px !important; } section { padding-top: 6px !important; padding-bottom: 6px !important; } p, li { margin-top: 3px; margin-bottom: 3px; }
  h1 { font-size: 26px !important; } h2 { font-size: 20px !important; }
  .titel { text-align:left; } .titel h1 { font-size: 30px !important; margin-top: 30mm; }
  .toc ol { margin: 4px 0 12px; } .toc li { margin: 2px 0; } .toc h3 { margin: 14px 0 2px; }
  .hinweis { border: 1px solid #ccc; padding: 10px 12px; border-radius: 6px; margin-top: 16px; }
  `;
  const html = `<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><link rel="stylesheet" href="${BASE}assets/css/umi.css"><style>${css}</style></head><body>
  <section class="titel"><h1>Neue Website UMI Stuttgart<br>Prüffassung für das Praxisteam</h1>
  <p>Stand: ${new Date().toLocaleDateString('de-DE')} · Vorschau-Stand der Website, noch nicht öffentlich · ${n} Seiten</p>
  <div class="hinweis"><b>So prüfen Sie:</b> Jede Website-Seite beginnt auf einem neuen Blatt mit Nummer, Titel und Adresse. Anmerkungen bitte direkt neben oder zwischen die Texte schreiben. Bitte achten Sie besonders auf: fachliche Richtigkeit, Abläufe in der Praxis, Namen und Rollen, Preise und Leistungsumfang, Tippfehler. Aufklappbare Inhalte (Fragen und Antworten, Laborwerte) sind hier vollständig ausgedruckt. Bitte geben Sie Ihre Anmerkungen mit Ihrem Namen versehen zurück.</div>
  <p style="margin-top:14px">Name der prüfenden Person: ______________________________</p></section>
  <section class="toc druckseite"><h2>Inhalt</h2>${toc}<h3>Anhang</h3><ol start="${n + 1}"><li><a href="#menu">Menü und Fußzeile (auf jeder Seite gleich)</a></li></ol></section>
  ${sections}
  <section class="druckseite" id="menu"><div class="kopf"><span class="nr">${n + 1}</span> <b>Menü und Fußzeile</b><br><span class="u">erscheinen auf jeder Seite</span></div>
  <h2>Menü</h2><div class="menu-druck">${menu}</div><h2 style="margin-top:20px">Fußzeile</h2><div>${footer}</div></section>
  </body></html>`;
  fs.writeFileSync(path.join(ROOT, '_druck.html'), html);
  await p.goto(BASE + '_druck.html', { waitUntil: 'networkidle' });
  await p.addStyleTag({ content: `.menu-druck .dropdown, .menu-druck [class*=drop] { display:block !important; position: static !important; opacity:1 !important; visibility: visible !important; transform:none !important; box-shadow:none !important; } .menu-druck * { color:#222 !important; } .site-footer * { color:#222 !important; } .menu-druck nav, .menu-druck ul { display:block !important; }` });
  await p.emulateMedia({ media: 'print' });
  await p.pdf({ path: process.argv[2], format: 'A4', scale: 0.9, printBackground: true, displayHeaderFooter: true,
    headerTemplate: '<div style="font-size:8px;width:100%;padding:0 12mm;color:#888">UMI Stuttgart · Website-Prüffassung für das Praxisteam</div>',
    footerTemplate: '<div style="font-size:8px;width:100%;padding:0 12mm;color:#888;text-align:right">Blatt <span class="pageNumber"></span> von <span class="totalPages"></span></div>',
    margin: { top: '12mm', bottom: '12mm', left: '12mm', right: '12mm' } });
  fs.unlinkSync(path.join(ROOT, '_druck.html'));
  await b.close(); console.log('pages', n);
})();
