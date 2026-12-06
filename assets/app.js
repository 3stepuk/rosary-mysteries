(function () {
  // Offline: register the service worker (path supplied per page)
  if ('serviceWorker' in navigator) {
    var sw = (document.body && document.body.getAttribute('data-sw')) || 'sw.js';
    window.addEventListener('load', function () {
      navigator.serviceWorker.register(sw).catch(function () {});
    });
  }

  // Hub: "Today's mysteries"
  var btn = document.getElementById('todayBtn');
  if (btn) {
    var map = { 0: 'glorious', 1: 'joyful', 2: 'sorrowful', 3: 'glorious', 4: 'luminous', 5: 'sorrowful', 6: 'joyful' };
    var name = { joyful: 'Joyful', sorrowful: 'Sorrowful', glorious: 'Glorious', luminous: 'Luminous' };
    var slug = { joyful: 'annunciation', sorrowful: 'agony', glorious: 'resurrection', luminous: 'baptism' };
    var key = map[new Date().getDay()];
    btn.setAttribute('href', 'mysteries/' + slug[key] + '.html');
    btn.textContent = "Today's mysteries: the " + name[key];
    var openBtn = document.getElementById('openBtn');
    if (openBtn) openBtn.setAttribute('href', 'mysteries/' + slug[key] + '.html');
  }

  // Keyboard navigation between mysteries
  var prev = document.getElementById('pagerPrev');
  var next = document.getElementById('pagerNext');
  if (prev && next) {
    document.addEventListener('keydown', function (e) {
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      var t = e.target && e.target.tagName;
      if (t && /^(INPUT|TEXTAREA|SELECT|BUTTON)$/.test(t)) return;
      if (e.key === 'ArrowLeft') { e.preventDefault(); location.href = prev.getAttribute('href'); }
      else if (e.key === 'ArrowRight') { e.preventDefault(); location.href = next.getAttribute('href'); }
    });
  }

  // Keep the screen awake while praying (Wake Lock API, needs HTTPS or localhost)
  var wake = null;
  function acquire() {
    try {
      if ('wakeLock' in navigator && !wake) {
        navigator.wakeLock.request('screen').then(function (w) {
          wake = w;
          w.addEventListener('release', function () { wake = null; });
        }).catch(function () {});
      }
    } catch (e) {}
  }
  ['pointerdown', 'keydown', 'touchstart'].forEach(function (ev) {
    document.addEventListener(ev, acquire, { once: true, passive: true });
  });
  document.addEventListener('visibilitychange', function () {
    if (document.visibilityState === 'visible' && !wake) acquire();
  });
})();
