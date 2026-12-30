// ValaisIT.ch — visitor statistics (Google Analytics 4), only with the visitor's consent.
// Nothing is loaded from Google and no cookie is set before the visitor says yes.
// The answer is kept in the browser (localStorage). The button on the legal page
// (data-consent-open) shows the question again, so that a yes can be taken back.
(function () {
  var ID = 'G-DBKCPSHXSP';
  var KEY = 'valaisit-statistics';                       // 'yes' or 'no'
  var LIVE = location.hostname === 'valaisit.ch';        // a local preview is never counted

  var TEXTS = {
    de: {
      label: 'Besucherstatistik',
      text: 'Darf ich mit Google Analytics zählen, wie diese Webseite genutzt wird? Dafür werden Cookies gesetzt.',
      more: 'Mehr dazu', link: 'impressum.html#statistik', yes: 'Ja, gern', no: 'Nein, danke'
    },
    fr: {
      label: 'Statistiques de visite',
      text: 'Puis-je mesurer l’utilisation de ce site avec Google Analytics\u202f? Des cookies seront alors déposés.',
      more: 'En savoir plus', link: 'mentions-legales.html#statistiques', yes: 'Oui, volontiers', no: 'Non, merci'
    },
    en: {
      label: 'Visitor statistics',
      text: 'May I use Google Analytics to measure how this website is used? This sets cookies.',
      more: 'Find out more', link: 'legal-notice.html#statistics', yes: 'Yes, that’s fine', no: 'No, thanks'
    }
  };
  var t = TEXTS[document.documentElement.lang.slice(0, 2)] || TEXTS.de;
  var banner = null;
  var loaded = false;
  var answer = null;
  try { answer = localStorage.getItem(KEY); } catch (e) {}   // storage may be blocked: ask again next time

  function gtag() { window.dataLayer.push(arguments); }

  function start() {
    window['ga-disable-' + ID] = false;
    if (loaded || !LIVE) return;
    loaded = true;
    window.dataLayer = window.dataLayer || [];
    gtag('consent', 'default', {
      analytics_storage: 'granted', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied'
    });
    gtag('js', new Date());
    gtag('config', ID, {
      allow_google_signals: false,
      allow_ad_personalization_signals: false,
      cookie_expires: 395 * 24 * 60 * 60                 // 13 months, as the legal page says
    });
    var script = document.createElement('script');
    script.async = true;
    script.src = 'https://www.googletagmanager.com/gtag/js?id=' + ID;
    document.head.appendChild(script);
  }

  function stop() {
    window['ga-disable-' + ID] = true;
    document.cookie.split(';').forEach(function (pair) {
      var name = pair.split('=')[0].trim();
      if (!/^_ga(_|$)/.test(name)) return;
      ['', '; domain=' + location.hostname, '; domain=.' + location.hostname].forEach(function (domain) {
        document.cookie = name + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/' + domain;
      });
    });
  }

  function count(name) {
    if (loaded && answer === 'yes') gtag('event', name);
  }

  function close() {
    banner.remove();
    banner = null;
    document.body.style.paddingBottom = '';
  }

  function choose(value) {
    answer = value;
    try { localStorage.setItem(KEY, value); } catch (e) {}
    close();
    if (value === 'yes') start(); else stop();
  }

  function make(tag, className, text) {
    var el = document.createElement(tag);
    if (className) el.className = className;
    if (text) el.textContent = text;
    return el;
  }

  function ask() {
    if (banner) return;
    banner = make('section', 'consent');
    banner.setAttribute('aria-label', t.label);
    var text = make('p', '', t.text + ' ');
    var more = make('a', '', t.more);
    more.href = t.link;
    text.appendChild(more);
    var buttons = make('div', 'consent-buttons');
    // Same look for both answers: neither is pushed.
    [['no', t.no], ['yes', t.yes]].forEach(function (pair) {
      var button = make('button', 'btn btn-line', pair[1]);
      button.type = 'button';
      button.addEventListener('click', function () { choose(pair[0]); });
      buttons.appendChild(button);
    });
    banner.appendChild(text);
    banner.appendChild(buttons);
    document.body.insertBefore(banner, document.body.firstChild);   // first for keyboard and screen reader
    document.body.style.paddingBottom = (banner.offsetHeight + 24) + 'px';   // the footer stays reachable
  }

  document.querySelectorAll('[data-consent-open]').forEach(function (button) {
    button.hidden = false;
    button.addEventListener('click', function () {
      ask();
      banner.querySelector('button').focus();
    });
  });

  // What matters here: who gets in touch, and how. Only the kind of contact is counted, never its content.
  document.addEventListener('click', function (event) {
    var link = event.target.closest && event.target.closest('a[href]');
    if (!link) return;
    var href = link.getAttribute('href');
    if (href.indexOf('tel:') === 0) count('contact_phone');
    else if (href.indexOf('https://wa.me/') === 0) count('contact_whatsapp');
    else if (href.indexOf('mailto:') === 0) count('contact_email');
  });
  document.addEventListener('contact-sent', function () { count('contact_form'); });

  if (answer === 'yes') start();
  else if (answer !== 'no') ask();
})();
