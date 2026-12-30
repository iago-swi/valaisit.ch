// ValaisIT.ch — contact form: send in the background, answer in place.
// Without JavaScript the form still works: contact.php then shows a plain confirmation page.
(function () {
  var form = document.querySelector('[data-contact-form]');
  if (!form || !window.fetch) return;

  var status = form.querySelector('.form-status');
  var button = form.querySelector('button[type="submit"]');

  function say(state, text) {
    status.dataset.state = state;
    status.textContent = text;
  }

  form.addEventListener('submit', function (event) {
    event.preventDefault();
    button.disabled = true;
    say('sending', form.dataset.sending);

    fetch(form.action, {
      method: 'POST',
      body: new FormData(form),
      headers: { 'Accept': 'application/json' }
    })
      .then(function (response) { return response.json(); })
      .then(function (result) {
        if (!result.ok) throw new Error('not sent');
        form.reset();
        say('ok', form.dataset.ok);
        document.dispatchEvent(new Event('contact-sent'));   // counted by consent.js, if the visitor agreed
      })
      .catch(function () { say('error', form.dataset.error); })
      .then(function () { button.disabled = false; });
  });
})();

// Character loops: each picture has a small button that pauses and restarts its loop,
// and a click on the picture does the same. Visitors who prefer reduced motion start
// with the loops paused, on the still picture, and can play them with the button.
(function () {
  var still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  document.querySelectorAll('.duo-figure').forEach(function (figure) {
    var video = figure.querySelector('video');
    var button = figure.querySelector('.loop-toggle');
    if (!video || !button) return;

    // The button shows what a click will do: pause while playing, play while paused.
    function show() {
      button.dataset.state = video.paused ? 'paused' : 'playing';
      button.setAttribute('aria-label', video.paused ? button.dataset.play : button.dataset.pause);
    }
    function toggle() {
      if (!video.paused) { video.pause(); return; }
      var started = video.play();
      if (started && started.catch) started.catch(function () {});   // the browser may refuse to play
    }

    if (still) { video.removeAttribute('autoplay'); video.pause(); }
    video.addEventListener('play', show);
    video.addEventListener('pause', show);
    video.addEventListener('click', toggle);
    button.addEventListener('click', toggle);
    button.hidden = false;
    show();
  });
})();
