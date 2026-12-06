(function () {
  if ('serviceWorker' in navigator) {
    var sw = (document.body && document.body.getAttribute('data-sw')) || 'sw.js';
    window.addEventListener('load', function () { navigator.serviceWorker.register(sw).catch(function () {}); });
  }

  var CYCLE_KEY = 'rosary-cycle';
  var CYCLES = {
    '15': { map: { 0: 'glorious', 1: 'joyful', 2: 'sorrowful', 3: 'glorious', 4: 'joyful', 5: 'sorrowful', 6: 'glorious' } },
    '20': { map: { 0: 'glorious', 1: 'joyful', 2: 'sorrowful', 3: 'glorious', 4: 'luminous', 5: 'sorrowful', 6: 'joyful' } }
  };
  var NAME = { joyful: 'Joyful', sorrowful: 'Sorrowful', glorious: 'Glorious', luminous: 'Luminous' };
  var SLUG = { joyful: 'annunciation', sorrowful: 'agony', glorious: 'resurrection', luminous: 'baptism' };

  function setToday(mode) {
    var m = (CYCLES[mode] || CYCLES['15']).map;
    var key = m[new Date().getDay()];
    var btn = document.getElementById('todayBtn');
    if (btn) { btn.setAttribute('href', 'mysteries/' + SLUG[key] + '.html'); btn.textContent = "Today's mysteries: the " + NAME[key]; }
    var ob = document.getElementById('openBtn');
    if (ob) { ob.setAttribute('href', 'mysteries/' + SLUG[key] + '.html'); }
  }
  function applyCycle(mode) {
    var cards = document.querySelectorAll('#sets .card');
    for (var i = 0; i < cards.length; i++) {
      var card = cards[i];
      var d = card.getAttribute('data-days-' + mode);
      if (d) { var sp = card.querySelector('.days'); if (sp) sp.textContent = d; }
      if (card.hasAttribute('data-luminous')) card.classList.toggle('dim', mode === '15');
    }
    var b15 = document.getElementById('cycle15'), b20 = document.getElementById('cycle20');
    if (b15 && b20) { b15.classList.toggle('active', mode === '15'); b20.classList.toggle('active', mode === '20'); }
    setToday(mode);
  }
  var b15 = document.getElementById('cycle15'), b20 = document.getElementById('cycle20');
  var saved = null; try { saved = localStorage.getItem(CYCLE_KEY); } catch (e) {}
  var mode = saved === '20' ? '20' : '15';
  if (b15 && b20) {
    applyCycle(mode);
    b15.addEventListener('click', function () { try { localStorage.setItem(CYCLE_KEY, '15'); } catch (e) {} applyCycle('15'); });
    b20.addEventListener('click', function () { try { localStorage.setItem(CYCLE_KEY, '20'); } catch (e) {} applyCycle('20'); });
  } else {
    setToday(mode);
  }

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

  var wake = null;
  function acquire() {
    try {
      if ('wakeLock' in navigator && !wake) {
        navigator.wakeLock.request('screen').then(function (w) { wake = w; w.addEventListener('release', function () { wake = null; }); }).catch(function () {});
      }
    } catch (e) {}
  }
  ['pointerdown', 'keydown', 'touchstart'].forEach(function (ev) { document.addEventListener(ev, acquire, { once: true, passive: true }); });
  document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible' && !wake) acquire(); });
})();
