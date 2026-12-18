/* Alat 2 — Simulasi kemasan (pratinjau 2D oblique; artwork diproses lokal, tidak diunggah) */
(function () {
  'use strict';
  var U = window.DRU, $ = U.$;
  var form = $('[data-pk-form]'); if (!form) return;
  var cv = $('[data-pk-canvas]'), ctx = cv.getContext('2d'), stage = $('[data-pk-stage]');
  var view = '3d', art = null, artName = '';
  var NAMES = { box: 'Dus / box', window: 'Box jendela', bag: 'Paper bag' };

  function vals() {
    var f = new FormData(form);
    return { model: f.get('model'), p: Math.max(+f.get('p') || 1, .5), l: Math.max(+f.get('l') || 1, .5), t: Math.max(+f.get('t') || 1, .5),
      warna: f.get('warna') || '#ffffff', wrap: f.get('wrap'), bahan: f.get('bahan') };
  }
  function shade(hex, a) { // a>0 terang, a<0 gelap
    var n = parseInt(hex.slice(1), 16), r = n >> 16, g = (n >> 8) & 255, b = n & 255, t = a < 0 ? 0 : 255, k = Math.abs(a);
    return 'rgb(' + Math.round(r + (t - r) * k) + ',' + Math.round(g + (t - g) * k) + ',' + Math.round(b + (t - b) * k) + ')';
  }
  function face(pts, fa, base, over, useArt) {
    ctx.save(); ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]);
    for (var i = 1; i < 4; i++) ctx.lineTo(pts[i][0], pts[i][1]);
    ctx.closePath(); ctx.clip(); ctx.fillStyle = base; ctx.fill();
    if (art && useArt) {
      var nw = art.naturalWidth || 300, nh = art.naturalHeight || 300, sw = nw, sh = nh;
      if (nw / nh > fa) sw = nh * fa; else sh = nw / fa;
      var sx = (nw - sw) / 2, sy = (nh - sh) / 2;
      var vx = [pts[1][0] - pts[0][0], pts[1][1] - pts[0][1]], vy = [pts[3][0] - pts[0][0], pts[3][1] - pts[0][1]];
      ctx.transform(vx[0] / sw, vx[1] / sw, vy[0] / sh, vy[1] / sh, pts[0][0], pts[0][1]);
      ctx.drawImage(art, sx, sy, sw, sh, 0, 0, sw, sh);
    }
    ctx.restore();
    if (over) { ctx.save(); ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); for (var j = 1; j < 4; j++) ctx.lineTo(pts[j][0], pts[j][1]); ctx.closePath(); ctx.fillStyle = over; ctx.fill(); ctx.restore(); }
    ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); for (var k = 1; k < 4; k++) ctx.lineTo(pts[k][0], pts[k][1]); ctx.closePath();
    ctx.strokeStyle = 'rgba(14,27,44,.22)'; ctx.lineWidth = 1; ctx.stroke();
  }
  function rr(x, y, w, h, r) { ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath(); }

  function draw() {
    var v = vals(), dpr = window.devicePixelRatio || 1, W = cv.clientWidth, H = cv.clientHeight;
    if (!W || !H) return;
    cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, H);
    var obl = view === '3d', pad = Math.min(W, H) * .12, kx = .62 * Math.cos(Math.PI / 6), ky = .62 * Math.sin(Math.PI / 6);
    var dxU = obl ? v.l * kx : 0, dyU = obl ? -v.l * ky : 0;
    var s = Math.min((W - 2 * pad) / (v.p + dxU), (H - 2 * pad - 20) / (v.t + Math.abs(dyU)));
    var fw = v.p * s, fh = v.t * s, dx = dxU * s, dy = dyU * s;
    var fx = (W - (fw + dx)) / 2, fy = (H - 20 - (fh + Math.abs(dy))) / 2 + Math.abs(dy);
    var base = v.warna, all = v.wrap === 'all', bag = v.model === 'bag';
    // bayangan
    ctx.fillStyle = 'rgba(14,27,44,.12)'; ctx.beginPath();
    ctx.ellipse(fx + (fw + dx) / 2, fy + fh + dy / 2 + 8, (fw + dx) / 2 * 1.04, 9 + Math.abs(dy) * .35, 0, 0, 7); ctx.fill();
    var F = [[fx, fy], [fx + fw, fy], [fx + fw, fy + fh], [fx, fy + fh]];
    if (obl) {
      var T = [[fx, fy], [fx + fw, fy], [fx + fw + dx, fy + dy], [fx + dx, fy + dy]];
      var S = [[fx + fw, fy], [fx + fw + dx, fy + dy], [fx + fw + dx, fy + dy + fh], [fx + fw, fy + fh]];
      if (bag) { // bibir dalam kantong + tali belakang
        ctx.strokeStyle = 'rgba(14,27,44,.4)'; ctx.lineWidth = Math.max(2, s * .35); ctx.lineCap = 'round';
        ctx.beginPath(); ctx.moveTo(fx + fw * .3 + dx, fy + dy); ctx.bezierCurveTo(fx + fw * .3 + dx, fy + dy - fh * .3, fx + fw * .7 + dx, fy + dy - fh * .3, fx + fw * .7 + dx, fy + dy); ctx.stroke();
        face(T, v.p / v.l, shade(base, -.35), null, false);
      } else face(T, v.p / v.l, base, 'rgba(255,255,255,.22)', all);
      face(S, v.l / v.t, base, 'rgba(14,27,44,.2)', all);
    }
    face([F[0], F[1], F[2], F[3]], v.p / v.t, base, null, true);
    if (v.model === 'window') {
      var wx = fx + fw * .16, wy = fy + fh * .2, ww = fw * .68, wh = fh * .42;
      ctx.save(); rr(wx, wy, ww, wh, Math.min(ww, wh) * .08); ctx.fillStyle = 'rgba(245,249,253,.9)'; ctx.fill();
      var g = ctx.createLinearGradient(wx, wy, wx + ww, wy + wh); g.addColorStop(0, 'rgba(255,255,255,.7)'); g.addColorStop(1, 'rgba(180,200,225,.35)');
      ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = 'rgba(14,27,44,.3)'; ctx.lineWidth = 1.2; ctx.stroke(); ctx.restore();
    }
    if (bag) {
      ctx.strokeStyle = 'rgba(14,27,44,.55)'; ctx.lineWidth = Math.max(2, s * .35); ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(fx + fw * .3, fy); ctx.bezierCurveTo(fx + fw * .3, fy - fh * .32, fx + fw * .7, fy - fh * .32, fx + fw * .7, fy); ctx.stroke();
    }
    ctx.fillStyle = '#52627a'; ctx.font = '600 13px "Plus Jakarta Sans",system-ui,sans-serif'; ctx.textAlign = 'center';
    ctx.fillText((bag ? 'lebar × gusset × tinggi: ' : 'P × L × T: ') + v.p + ' × ' + v.l + ' × ' + v.t + ' cm', W / 2, H - 10);
    summary(v);
  }
  function summary(v) {
    var L = ['Halo Dian Raya, saya ingin konsultasi kemasan:', '- Model: ' + NAMES[v.model], '- Ukuran: ' + v.p + ' × ' + v.l + ' × ' + v.t + ' cm', '- Bahan: ' + (v.bahan || 'mohon rekomendasi')];
    if (art) L.push('- Artwork: ' + artName + ' (akan saya lampirkan di chat)');
    $('[data-pk-wa]').href = U.waUrl(L.join('\n'));
    $('[data-pk-sum]').textContent = NAMES[v.model] + ' · ' + v.p + ' × ' + v.l + ' × ' + v.t + ' cm' + (art ? ' · artwork: ' + artName : '');
    var lab = v.model === 'bag' ? ['Lebar', 'Gusset (sisi)', 'Tinggi'] : ['Panjang', 'Lebar', 'Tinggi'];
    $('[data-pk-lp]').textContent = lab[0]; $('[data-pk-ll]').textContent = lab[1]; $('[data-pk-lt]').textContent = lab[2];
  }
  form.addEventListener('input', draw); form.addEventListener('change', draw); form.addEventListener('submit', function (e) { e.preventDefault(); });
  $('[data-pk-clear]').addEventListener('click', function () { art = null; artName = ''; form.art.value = ''; this.hidden = true; draw(); });
  form.art.addEventListener('change', function () {
    var f = this.files && this.files[0]; if (!f) return;
    var im = new Image(), url = URL.createObjectURL(f);
    im.onload = function () { art = im; artName = f.name; $('[data-pk-clear]').hidden = false; draw(); };
    im.onerror = function () { art = null; alert('File gambar tidak dapat dibaca. Coba PNG atau JPG.'); URL.revokeObjectURL(url); };
    im.src = url;
  });
  U.$$('[data-pk-view]').forEach(function (b) {
    b.addEventListener('click', function () {
      view = b.getAttribute('data-pk-view');
      U.$$('[data-pk-view]').forEach(function (x) { var on = x === b; x.classList.toggle('is-on', on); x.setAttribute('aria-pressed', String(on)); });
      draw();
    });
  });
  if (window.ResizeObserver) new ResizeObserver(draw).observe(stage); else window.addEventListener('resize', draw);
  draw();
})();
