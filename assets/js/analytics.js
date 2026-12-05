/* Public site identifier; production collection requires deployment and explicit visitor opt-in. */
(() => {
  'use strict';
  const SITE_CODE = 'olivierdreyer';
  const journalPages = new Set(['/journal/', '/journal/ai-investment/', '/journal/ai-adoption/', '/journal/better-decisions/', '/journal/ai-portfolio/']);
  const pages = new Set(['/', '/cv/', '/compass/', ...journalPages]);
  const page = location.pathname.replace(/index\.html$/, '');
  const key = 'od-analytics-preference-v1';
  if (location.protocol !== 'https:' || location.hostname !== 'olivierdreyer.com' ||
      !/^[a-z0-9][a-z0-9-]{0,62}$/.test(SITE_CODE)) return;
  const privacySignal = navigator.globalPrivacyControl === true ||
    navigator.doNotTrack === '1' || window.doNotTrack === '1';
  let choice = '', available = true, loading = false, counted = false;
  try { choice = localStorage.getItem(key) || ''; } catch (_) { available = false; }
  const campaigns = new Set(['linkedin', 'applications', 'networking']);
  const source = () => {
    const campaign = new URLSearchParams(location.search).get('utm_source');
    if (campaigns.has(campaign)) return campaign;
    try {
      const ref = new URL(document.referrer);
      return ref.origin === location.origin ? '' : ref.hostname;
    } catch (_) { return ''; }
  };
  const canCount = () => available && !privacySignal && choice === 'allow' && pages.has(page);
  const count = (data) => {
    const gc = window.goatcounter;
    if (!canCount() || !gc || typeof gc.url !== 'function' || typeof gc.filter !== 'function' ||
        (typeof gc.filter === 'function' && gc.filter())) return;
    // Use the documented URL builder to retain browser/bot hints, but never send
    // arbitrary query parameters or a full referring URL to the service.
    const raw = gc.url(data);
    if (!raw) return;
    const url = new URL(raw);
    if (url.origin !== 'https://' + SITE_CODE + '.goatcounter.com' || url.pathname !== '/count') return;
    url.searchParams.delete('q');
    fetch(url.href, {method: 'GET', mode: 'no-cors', credentials: 'omit',
      keepalive: true, referrerPolicy: 'no-referrer'}).catch(() => {});

  };
  function start() {
    if (!canCount() || loading) return;
    loading = true;
    window.goatcounter = {no_onload: true, no_events: true, path: page, referrer: source};
    const script = document.createElement('script');
    script.src = 'https://gc.zgo.at/count.js';
    script.setAttribute('data-goatcounter', 'https://' + SITE_CODE + '.goatcounter.com/count');
    script.referrerPolicy = 'no-referrer';
    script.async = true;
    script.onload = () => {
      if (!canCount() || counted) return;
      counted = true;
      count({path: page, title: document.title, referrer: source()});
    };
    script.onerror = () => { loading = false; script.remove(); };
    document.head.append(script);
  }
  const panel = document.createElement('section');
  panel.className = 'analytics-preferences';
  panel.setAttribute('aria-label', 'Website analytics preferences');
  const status = document.createElement('p');
  status.setAttribute('aria-live', 'polite');
  const allow = document.createElement('button');
  allow.type = 'button'; allow.textContent = 'Allow analytics';
  const decline = document.createElement('button');
  decline.type = 'button'; decline.textContent = 'Decline analytics';
  const details = document.createElement('a');
  details.href = '/privacy/'; details.textContent = 'Privacy information';
  const controls = document.createElement('div');
  controls.className = 'analytics-controls';
  controls.append(allow, decline, details);
  panel.append(status, controls);
  function render() {
    status.textContent = privacySignal ? 'Analytics are off because of your browser privacy preference.' :
      !available ? 'Analytics are off because your preference cannot be stored.' :
      choice === 'allow' ? 'Optional website statistics are enabled. You can change your choice at any time.' :
      choice === 'deny' ? 'Optional website analytics are off.' :
      'May I use optional visitor statistics to improve this website? No advertising or individual recruiter tracking.';
    allow.disabled = privacySignal || !available || choice === 'allow';
    decline.disabled = !available || choice === 'deny';
    const footer = document.querySelector('footer');
    const main = document.querySelector('main');
    const slot = document.getElementById('analytics-preferences-slot');
    if (!choice && !privacySignal && available && slot) slot.append(panel);
    else if (!choice && !privacySignal && available && main) main.before(panel);
    else if (footer) footer.before(panel);
    else document.body.append(panel);
  }
  function setChoice(value) {
    try { localStorage.setItem(key, value); choice = value; }
    catch (_) { available = false; choice = ''; }
    render(); start();
  }
  allow.addEventListener('click', () => setChoice('allow'));
  decline.addEventListener('click', () => setChoice('deny'));
  window.addEventListener('storage', e => {
    if (e.key === key || e.key === null) {
      choice = e.key === null ? '' : (e.newValue || ''); render(); start();
    }
  });
  document.addEventListener('click', e => {
    if (!canCount()) return;
    const link = e.target instanceof Element ? e.target.closest('a[href]') : null;
    if (!link) return;
    let event = '';
    if (link.protocol === 'mailto:') event = 'contact-email';
    else if (link.hostname === 'www.linkedin.com' || link.hostname === 'linkedin.com') event = 'linkedin-click';
    else if (link.origin === location.origin) {
      const target = link.pathname.replace(/index\.html$/, '');
      if (target === '/assets/Olivier-Dreyer-CV.pdf') event = 'cv-download-click';
      else if (target === '/cv/' && page !== target) event = 'cv-link-click';
      else if (target === '/compass/' && page !== target) event = 'compass-link-click';
      else if (journalPages.has(target) && page !== target) event = 'journal-link-click';
    }
    if (event) count({path: event, title: event, event: true, referrer: page});
  });
  render(); start();
})();
