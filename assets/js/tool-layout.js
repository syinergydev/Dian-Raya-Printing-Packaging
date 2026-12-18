/* Alat 3 — Tata letak cetak (pratinjau SVG dalam satuan mm). Alat bantu visual, bukan preflight. */
(function () {
  'use strict';
  var U = window.DRU, $ = U.$, $$ = U.$$;
  var form = $('[data-ly-form]'); if (!form) return;
  var svg = $('[data-ly-svg]'), NS = 'http://www.w3.org/2000/svg';
  var st = { orient: 'p', fit: 'cover', art: null, name: '' };
  var MAXCELLS = 600;

  function el(n, a, p) { var e = document.createElementNS(NS, n); for (var k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }
  function num(n, d) { var v = parseFloat(form[n].value); return isFinite(v) ? v : d; }
  function maxFit(sw, sh, m, g, cw, ch) { return { c: Math.max(0, Math.floor((sw - 2 * m + g) / (cw + g))), r: Math.max(0, Math.floor((sh - 2 * m + g) / (ch + g))) }; }

  function calc() {
    var sw, sh, mv = form.media.value;
    if (mv === 'custom') { sw = num('mw', 300); sh = num('mh', 450); } else { var q = mv.split('x'); sw = +q[0]; sh = +q[1]; }
    var land = st.orient === 'l'; if ((land && sw < sh) || (!land && sw > sh)) { var t = sw; sw = sh; sh = t; }
    var ow = Math.max(num('ow', 90), 1), oh = Math.max(num('oh', 55), 1), m = Math.max(num('margin', 0), 0), g = Math.max(num('gap', 0), 0), b = Math.max(num('bleed', 0), 0);
    var cw = ow + 2 * b, ch = oh + 2 * b, rot = false;
    var a = maxFit(sw, sh, m, g, cw, ch);
    if (form.rotate.checked) { var r = maxFit(sw, sh, m, g, ch, cw); if (r.c * r.r > a.c * a.r) { a = r; rot = true; var tt = cw; cw = ch; ch = tt; var to = ow; ow = oh; oh = to; } }
    var mode = form.mode.value, cols = a.c, rows = a.r;
    if (mode === 'grid') { cols = Math.min(Math.max(parseInt(form.cols.value) || 1, 1), a.c); rows = Math.min(Math.max(parseInt(form.rows.value) || 1, 1), a.r); }
    if (mode === 'single') { cols = Math.min(1, a.c); rows = Math.min(1, a.r); }
    return { sw: sw, sh: sh, ow: ow, oh: oh, cw: cw, ch: ch, m: m, g: g, b: b, rot: rot, cols: cols, rows: rows, count: cols * rows, max: a };
  }

  function render() {
    var L = calc(); svg.innerHTML = '';
    svg.setAttribute('viewBox', '-6 -6 ' + (L.sw + 12) + ' ' + (L.sh + 12));
    var zoom = (+form.zoom.value || 100) / 100, offx = +form.x.value || 0, offy = +form.y.value || 0;
    $('[data-ly-zoomv]').textContent = Math.round(zoom * 100) + '%';
    el('rect', { x: 1.5, y: 1.5, width: L.sw, height: L.sh, fill: 'rgba(14,27,44,.1)' }, svg);
    el('rect', { x: 0, y: 0, width: L.sw, height: L.sh, fill: '#fff', stroke: '#b8c7da', 'stroke-width': .4 }, svg);
    if (L.m > 0) el('rect', { x: L.m, y: L.m, width: L.sw - 2 * L.m, height: L.sh - 2 * L.m, fill: 'none', stroke: '#b8c7da', 'stroke-width': .25, 'stroke-dasharray': '2 2' }, svg);
    var info = $('[data-ly-metrics]');
    if (L.count < 1) { info.textContent = 'Objek tidak muat pada media ini. Perkecil objek, margin, atau pilih media lebih besar.'; link(L, 0); return; }
    var bw = L.cols * L.cw + (L.cols - 1) * L.g, bh = L.rows * L.ch + (L.rows - 1) * L.g, x0 = (L.sw - bw) / 2, y0 = (L.sh - bh) / 2, drawn = 0;
    var markLen = Math.min(3, Math.max(1, L.g / 2));
    for (var r = 0; r < L.rows; r++) for (var c = 0; c < L.cols; c++) {
      if (++drawn > MAXCELLS) break;
      var x = x0 + c * (L.cw + L.g), y = y0 + r * (L.ch + L.g);
      if (st.art) {
        var n = el('svg', { x: x, y: y, width: L.cw, height: L.ch, viewBox: '0 0 ' + L.cw + ' ' + L.ch }, svg);
        var aw = st.art.w || 300, ah = st.art.h || 300, sc = (st.fit === 'cover' ? Math.max : Math.min)(L.cw / aw, L.ch / ah) * zoom, iw = aw * sc, ih = ah * sc;
        el('rect', { width: L.cw, height: L.ch, fill: '#fff' }, n);
        var im = el('image', { x: (L.cw - iw) / 2 + offx * L.cw / 100, y: (L.ch - ih) / 2 + offy * L.ch / 100, width: iw, height: ih, preserveAspectRatio: 'none' }, n);
        im.setAttribute('href', st.art.url);
      } else el('rect', { x: x, y: y, width: L.cw, height: L.ch, fill: '#e8f1fc' }, svg);
      if (L.b > 0) el('rect', { x: x, y: y, width: L.cw, height: L.ch, fill: 'none', stroke: '#f0481e', 'stroke-width': .25, 'stroke-dasharray': '1.5 1' }, svg);
      el('rect', { x: x + L.b, y: y + L.b, width: L.ow, height: L.oh, fill: 'none', stroke: '#0b63d6', 'stroke-width': .35 }, svg);
      if (form.marks.checked) {
        var tx = x + L.b, ty = y + L.b, o = L.b + 1, d = '';
        [[tx, ty, -1, -1], [tx + L.ow, ty, 1, -1], [tx, ty + L.oh, -1, 1], [tx + L.ow, ty + L.oh, 1, 1]].forEach(function (k) {
          d += 'M' + (k[0] + k[2] * o) + ' ' + k[1] + 'h' + (k[2] * markLen) + 'M' + k[0] + ' ' + (k[1] + k[3] * o) + 'v' + (k[3] * markLen);
        });
        el('path', { d: d, stroke: '#0e1b2c', 'stroke-width': .2, fill: 'none' }, svg);
      }
    }
    if (!st.art) { var tt = el('text', { x: x0 + L.cw / 2, y: y0 + L.ch / 2, 'text-anchor': 'middle', 'dominant-baseline': 'middle', 'font-size': Math.min(L.ow, L.oh) / 6, fill: '#0a4fae', 'font-family': 'Plus Jakarta Sans,sans-serif' }, svg); tt.textContent = L.ow + ' × ' + L.oh + ' mm'; }
    var used = Math.round(L.count * L.ow * L.oh / (L.sw * L.sh) * 100), qty = parseInt(form.qty.value) || 0;
    info.textContent = L.count + ' objek per lembar (' + L.cols + ' × ' + L.rows + (L.rot ? ', objek diputar 90°' : '') + ') · area terpakai ' + used + '%' + (qty ? ' · ' + Math.ceil(qty / L.count) + ' lembar untuk ' + qty + ' objek' : '') + (drawn > MAXCELLS ? ' · pratinjau dibatasi ' + MAXCELLS + ' objek' : '');
    link(L, used, qty);
  }
  function link(L, used, qty) {
    var jenis = form.jenis.options[form.jenis.selectedIndex].text, media = form.media.options[form.media.selectedIndex].text;
    var T = ['Halo Dian Raya, berikut konfigurasi tata letak cetak saya:', '- Media: ' + media + (mediaDims(L)) + ', ' + (st.orient === 'l' ? 'mendatar' : 'tegak'),
      '- Objek: ' + (form.jenis.value === 'custom' ? 'ukuran kustom ' : jenis + ' ') + '(' + num('ow', 0) + ' × ' + num('oh', 0) + ' mm)', '- Margin ' + L.m + ' mm, jarak ' + L.g + ' mm, bleed ' + L.b + ' mm',
      '- Objek per lembar: ' + L.count + ' (' + L.cols + ' × ' + L.rows + ')'];
    if (qty) T.push('- Jumlah dibutuhkan: ' + qty + ' objek');
    if (st.art) T.push('- Artwork: ' + st.name + ' (akan saya lampirkan di chat)');
    T.push('Mohon dicek kelayakan filenya. Terima kasih.');
    $('[data-ly-wa]').href = U.waUrl(T.join('\n'));
  }
  function mediaDims(L) { return form.media.value === 'custom' ? ' ' + L.sw + ' × ' + L.sh + ' mm' : ''; }

  function seg(attr, key) {
    $$('[' + attr + ']').forEach(function (b) {
      b.addEventListener('click', function () {
        st[key] = b.getAttribute(attr);
        $$('[' + attr + ']').forEach(function (x) { var on = x === b; x.classList.toggle('is-on', on); x.setAttribute('aria-pressed', String(on)); });
        render();
      });
    });
  }
  seg('data-ly-orient', 'orient'); seg('data-ly-fit', 'fit');
  form.media.addEventListener('change', function () { $('[data-ly-custom]').hidden = form.media.value !== 'custom'; });
  form.jenis.addEventListener('change', function () { if (form.jenis.value !== 'custom') { var q = form.jenis.value.split('x'); form.ow.value = q[0]; form.oh.value = q[1]; } });
  ['ow', 'oh'].forEach(function (n) { form[n].addEventListener('input', function () { form.jenis.value = 'custom'; }); });
  $$('input[name=mode]', form).forEach(function (r) { r.addEventListener('change', function () { $('[data-ly-grid]').hidden = form.mode.value !== 'grid'; }); });
  form.addEventListener('input', render); form.addEventListener('change', render); form.addEventListener('submit', function (e) { e.preventDefault(); });
  $('[data-ly-reset]').addEventListener('click', function () { form.zoom.value = 100; form.x.value = 0; form.y.value = 0; render(); });
  form.art.addEventListener('change', function () {
    var f = this.files && this.files[0]; if (!f) { st.art = null; render(); return; }
    var url = URL.createObjectURL(f), im = new Image();
    im.onload = function () { st.art = { url: url, w: im.naturalWidth || 300, h: im.naturalHeight || 300 }; st.name = f.name; render(); };
    im.onerror = function () { alert('File gambar tidak dapat dibaca. Coba PNG atau JPG.'); };
    im.src = url;
  });
  // geser artwork dengan drag pada pratinjau
  var drag = null;
  svg.addEventListener('pointerdown', function (e) { if (!st.art) return; drag = { x: e.clientX, y: e.clientY, ox: +form.x.value, oy: +form.y.value }; svg.setPointerCapture(e.pointerId); svg.classList.add('is-drag'); });
  svg.addEventListener('pointermove', function (e) {
    if (!drag) return; var L = calc(), k = svg.getBoundingClientRect().width / (L.sw + 12);
    form.x.value = Math.max(-50, Math.min(50, drag.ox + (e.clientX - drag.x) / k / L.cw * 100));
    form.y.value = Math.max(-50, Math.min(50, drag.oy + (e.clientY - drag.y) / k / L.ch * 100)); render();
  });
  ['pointerup', 'pointercancel'].forEach(function (t) { svg.addEventListener(t, function () { drag = null; svg.classList.remove('is-drag'); }); });
  render();
})();
