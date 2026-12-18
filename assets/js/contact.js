/* Formulir kontak: menyusun pesan WhatsApp (tanpa backend) */
(function () {
  'use strict';
  var U = window.DRU, form = U.$('[data-contact-form]');
  if (!form) return;
  function bad(el, on) { var f = el.closest('.field'); f.classList.toggle('has-error', on); var e = f.querySelector('.err'); if (e) e.hidden = !on; el.setAttribute('aria-invalid', String(on)); }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var nama = form.nama, pesan = form.pesan, ok = true;
    [nama, pesan].forEach(function (el) { var empty = !el.value.trim(); bad(el, empty); if (empty) ok = false; });
    if (!ok) { (nama.value.trim() ? pesan : nama).focus(); return; }
    var L = ['Halo Dian Raya, saya ' + nama.value.trim() + (form.perusahaan.value.trim() ? ' (' + form.perusahaan.value.trim() + ')' : '') + '.'];
    if (form.produk.value) L.push('Produk: ' + form.produk.value);
    if (form.jumlah.value.trim()) L.push('Perkiraan jumlah: ' + form.jumlah.value.trim());
    L.push('Kebutuhan: ' + pesan.value.trim());
    window.open(U.waUrl(L.join('\n')), '_blank', 'noopener');
  });
  ['nama', 'pesan'].forEach(function (n) { form[n].addEventListener('input', function () { bad(form[n], false); }); });
})();
