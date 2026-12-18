/* Dian Raya — app.js: navigasi, hero otomatis, video Facebook, motion GSAP, helper bersama. */
(function () {
  'use strict';
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var DR = window.DR || {};

  // helper bersama untuk skrip alat
  window.DRU = {
    $: $, $$: $$,
    waUrl: function (text) { return 'https://wa.me/' + DR.wa + (text ? '?text=' + encodeURIComponent(text) : ''); },
    catLabel: function (id) { var c = (DR.cats || []).filter(function (x) { return x.id === id; })[0]; return c ? c.label : id; }
  };

  /* ---- header ---- */
  var header = $('[data-header]');
  function onScroll() { if (header) header.classList.toggle('is-stuck', window.scrollY > 8); }
  onScroll(); window.addEventListener('scroll', onScroll, { passive: true });

  /* ---- menu mobile / tablet ---- */
  var burger = $('.burger');
  function setNav(open) {
    document.documentElement.classList.toggle('nav-open', open);
    if (burger) { burger.setAttribute('aria-expanded', String(open)); burger.setAttribute('aria-label', open ? 'Tutup menu' : 'Buka menu'); }
  }
  if (burger) {
    burger.addEventListener('click', function () { setNav(burger.getAttribute('aria-expanded') !== 'true'); });
    $$('.nav a').forEach(function (a) { a.addEventListener('click', function () { setNav(false); }); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setNav(false); });
    window.matchMedia('(min-width:1024px)').addEventListener('change', function (e) { if (e.matches) setNav(false); });
  }

  /* ---- hero: crossfade otomatis tanpa panah ---- */
  var hero = $('[data-hero]');
  if (hero) {
    var slides = $$('[data-slide]', hero), caps = [];
    try { caps = JSON.parse(hero.getAttribute('data-captions') || '[]'); } catch (e) {}
    var capText = $('[data-hero-cap-text]'), bar = $('[data-hero-bar]');
    var idx = 0, INTERVAL = 6000, timer = null, anim = null;
    var show = function (i) {
      slides.forEach(function (s, k) { s.classList.toggle('is-active', k === i); });
      if (capText && caps[i]) capText.textContent = caps[i];
    };
    var runBar = function () {
      if (!bar || !bar.animate) return;
      if (anim) anim.cancel();
      anim = bar.animate([{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }], { duration: INTERVAL, easing: 'linear', fill: 'forwards' });
    };
    var next = function () { idx = (idx + 1) % slides.length; show(idx); runBar(); };
    var start = function () { if (reduce || timer || slides.length < 2) return; runBar(); timer = setInterval(next, INTERVAL); };
    var stop = function () { clearInterval(timer); timer = null; if (anim) anim.pause(); };
    start();
    document.addEventListener('visibilitychange', function () {
      if (document.hidden) stop(); else { if (anim) anim.cancel(); start(); }
    });
  }

  /* ---- video Facebook: embed hanya jika URL video langsung tersedia ---- */
  var vid = $('[data-video]');
  if (vid && DR.fbVideo) {
    var link = $('.video__play', vid);
    if (link) link.addEventListener('click', function (e) {
      e.preventDefault();
      var f = document.createElement('iframe');
      f.title = 'Video Dian Raya Printing & Packaging';
      f.src = 'https://www.facebook.com/plugins/video.php?href=' + encodeURIComponent(DR.fbVideo) + '&show_text=false&autoplay=true';
      f.allow = 'autoplay; encrypted-media; picture-in-picture; web-share'; f.allowFullscreen = true;
      $('.video__frame', vid).appendChild(f); link.remove();
    });
  }

  /* ---- motion (GSAP) — hanya transform & opacity ---- */
  function showAll() { document.documentElement.classList.remove('motion'); }
  function initMotion() {
    if (!document.documentElement.classList.contains('motion')) return;
    if (reduce || !window.gsap || !window.ScrollTrigger) { showAll(); return; }
    gsap.registerPlugin(ScrollTrigger);
    var hi = $$('[data-hero-in]');
    if (hi.length) gsap.to(hi, { opacity: 1, y: 0, duration: .8, stagger: .12, ease: 'power3.out', delay: .1 });
    ScrollTrigger.batch('[data-reveal]', {
      start: 'top 90%', once: true,
      onEnter: function (b) { gsap.to(b, { opacity: 1, y: 0, duration: .7, stagger: .1, ease: 'power2.out', overwrite: true }); }
    });
    $$('[data-img-reveal]').forEach(function (el) {
      gsap.to($$('img', el), { scale: 1, duration: 1.3, ease: 'power2.out', scrollTrigger: { trigger: el, start: 'top 88%', once: true } });
    });
  }
  window.addEventListener('load', initMotion);
  setTimeout(function () { if (!window.gsap) showAll(); }, 4000);   // pengaman bila GSAP gagal dimuat
})();
