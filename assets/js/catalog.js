/* Filter katalog (produk.html) dan galeri + lightbox (galeri.html) */
(function () {
  'use strict';
  var U = window.DRU, $ = U.$, $$ = U.$$;
  var chips = $$('.chip[data-filter]');
  if (!chips.length) return;
  var grid = $('[data-grid]'), ggrid = $('[data-ggrid]');

  function apply(id, push) {
    chips.forEach(function (c) {
      var on = c.getAttribute('data-filter') === id;
      c.classList.toggle('is-on', on); c.setAttribute('aria-pressed', String(on));
    });
    var items = $$(grid ? '.pcard' : '.gtile'), shown = 0;
    items.forEach(function (it) {
      var ok = id === 'all' || (it.getAttribute('data-cats') || '').split(' ').indexOf(id) > -1;
      it.classList.toggle('is-hidden', !ok); if (ok) shown++;
    });
    if (grid) {
      var count = $('[data-count]'), empty = $('[data-empty]');
      count.textContent = shown + ' produk';
      empty.hidden = shown !== 0;
      if (shown === 0) {
        var label = U.catLabel(id);
        $('[data-empty-name]').textContent = label;
        $('[data-empty-wa]').href = U.waUrl('Halo Dian Raya, saya mencari ' + label + '. Mohon info dan penawarannya.');
      }
    }
    if (push) history.replaceState(null, '', id === 'all' ? location.pathname + location.search : '#' + id);
  }
  chips.forEach(function (c) { c.addEventListener('click', function () { apply(c.getAttribute('data-filter'), true); }); });
  function fromHash() {
    var h = location.hash.slice(1);
    var ok = chips.some(function (c) { return c.getAttribute('data-filter') === h; });
    apply(ok ? h : 'all', false);
    if (ok && grid) { var a = chips.filter(function (c) { return c.getAttribute('data-filter') === h; })[0]; if (a && a.scrollIntoView) a.scrollIntoView({ block: 'nearest', inline: 'center' }); }
  }
  window.addEventListener('hashchange', fromHash); fromHash();

  var lb = $('[data-lightbox]');
  if (ggrid && lb && lb.showModal) {
    var im = $('img', lb), nm = $('.lightbox__name', lb), ln = $('[data-lb-link]', lb);
    ggrid.addEventListener('click', function (e) {
      var t = e.target.closest('.gtile'); if (!t) return;
      var slug = t.getAttribute('data-slug'), name = t.getAttribute('data-name');
      im.src = 'assets/img/produk/' + slug + '.webp'; im.alt = name; nm.textContent = name; ln.href = 'produk/' + slug + '.html';
      lb.showModal();
    });
    $('[data-lb-close]', lb).addEventListener('click', function () { lb.close(); });
    lb.addEventListener('click', function (e) { if (e.target === lb) lb.close(); });
  }
})();
