/* Visaku.net — interaksi ringan tanpa dependensi */
(function () {
  'use strict';
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var CFG = window.VISAKU || {};
  var BASE = CFG.base || '';
  var S = CFG.s || {};

  /* Header shadow */
  var header = $('.header');
  function onScroll() { if (header) header.classList.toggle('scrolled', window.scrollY > 8); }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* Mobile drawer */
  var drawer = $('#drawer');
  function setDrawer(open) { if (!drawer) return; drawer.classList.toggle('open', open); document.body.style.overflow = open ? 'hidden' : ''; }
  $$('[data-open-drawer]').forEach(function (b) { b.addEventListener('click', function () { setDrawer(true); }); });
  $$('[data-close-drawer]').forEach(function (b) { b.addEventListener('click', function () { setDrawer(false); }); });
  if (drawer) drawer.addEventListener('click', function (e) { if (e.target === drawer) setDrawer(false); });

  /* Mega menu: keyboard + touch */
  $$('.has-mega > button').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var li = btn.parentElement; var open = li.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });
  document.addEventListener('click', function (e) {
    $$('.has-mega.open').forEach(function (li) { if (!li.contains(e.target)) li.classList.remove('open'); });
  });

  /* Reveal on scroll */
  var rv = $$('.rv');
  if ('IntersectionObserver' in window && rv.length) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: .12, rootMargin: '0px 0px -40px 0px' });
    rv.forEach(function (el) { io.observe(el); });
  } else { rv.forEach(function (el) { el.classList.add('in'); }); }

  /* Count-up */
  $$('[data-count]').forEach(function (el) {
    var target = parseFloat(el.getAttribute('data-count')), dec = (el.getAttribute('data-count').split('.')[1] || '').length;
    var suffix = el.getAttribute('data-suffix') || '';
    function run() {
      var t0 = performance.now(), dur = 1400;
      (function tick(t) {
        var p = Math.min(1, (t - t0) / dur), v = target * (1 - Math.pow(1 - p, 3));
        el.textContent = v.toFixed(dec) + suffix;
        if (p < 1) requestAnimationFrame(tick);
      })(t0);
    }
    if ('IntersectionObserver' in window) {
      var o = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { run(); o.disconnect(); } });
      o.observe(el);
    } else { el.textContent = target + suffix; }
  });

  /* Search palette */
  var palette = $('#palette'), pInput = $('#palette-input'), pList = $('#palette-list');
  var INDEX = window.VISAKU_INDEX || [];
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]; }); }
  function norm(s) { return String(s).toLowerCase(); }
  function renderPalette(q) {
    if (!pList) return;
    q = norm(q || '').trim();
    var terms = q.split(/\s+/).filter(Boolean);
    var res = INDEX.filter(function (it) {
      if (!terms.length) return it.top;
      var hay = norm(it.t + ' ' + it.e + ' ' + it.c + ' ' + it.k + ' ' + it.s);
      return terms.every(function (t) { return hay.indexOf(t) > -1; });
    }).slice(0, 12);
    if (!res.length) { pList.innerHTML = '<div class="palette-empty">' + S.noRes + ' “' + esc(q) + '”. ' + S.noResTail + '</div>'; return; }
    pList.innerHTML = res.map(function (it, i) {
      return '<a href="' + BASE + it.u + '"' + (i === 0 ? ' class="active"' : '') + '><b>' + esc(it.t) + '</b><small>' + esc(it.c) + ' · ' + esc(it.s) + '</small></a>';
    }).join('');
  }
  function setPalette(open) {
    if (!palette) return;
    palette.classList.toggle('open', open);
    if (open) { renderPalette(''); setTimeout(function () { pInput && pInput.focus(); }, 30); document.body.style.overflow = 'hidden'; }
    else { document.body.style.overflow = ''; if (pInput) pInput.value = ''; }
  }
  $$('[data-open-search]').forEach(function (b) { b.addEventListener('click', function () { setPalette(true); }); });
  if (palette) {
    palette.addEventListener('click', function (e) { if (e.target === palette) setPalette(false); });
    pInput.addEventListener('input', function () { renderPalette(pInput.value); });
    pInput.addEventListener('keydown', function (e) {
      var items = $$('a', pList); var cur = items.findIndex(function (a) { return a.classList.contains('active'); });
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
        e.preventDefault(); if (!items.length) return;
        items[cur] && items[cur].classList.remove('active');
        cur = (cur + (e.key === 'ArrowDown' ? 1 : -1) + items.length) % items.length;
        items[cur].classList.add('active'); items[cur].scrollIntoView({ block: 'nearest' });
      } else if (e.key === 'Enter') {
        var a = items[cur > -1 ? cur : 0]; if (a) window.location.href = a.getAttribute('href');
      }
    });
  }
  document.addEventListener('keydown', function (e) {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); setPalette(!(palette && palette.classList.contains('open'))); }
    if (e.key === 'Escape') { setPalette(false); setDrawer(false); }
    if (e.key === '/' && !/input|textarea|select/i.test((document.activeElement || {}).tagName || '')) { e.preventDefault(); setPalette(true); }
  });

  /* Catalog filter */
  var catalog = $('#catalog');
  if (catalog) {
    var q = $('#cat-q'), chips = $$('.chip', catalog.parentElement), active = 'all';
    var blocks = $$('.cat-block', catalog), none = $('.no-res');
    function applyFilter() {
      var terms = norm(q.value).split(/\s+/).filter(Boolean), total = 0;
      blocks.forEach(function (b) {
        var shown = 0;
        $$('.svc-item', b).forEach(function (it) {
          var okCat = active === 'all' || it.getAttribute('data-cat') === active;
          var hay = norm(it.getAttribute('data-hay'));
          var okQ = terms.every(function (t) { return hay.indexOf(t) > -1; });
          it.style.display = (okCat && okQ) ? '' : 'none'; if (okCat && okQ) shown++;
        });
        b.style.display = shown ? '' : 'none'; total += shown;
      });
      if (none) none.style.display = total ? 'none' : 'block';
    }
    chips.forEach(function (c) {
      c.addEventListener('click', function () {
        chips.forEach(function (x) { x.classList.remove('on'); }); c.classList.add('on');
        active = c.getAttribute('data-cat'); applyFilter();
      });
    });
    q.addEventListener('input', applyFilter);
    if (location.hash && /^#cat-/.test(location.hash)) {
      var want = location.hash.replace('#cat-', ''); var chip = chips.find(function (c) { return c.getAttribute('data-cat') === want; });
      if (chip) chip.click();
    }
  }

  /* News filter */
  var nl = $('#news-list');
  if (nl) {
    $$('.nchip').forEach(function (c) {
      c.addEventListener('click', function () {
        $$('.nchip').forEach(function (x) { x.classList.remove('on'); }); c.classList.add('on');
        var tp = c.getAttribute('data-tp');
        $$('.news-item', nl).forEach(function (li) {
          li.style.display = (tp === 'all' || (' ' + li.getAttribute('data-tp') + ' ').indexOf(' ' + tp + ' ') > -1) ? '' : 'none';
        });
      });
    });
  }

  /* FAQ filter */
  var fq = $('#faq-q');
  if (fq) {
    fq.addEventListener('input', function () {
      var terms = norm(fq.value).split(/\s+/).filter(Boolean);
      $$('.faq details').forEach(function (d) {
        var ok = terms.every(function (t) { return norm(d.textContent).indexOf(t) > -1; });
        d.style.display = ok ? '' : 'none'; if (terms.length && ok) d.open = true;
      });
      $$('.faq-group').forEach(function (g) {
        var any = $$('details', g).some(function (d) { return d.style.display !== 'none'; });
        g.style.display = any ? '' : 'none';
      });
    });
  }

  /* Checklist with persistence */
  var chkWrap = $('[data-checklist]');
  if (chkWrap) {
    var key = 'visaku:' + chkWrap.getAttribute('data-checklist');
    var boxes = $$('input[type=checkbox]', chkWrap), bar = $('.bar i', chkWrap.parentElement), txt = $('.progress-txt', chkWrap.parentElement);
    var saved = {}; try { saved = JSON.parse(localStorage.getItem(key) || '{}'); } catch (e) { }
    boxes.forEach(function (b, i) { b.checked = !!saved[i]; });
    function update() {
      var n = boxes.filter(function (b) { return b.checked; }).length;
      if (bar) bar.style.width = (n / boxes.length * 100) + '%';
      if (txt) txt.textContent = n + ' ' + S.of + ' ' + boxes.length + ' ' + S.docs;
      var s = {}; boxes.forEach(function (b, i) { if (b.checked) s[i] = 1; });
      try { localStorage.setItem(key, JSON.stringify(s)); } catch (e) { }
    }
    boxes.forEach(function (b) { b.addEventListener('change', update); }); update();
  }

  /* TOC scroll-spy */
  var toc = $$('.toc a');
  if (toc.length && 'IntersectionObserver' in window) {
    var map = {}; toc.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var so = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { toc.forEach(function (a) { a.classList.remove('on'); }); map[e.target.id] && map[e.target.id].classList.add('on'); }
      });
    }, { rootMargin: '-30% 0px -60% 0px' });
    Object.keys(map).forEach(function (id) { var s = document.getElementById(id); s && so.observe(s); });
  }

  /* Visa finder */
  var finder = $('#finder');
  if (finder && window.VISAKU_FINDER) {
    var F = window.VISAKU_FINDER, body = $('.finder-body', finder), state = {};
    function stepInd(n) { return '<div class="step-ind">' + [1, 2, 3].map(function (i) { return '<i class="' + (i <= n ? 'on' : '') + '"></i>'; }).join('') + '</div>'; }
    function s1() {
      body.innerHTML = stepInd(1) + '<h4 class="finder-q">' + S.q1 + '</h4><div class="opts">' +
        F.purposes.map(function (p) { return '<button class="opt" data-p="' + p[0] + '">' + esc(p[1]) + '</button>'; }).join('') + '</div>';
      $$('.opt', body).forEach(function (b) { b.addEventListener('click', function () { state.p = b.getAttribute('data-p'); s2(); }); });
    }
    function s2() {
      var opts = [['luar', S.abroad], ['dalam', S.inid]];
      body.innerHTML = stepInd(2) + '<h4 class="finder-q">' + S.q2 + '</h4><div class="opts">' +
        opts.map(function (o) { return '<button class="opt" data-l="' + o[0] + '">' + o[1] + '</button>'; }).join('') + '</div><p style="margin-top:1.2rem"><button class="link-btn" data-back>' + S.back + '</button></p>';
      $$('.opt', body).forEach(function (b) { b.addEventListener('click', function () { state.l = b.getAttribute('data-l'); s3(); }); });
      $('[data-back]', body).addEventListener('click', s1);
    }
    function s3() {
      var slugs = (F.results[state.p] || []).slice();
      if (state.l === 'dalam' && state.p !== 'kelola' && slugs.indexOf('alih-status-izin-tinggal') < 0) slugs.push('alih-status-izin-tinggal');
      var items = slugs.map(function (s) { return F.services[s]; }).filter(Boolean);
      var plabel = (F.purposes.filter(function (p) { return p[0] === state.p; })[0] || [])[1] || '';
      var msg = encodeURIComponent(S.hello + plabel + ' (' + (state.l === 'dalam' ? S.stIn : S.stAbroad) + ').');
      body.innerHTML = stepInd(3) + '<h4 class="finder-q">' + S.q3 + '</h4><div class="finder-result">' +
        items.map(function (it, i) { return '<a class="res" href="' + BASE + it.u + '"><span class="num">' + (i + 1) + '</span><span><b>' + esc(it.t) + '</b><small>' + esc(it.s) + '</small></span></a>'; }).join('') +
        '</div><div style="display:flex;gap:.8rem;flex-wrap:wrap;align-items:center;margin-top:auto"><a class="btn btn-gold btn-sm" target="_blank" rel="noopener" href="https://wa.me/' + CFG.wa + '?text=' + msg + '">' + S.waBtn + '</a><button class="link-btn" data-restart>' + S.restart + '</button></div>';
      $('[data-restart]', body).addEventListener('click', function () { state = {}; s1(); });
    }
    s1();
  }

  /* Contact form -> WhatsApp */
  var cf = $('#contact-form');
  if (cf) {
    cf.addEventListener('submit', function (e) {
      e.preventDefault();
      var d = new FormData(cf), lines = [
        S.f0,
        S.fName + ': ' + (d.get('nama') || '-'),
        S.fNat + ': ' + (d.get('warga') || '-'),
        S.fSvc + ': ' + (d.get('layanan') || '-'),
        S.fPos + ': ' + (d.get('posisi') || '-'),
        S.fMail + ': ' + (d.get('email') || '-'),
        S.fMsg + ': ' + (d.get('pesan') || '-')
      ];
      window.open('https://wa.me/' + CFG.wa + '?text=' + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
    });
    var pre = new URLSearchParams(location.search).get('layanan');
    if (pre) { var sel = $('select[name=layanan]', cf); if (sel) { for (var i = 0; i < sel.options.length; i++) { if (sel.options[i].value === pre) sel.selectedIndex = i; } } }
  }
})();
