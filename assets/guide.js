(function () {
  var beadsEl = document.getElementById('beads');
  var timerEl = document.getElementById('timer');
  var startEl = document.getElementById('startTimer');
  var resetEl = document.getElementById('reset');
  if (!beadsEl) return;

  var count = 0, beads = [];
  for (var i = 1; i <= 10; i++) {
    (function (idx) {
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'bead';
      b.setAttribute('aria-label', 'Hail Mary ' + idx);
      b.addEventListener('click', function () { setCount(idx === count ? idx - 1 : idx); });
      beadsEl.appendChild(b);
      beads.push(b);
    })(i);
  }

  function setCount(k) {
    count = Math.max(0, Math.min(10, k));
    beads.forEach(function (b, j) { b.classList.toggle('on', j < count); });
  }

  var t0 = null, elapsed = 0, ticker = null, running = false;
  function fmt(s) { var m = Math.floor(s / 60), x = s % 60; return m + ':' + (x < 10 ? '0' : '') + x; }
  function current() { return elapsed + (t0 ? Math.floor((Date.now() - t0) / 1000) : 0); }
  function tick() { if (timerEl) timerEl.textContent = fmt(current()); }
  function toggleTimer() {
    if (!startEl || !timerEl) return;
    if (running) {
      elapsed = current(); t0 = null; running = false;
      if (ticker) { clearInterval(ticker); ticker = null; }
      startEl.textContent = 'Resume';
    } else {
      t0 = Date.now(); running = true;
      ticker = setInterval(tick, 500);
      startEl.textContent = 'Pause';
    }
    tick();
  }
  if (startEl) startEl.addEventListener('click', toggleTimer);
  if (resetEl) resetEl.addEventListener('click', function () {
    setCount(0);
    if (ticker) { clearInterval(ticker); ticker = null; }
    t0 = null; elapsed = 0; running = false;
    if (timerEl) timerEl.textContent = '0:00';
    if (startEl) startEl.textContent = 'Start timer';
  });
  tick();
})();
