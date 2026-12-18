/* Alat 1 — Susun pesanan. Estimasi harga hanya tampil bila DR.pricing diisi pemilik. */
(function () {
  'use strict';
  var U = window.DRU, $ = U.$, DR = window.DR;
  var form = $('[data-est-form]'); if (!form) return;
  var sum = $('[data-est-summary]'), price = $('[data-est-price]'), wa = $('[data-est-wa]'), status = $('[data-est-status]');
  var bySlug = {}; DR.products.forEach(function (p) { bySlug[p.slug] = p; });
  var fmt = new Intl.NumberFormat('id-ID');

  function read() {
    var f = form, fin = Array.prototype.slice.call(f.querySelectorAll('input[name=finishing]:checked')).map(function (x) { return x.value; });
    var slug = f.produk.value, p = bySlug[slug];
    var dims = [f.p.value, f.l.value, f.t.value].filter(Boolean);
    return {
      slug: slug, nama: p ? p.name : (f.lain.value.trim() || ''), kategori: p ? p.cats.map(U.catLabel).join(', ') : '',
      ukuran: dims.length ? dims.join(' × ') + ' cm' : '', bahan: f.bahan.value, finishing: fin.join(', '),
      qty: +f.qty.value || 0, desain: (f.querySelector('input[name=desain]:checked') || {}).value || '',
      target: f.target.value ? new Date(f.target.value + 'T00:00').toLocaleDateString('id-ID', { day: 'numeric', month: 'long', year: 'numeric' }) : '',
      catatan: f.catatan.value.trim()
    };
  }
  function rows(s) {
    return [['Produk', s.nama], ['Kategori', s.kategori], ['Ukuran jadi', s.ukuran], ['Bahan', s.bahan || 'Mohon rekomendasi'],
      ['Finishing', s.finishing], ['Jumlah', s.qty ? fmt.format(s.qty) : ''], ['Desain', s.desain], ['Target selesai', s.target], ['Catatan', s.catatan]];
  }
  function estimate(s) {
    var cfg = DR.pricing && DR.pricing[s.slug];
    if (!cfg || !s.qty || !cfg.tiers || !cfg.tiers.length) return null;
    var t = cfg.tiers.filter(function (x) { return s.qty >= x.min; }).sort(function (a, b) { return b.min - a.min; })[0];
    return t && t.unit > 0 ? { total: t.unit * s.qty, note: cfg.note || '' } : null;
  }
  function render() {
    var s = read(), R = rows(s);
    sum.innerHTML = R.map(function (r) {
      var v = r[1] ? String(r[1]).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }) : 'Belum diisi';
      return '<div' + (r[1] ? '' : ' class="is-empty"') + '><dt>' + r[0] + '</dt><dd>' + v + '</dd></div>';
    }).join('');
    var est = estimate(s);
    price.innerHTML = est
      ? '<b>Rp ' + fmt.format(est.total) + '</b><p>Estimasi awal. Harga final dikonfirmasi tim Dian Raya.' + (est.note ? ' ' + est.note : '') + '</p>'
      : '<b>Harga dikonfirmasi tim</b><p>Penawaran disusun setelah tim meninjau spesifikasi Anda.</p>';
    var L = ['Halo Dian Raya, saya ingin meminta penawaran dengan kebutuhan berikut:'];
    R.forEach(function (r) { if (r[1]) L.push('- ' + r[0] + ': ' + r[1]); });
    window._estText = L.join('\n');
    wa.href = U.waUrl(window._estText);
  }
  form.addEventListener('input', render); form.addEventListener('change', render);
  form.addEventListener('submit', function (e) { e.preventDefault(); });
  Array.prototype.forEach.call(document.querySelectorAll('[data-qty]'), function (b) {
    b.addEventListener('click', function () { form.qty.value = b.getAttribute('data-qty'); render(); });
  });
  $('[data-est-copy]').addEventListener('click', function () {
    var t = window._estText, done = function (ok) { status.textContent = ok ? 'Ringkasan disalin.' : 'Gagal menyalin. Salin manual dari kolom ringkasan.'; };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(function () { done(true); }, function () { done(false); });
    else { var ta = document.createElement('textarea'); ta.value = t; document.body.appendChild(ta); ta.select(); try { done(document.execCommand('copy')); } catch (e) { done(false); } ta.remove(); }
  });
  var q = new URLSearchParams(location.search);
  if (q.get('produk') && bySlug[q.get('produk')]) form.produk.value = q.get('produk');
  render();
})();
