(function () {
  'use strict';
  var root = document.documentElement;
  function on(sel, type, fn) { document.querySelectorAll(sel).forEach(function (el) { el.addEventListener(type, fn); }); }

  on('[data-theme-toggle]', 'click', function () {
    var next = root.dataset.theme === 'light' ? 'dark' : 'light';
    root.dataset.theme = next;
    try { localStorage.setItem('pawnai.theme', next); } catch (e) { /* this page only */ }
  });
  on('.navbar-burger', 'click', function () {
    var open = document.getElementById('nav').classList.toggle('is-active');
    this.classList.toggle('is-active', open);
    this.setAttribute('aria-expanded', open);
  });
  on('.gnav__toggle', 'click', function () {
    this.setAttribute('aria-expanded', this.parentNode.classList.toggle('is-open'));
  });

  // Screenshots open at full size.
  on('[data-zoom]', 'click', function (event) {
    if (event.ctrlKey || event.metaKey || event.shiftKey) return;
    event.preventDefault();
    var box = document.createElement('dialog');
    var img = document.createElement('img');
    box.className = 'zoom';
    img.src = this.href;
    img.alt = this.querySelector('img').alt;
    box.appendChild(img);
    box.addEventListener('click', function () { box.close(); });
    box.addEventListener('close', function () { box.remove(); });
    document.body.appendChild(box);
    box.showModal();
  });

  // Search over /index.json, loaded on first use.
  var box = document.getElementById('searchbox');
  var input = box.querySelector('input');
  var hits = box.querySelector('.searchbox__hits');
  var pages = null;
  function open() {
    if (box.open) return;
    box.showModal();
    input.select();
    if (!pages) fetch('/index.json').then(function (r) { return r.json(); }).then(function (d) { pages = d; run(); });
  }
  function score(p, words) {
    var total = 0;
    var t = p.t.toLowerCase(), d = p.d.toLowerCase(), c = p.c.toLowerCase();
    for (var i = 0; i < words.length; i++) {
      var s = (t.indexOf(words[i]) >= 0 ? 10 : 0) + (d.indexOf(words[i]) >= 0 ? 4 : 0) + (c.indexOf(words[i]) >= 0 ? 1 : 0);
      if (!s) return 0;
      total += s;
    }
    return total;
  }
  function run() {
    hits.textContent = '';
    var words = input.value.toLowerCase().split(/\s+/).filter(Boolean);
    if (!pages || !words.length) return;
    var found = pages.map(function (p) { return [score(p, words), p]; }).filter(function (x) { return x[0]; })
      .sort(function (a, b) { return b[0] - a[0]; }).slice(0, 12);
    found.forEach(function (x, i) {
      var li = document.createElement('li'), a = document.createElement('a'), k = document.createElement('small'), b = document.createElement('b'), s = document.createElement('span');
      a.href = x[1].u; k.textContent = x[1].k === 'guide' ? 'Guide' : 'Feature'; b.textContent = x[1].t; s.textContent = x[1].d;
      if (!i) a.className = 'is-on';
      a.append(k, b, s); li.append(a); hits.append(li);
    });
    if (!found.length) { var none = document.createElement('li'); none.className = 'none'; none.textContent = 'Nothing found.'; hits.append(none); }
  }
  input.addEventListener('input', run);
  box.querySelector('form').addEventListener('submit', function (event) {
    if (event.submitter) return; // Esc button closes
    event.preventDefault();
  });
  input.addEventListener('keydown', function (event) {
    var links = Array.prototype.slice.call(hits.querySelectorAll('a'));
    var at = links.findIndex(function (a) { return a.classList.contains('is-on'); });
    if (event.key === 'Enter') { event.preventDefault(); if (links[at]) location.href = links[at].href; }
    if (event.key === 'ArrowDown' || event.key === 'ArrowUp') {
      event.preventDefault();
      if (!links.length) return;
      links[at].classList.remove('is-on');
      at = (at + (event.key === 'ArrowDown' ? 1 : -1) + links.length) % links.length;
      links[at].classList.add('is-on');
      links[at].scrollIntoView({ block: 'nearest' });
    }
  });
  on('[data-search-open]', 'click', open);
  document.addEventListener('keydown', function (event) {
    var typing = /^(INPUT|TEXTAREA|SELECT)$/.test(event.target.tagName) || event.target.isContentEditable;
    if ((event.key === '/' && !typing) || (event.key === 'k' && (event.ctrlKey || event.metaKey))) { event.preventDefault(); open(); }
  });
})();
