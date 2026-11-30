// Nimmt eine Seite für den Website-Showcase auf (Playwright, Chromium, vorinstalliert im Cloud-Container).
// Aufruf: node showcase_capture.js URL AUSGABE_PREFIX [--breite 1440] [--hoehe 900] [--dsf 2] [--max 14000]
// Schreibt AUSGABE_PREFIX-NN.png (Ausschnitte der ganzen Seite, von oben nach unten) und AUSGABE_PREFIX.json.
// Regeln: nie Tracking zustimmen (nur „ablehnen“ oder „nur notwendige“ anklicken, sonst Banner ausblenden), nie
// Formulare absenden oder andere Knöpfe drücken, fixierte Elemente nur einmal, Bewertungs-Widgets Dritter ausblenden.
const { chromium } = require('playwright');

const args = process.argv.slice(2);
const url = args[0];
const prefix = args[1];
const opt = (name, def) => { const i = args.indexOf('--' + name); return i > -1 ? Number(args[i + 1]) : def; };
const W = opt('breite', 1440), H = opt('hoehe', 900), DSF = opt('dsf', 2), MAX = opt('max', 14000);
const fs = require('fs');

const DECLINE = /^(?:alle\s+)?ablehnen$|^nur\s+(?:technisch\s+)?(?:notwendige|essenzielle|essentielle|erforderliche)(?:\s+cookies)?(?:\s+(?:akzeptieren|zulassen|erlauben|verwenden|speichern))?$|^(?:nicht\s+zustimmen|weiter\s+ohne\s+(?:zustimmung|einwilligung|cookies)|reject\s+all|decline|necessary\s+only|only\s+necessary)$/i;
const CONSENT_SEL = ['#usercentrics-root', '#CybotCookiebotDialog', '#onetrust-consent-sdk', '.cc-window', '.cc-banner',
  '#cookie-notice', '#cookie-law-info-bar', '.cky-consent-container', '#cmplz-cookiebanner-container', '.cmplz-cookiebanner',
  '[id*="cookie" i][class*="banner" i]', '[class*="cookie-banner" i]', '[class*="cookiebanner" i]', '[class*="consent" i]',
  '[id*="consent" i]', '[aria-label*="cookie" i]', '[aria-label*="Einwilligung" i]', '[class*="CookieConsent" i]',
  '#borlabs-cookie', '.borlabs-cookie', '#BorlabsCookieBox', '.klaro', '#klaro'];

(async () => {
  const out = { url, ok: false, cookie: 'keiner', ausgeblendet: { fixiert: 0, bewertungen: 0, banner: 0 }, fehler: [] };
  const browser = await chromium.launch();
  try {
    const context = await browser.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: DSF, locale: 'de-DE',
      timezoneId: 'Europe/Berlin', reducedMotion: 'reduce', colorScheme: 'light' });
    const page = await context.newPage();
    const resp = await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
    out.status = resp ? resp.status() : null;
    out.final_url = page.url();
    await page.waitForLoadState('networkidle', { timeout: 20000 }).catch(() => out.fehler.push('networkidle-Timeout'));
    await page.waitForTimeout(1200);

    // Cookie-Banner: nur ablehnen bzw. nur notwendige; nie zustimmen
    const clicked = await page.evaluate((src) => {
      const re = new RegExp(src.source, src.flags);
      const cands = [...document.querySelectorAll('button, a, [role="button"], input[type="button"]')];
      for (const el of cands) {
        const t = (el.innerText || el.value || el.getAttribute('aria-label') || '').replace(/\s+/g, ' ').trim();
        const r = el.getBoundingClientRect();
        const st = getComputedStyle(el);
        if (t && re.test(t) && r.width > 0 && r.height > 0 && st.visibility !== 'hidden' && !el.closest('form[action]')) {
          el.click();
          return t;
        }
      }
      return null;
    }, { source: DECLINE.source, flags: DECLINE.flags });
    if (clicked) { out.cookie = 'abgelehnt: ' + clicked; await page.waitForTimeout(800); }

    // Langsam bis zum Ende scrollen, damit nachladende Bilder erscheinen
    await page.evaluate(async () => {
      const step = Math.max(300, Math.floor(window.innerHeight * 0.6));
      for (let y = 0; y < document.documentElement.scrollHeight; y += step) {
        window.scrollTo(0, y);
        await new Promise(r => setTimeout(r, 180));
      }
      window.scrollTo(0, document.documentElement.scrollHeight);
      await new Promise(r => setTimeout(r, 600));
      window.scrollTo(0, 0);
    });
    await page.waitForLoadState('networkidle', { timeout: 15000 }).catch(() => {});
    await page.evaluate(async () => {
      const imgs = [...document.images].filter(i => !i.complete);
      await Promise.race([Promise.all(imgs.map(i => new Promise(r => { i.onload = i.onerror = r; }))),
        new Promise(r => setTimeout(r, 8000))]);
    });

    // Aufräumen: Animationen aus, Einblendungen sichtbar, fixierte Elemente einmal, Banner und Bewertungen weg
    const info = await page.evaluate((consentSel) => {
      const res = { fixiert: 0, bewertungen: 0, banner: 0, eingeblendet: 0 };
      const style = document.createElement('style');
      // content-visibility: auto lässt Bereiche außerhalb des Bildschirms leer: für die Aufnahme alles zeichnen
      style.textContent = '*,*::before,*::after{animation-duration:0s!important;animation-delay:0s!important;' +
        'transition:none!important;scroll-behavior:auto!important;caret-color:transparent!important;' +
        'content-visibility:visible!important;contain-intrinsic-size:none!important}';
      document.head.appendChild(style);
      const hide = (el) => { el.style.setProperty('display', 'none', 'important'); };
      for (const sel of consentSel) {
        for (const el of document.querySelectorAll(sel)) {
          const cs = getComputedStyle(el);
          if ((cs.position === 'fixed' || cs.position === 'sticky' || el.id === 'usercentrics-root') && el !== document.body) {
            hide(el); res.banner++;
          }
        }
      }
      const REVIEW = /(^|[-_\s])(reviews?|testimonials?|bewertung(en)?|rezension(en)?|kundenstimmen?|trustindex|ti-widget|elfsight|eapps|provenexpert|google-reviews?)([-_\s]|$)/i;
      for (const el of document.querySelectorAll('[class], [id], iframe')) {
        const key = `${el.id || ''} ${typeof el.className === 'string' ? el.className : ''} ${el.tagName === 'IFRAME' ? el.src : ''}`;
        if (REVIEW.test(key) && el !== document.body && el.tagName !== 'MAIN' && el.getBoundingClientRect().height < 2500) {
          hide(el); res.bewertungen++;
        }
      }
      const HEAD = /kundenstimmen|bewertungen|rezensionen|was (unsere |meine )?(kunden|gäste|kundinnen) sagen|testimonials|google[- ]bewertungen|erfahrungen unserer/i;
      for (const h of document.querySelectorAll('h1, h2, h3, h4')) {
        if (HEAD.test(h.innerText || '')) {
          const box = h.closest('section') || h.parentElement;
          if (box && box !== document.body && box.tagName !== 'MAIN' && box.getBoundingClientRect().height < 2500) {
            hide(box); res.bewertungen++;
          }
        }
      }
      // Fixierte Elemente: oben über die ganze Breite (Header) bleibt einmal am Seitenanfang, alles andere weg
      for (const el of document.querySelectorAll('body *')) {
        const cs = getComputedStyle(el);
        if (cs.position !== 'fixed' && cs.position !== 'sticky') continue;
        const r = el.getBoundingClientRect();
        if (cs.position === 'sticky') { el.style.setProperty('position', 'relative', 'important'); el.style.setProperty('top', 'auto', 'important'); continue; }
        if (r.top <= 10 && r.width >= window.innerWidth * 0.5 && r.height < window.innerHeight * 0.4) {
          el.style.setProperty('position', 'absolute', 'important');
          el.style.setProperty('top', `${r.top + window.scrollY}px`, 'important');
        } else if (r.width > 0 && r.height > 0) {
          el.style.setProperty('visibility', 'hidden', 'important'); res.fixiert++;
        }
      }
      // Einblend-Animationen: im Fluss liegende, unsichtbare Elemente sichtbar machen (keine Menüs, Dialoge, Overlays)
      const SKIP = /dropdown|menu|modal|dialog|tooltip|popover|drawer|overlay|offcanvas|toast|lightbox|sr-only/i;
      for (const el of document.querySelectorAll('body *')) {
        const cs = getComputedStyle(el);
        if (parseFloat(cs.opacity) > 0.05 || cs.display === 'none' || cs.visibility === 'hidden') continue;
        if (cs.position === 'absolute' || cs.position === 'fixed' || el.closest('[inert], [aria-hidden="true"], nav')) continue;
        const key = `${el.id || ''} ${typeof el.className === 'string' ? el.className : ''} ${el.getAttribute('role') || ''}`;
        const r = el.getBoundingClientRect();
        if (SKIP.test(key) || r.width < 2 || r.height < 2) continue;
        el.style.setProperty('opacity', '1', 'important');
        el.style.setProperty('transform', 'none', 'important');
        res.eingeblendet++;
      }
      return res;
    }, CONSENT_SEL);
    Object.assign(out.ausgeblendet, info);
    if (out.cookie === 'keiner' && info.banner) out.cookie = 'ausgeblendet';
    await page.waitForTimeout(500);

    // Farben: theme-color, Knöpfe, Header
    Object.assign(out, await page.evaluate(() => {
      const meta = [...document.querySelectorAll('meta[name="theme-color"]')];
      const light = meta.find(m => !/dark/.test(m.media || '')) || meta[0];
      // Jede CSS-Farbe (auch oklch, color()) über ein Canvas-Pixel nach sRGB umrechnen
      const cv = document.createElement('canvas'); cv.width = cv.height = 1;
      const ctx = cv.getContext('2d', { willReadFrequently: true });
      const rgb = (css) => {
        if (!css || css === 'transparent') return null;
        ctx.clearRect(0, 0, 1, 1); ctx.fillStyle = '#000'; ctx.fillStyle = css; ctx.fillRect(0, 0, 1, 1);
        const d = ctx.getImageData(0, 0, 1, 1).data;
        return d[3] > 150 ? `${d[0]},${d[1]},${d[2]}` : null;
      };
      const counts = {};
      for (const el of document.querySelectorAll('a, button, [role="button"]')) {
        const r = el.getBoundingClientRect();
        if (r.width * r.height < 1200 || r.top > window.innerHeight * 3 || r.width > window.innerWidth * 0.6) continue;
        const c = rgb(getComputedStyle(el).backgroundColor);
        if (c) counts[c] = (counts[c] || 0) + r.width * r.height;
      }
      const header = document.querySelector('header') || document.querySelector('nav');
      const headerColor = header ? rgb(getComputedStyle(header).backgroundColor) : null;
      return {
        title: document.title, theme_color: light ? light.content : null,
        knopf_farben: Object.entries(counts).sort((a, b) => b[1] - a[1]).slice(0, 6).map(([c, a]) => ({ rgb: c, flaeche: Math.round(a) })),
        header_farbe: headerColor, theme_rgb: light ? rgb(light.content) : null,
        seiten_hoehe: Math.ceil(Math.max(document.documentElement.scrollHeight, document.body.scrollHeight)),
      };
    }));

    // Ausschnitte von oben nach unten (bei sehr langen Seiten: Anfang bis MAX und das Ende)
    const total = out.seiten_hoehe;
    const ranges = total <= MAX ? [[0, total]] : [[0, MAX], [Math.max(MAX, total - 2600), total]];
    out.bereiche = ranges;
    out.dateien = [];
    let n = 0;
    for (const [from, to] of ranges) {
      for (let y = from; y < to; y += 3000) {
        const h = Math.min(3000, to - y);
        const file = `${prefix}-${String(n++).padStart(2, '0')}.png`;
        await page.screenshot({ path: file, fullPage: true, clip: { x: 0, y, width: W, height: h }, animations: 'disabled' });
        out.dateien.push({ datei: file, y, hoehe: h });
      }
    }
    out.ok = out.status !== null && out.status < 400;
  } catch (err) {
    out.fehler.push(String(err && err.message || err));
  } finally {
    await browser.close();
    fs.writeFileSync(`${prefix}.json`, JSON.stringify(out, null, 1));
    console.log(JSON.stringify({ ok: out.ok, status: out.status, cookie: out.cookie, hoehe: out.seiten_hoehe, fehler: out.fehler }));
  }
})();
