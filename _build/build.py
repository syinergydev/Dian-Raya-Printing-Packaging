#!/usr/bin/env python3
"""Generator situs Dian Raya Printing & Packaging (HTML statis).
Jalankan:  python build.py   -> menulis semua halaman ke ../site
Semua data bisnis ada di blok CONFIG di bawah; ubah di sini lalu build ulang."""
import json, re, os, urllib.parse, html

OUT = os.path.join(os.path.dirname(__file__), '..')
SRC_PRODUCTS = os.path.join(os.path.dirname(__file__), 'products.json')
ICONS = os.path.join(os.path.dirname(__file__), 'node_modules', 'simple-icons', 'icons')

# ----------------------------------------------------------------- CONFIG
CONFIG = dict(
    name='Dian Raya Printing & Packaging',
    short='Dian Raya',
    tagline='True Printing Solutions',
    base_url='https://www.dianrayaprinting.com',   # ganti jika domain baru berbeda
    wa='628123239492', wa_display='0812-3239-492',
    phones=[('(031) 8704775', '+62318704775'), ('(031) 8715282', '+62318715282'), ('0851-0380-0802', '+6285103800802')],
    street='Jl. Raya Medayu Utara No. 82, Kel. Medokan Ayu, Kec. Rungkut',
    city='Kota Surabaya, Jawa Timur 60295',
    facebook='https://www.facebook.com/share/1TjnBMKmj5/',
    instagram='https://www.instagram.com/packagingbagus?bqrl=cXFmazFucGNvZ2Zq',
    instagram_handle='@packagingbagus',
    maps='https://share.google/uiyLzgDr4YKU6wuvI',
    fb_video='',   # <- isi URL video Facebook langsung (https://www.facebook.com/.../videos/...) agar bisa di-embed
)

CATS = [  # (kunci sumber, label tampil, id)
    ('Packaging', 'Packaging', 'packaging'), ('Stationery', 'Stationery', 'stationery'),
    ('Label/Stiker', 'Label & Stiker', 'label-stiker'), ('Kalender', 'Kalender', 'kalender'),
    ('Brosur', 'Brosur', 'brosur'), ('PaperBag', 'Paper Bag', 'paper-bag'),
    ('Amplop', 'Amplop', 'amplop'), ('Formulir', 'Formulir', 'formulir'),
    ('Kop Surat', 'Kop Surat', 'kop-surat'), ('Buku Pelajaran', 'Buku Pelajaran', 'buku-pelajaran'),
    ('Buku Tulis', 'Buku Tulis', 'buku-tulis'), ('Label', 'Label', 'label'),
    ('Wrapping Paper', 'Wrapping Paper', 'wrapping-paper'), ('Katalog Produk', 'Katalog Produk', 'katalog-produk'),
]
CAT_LABEL = {k: l for k, l, _ in CATS}
CAT_ID = {k: i for k, _, i in CATS}

# Pilihan alat bantu — placeholder umum, WAJIB dikonfirmasi pemilik. Harga sengaja kosong.
TOOL_OPTIONS = dict(
    materials=['Art Paper', 'Art Carton', 'Ivory', 'Duplex', 'Kraft', 'HVS', 'Stiker'],
    finishings=['Laminasi', 'Spot UV', 'Hot print / emboss', 'Die-cut', 'Jilid'],
)
PRICING = {}   # contoh: {'kalender-meja-custom': {'tiers': [{'min': 100, 'unit': 0}], 'note': ''}}

products = json.load(open(SRC_PRODUCTS, encoding='utf-8'))
by_slug = {p['slug']: p for p in products}
for p in products:
    p['catlabels'] = [CAT_LABEL[c] for c in p['cats']]
cat_counts = {k: sum(1 for p in products if k in p['cats']) for k, _, _ in CATS}


def icon(name):
    s = open(os.path.join(ICONS, name + '.svg'), encoding='utf-8').read()
    d = re.search(r' d="([^"]+)"', s).group(1)
    return f'<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="{d}"/></svg>'


ICO = {n: icon(n) for n in ('whatsapp', 'facebook', 'instagram')}
ICO['phone'] = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>'
ICO['pin'] = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
ICO['play'] = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M8 5.5v13a1 1 0 0 0 1.5.86l11-6.5a1 1 0 0 0 0-1.72l-11-6.5A1 1 0 0 0 8 5.5z"/></svg>'
ICO['arrow'] = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
ICO['calc'] = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="3" width="14" height="18" rx="2.5"/><path d="M8.5 7.5h7M9 12h.01M12 12h.01M15 12h.01M9 16h.01M12 16h.01M15 16h.01"/></svg>'
ICO['box'] = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l8 4.2v9.6L12 21l-8-4.2V7.2L12 3z"/><path d="M4 7.2l8 4.3 8-4.3M12 11.5V21"/></svg>'
ICO['layout'] = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="3.5" y="3.5" width="17" height="17" rx="2.5"/><path d="M3.5 10h17M10 10v10.5"/></svg>'
ICO['close'] = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'

E = html.escape


def wa_link(text=''):
    q = ('?text=' + urllib.parse.quote(text)) if text else ''
    return f'https://wa.me/{CONFIG["wa"]}{q}'


NAV = [('index', 'Beranda', 'index.html'), ('produk', 'Produk', 'produk.html'),
       ('alat', 'Alat Bantu', 'alat-bantu.html'), ('galeri', 'Galeri', 'galeri.html'),
       ('tentang', 'Tentang', 'tentang.html'), ('kontak', 'Kontak', 'kontak.html')]

PAGES = []  # (url, priority)


def local_business_ld():
    return json.dumps({
        '@context': 'https://schema.org', '@type': 'LocalBusiness', 'name': CONFIG['name'],
        'url': CONFIG['base_url'] + '/', 'image': CONFIG['base_url'] + '/assets/img/og.jpg',
        'telephone': '+62318704775', 'sameAs': [CONFIG['facebook'], CONFIG['instagram']], 'hasMap': CONFIG['maps'],
        'address': {'@type': 'PostalAddress', 'streetAddress': 'Jl. Raya Medayu Utara No. 82, Medokan Ayu, Rungkut',
                    'addressLocality': 'Surabaya', 'addressRegion': 'Jawa Timur', 'postalCode': '60295', 'addressCountry': 'ID'},
    }, ensure_ascii=False)


def head(title, desc, path, R, ld=None, og='assets/img/og.jpg'):
    url = CONFIG['base_url'] + '/' + path
    ld_tag = f'<script type="application/ld+json">{ld}</script>' if ld else ''
    return f'''<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0B63D6">
<meta property="og:type" content="website"><meta property="og:locale" content="id_ID">
<meta property="og:site_name" content="{E(CONFIG['name'])}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{CONFIG['base_url']}/{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{R}assets/img/favicon.png">
<link rel="preload" href="{R}assets/fonts/plus-jakarta-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<script>if(!matchMedia("(prefers-reduced-motion: reduce)").matches)document.documentElement.classList.add("motion")</script>
<link rel="stylesheet" href="{R}assets/css/style.css">
{ld_tag}
</head>
<body>
<a class="skip" href="#main">Lewati ke konten</a>
'''


def header(active, R):
    links = ''.join(
        f'<a href="{R}{href}"{" aria-current=\"page\"" if key == active else ""}>{label}</a>' for key, label, href in NAV)
    return f'''<header class="site-header" data-header>
  <div class="wrap bar">
    <a class="brand" href="{R}index.html" aria-label="{E(CONFIG['name'])} — beranda"><img src="{R}assets/img/logo.jpg" width="148" height="51" alt="Dian Raya {CONFIG['tagline']}"></a>
    <nav class="nav" id="site-nav" aria-label="Navigasi utama">
      {links}
      <a class="btn btn--primary nav__cta" href="{wa_link('Halo Dian Raya, saya ingin meminta penawaran.')}" target="_blank" rel="noopener">{ICO['whatsapp']}Minta Penawaran</a>
    </nav>
    <button class="burger" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Buka menu"><span></span><span></span></button>
  </div>
</header>
<main id="main">
'''


def footer(R):
    phones = ''.join(f'<li><a href="tel:{t}">{ICO["phone"]}{n}</a></li>' for n, t in CONFIG['phones'])
    cats = ''.join(f'<li><a href="{R}produk.html#{i}">{l}</a></li>' for k, l, i in CATS[:8])
    return f'''</main>
<footer class="site-footer">
  <div class="wrap footer__grid">
    <div class="footer__brand">
      <img src="{R}assets/img/logo.jpg" width="148" height="51" alt="Dian Raya {CONFIG['tagline']}" loading="lazy">
      <address>{E(CONFIG['street'])}<br>{E(CONFIG['city'])}</address>
      <a class="link-arrow" href="{CONFIG['maps']}" target="_blank" rel="noopener">Buka di Google Maps{ICO['arrow']}</a>
    </div>
    <div><h2 class="footer__h">Produk</h2><ul class="footer__list">{cats}<li><a href="{R}produk.html">Semua produk</a></li></ul></div>
    <div><h2 class="footer__h">Halaman</h2><ul class="footer__list">
      <li><a href="{R}tentang.html">Tentang kami</a></li><li><a href="{R}galeri.html">Galeri</a></li>
      <li><a href="{R}alat-bantu.html">Alat bantu</a></li><li><a href="{R}estimasi-pesanan.html">Susun pesanan</a></li>
      <li><a href="{R}simulasi-kemasan.html">Simulasi kemasan</a></li><li><a href="{R}tata-letak-cetak.html">Tata letak cetak</a></li>
      <li><a href="{R}kontak.html">Kontak</a></li></ul></div>
    <div><h2 class="footer__h">Hubungi kami</h2><ul class="footer__list footer__list--contact">
      <li><a href="{wa_link()}" target="_blank" rel="noopener">{ICO['whatsapp']}WhatsApp {CONFIG['wa_display']}</a></li>{phones}
      <li><a href="{CONFIG['facebook']}" target="_blank" rel="noopener">{ICO['facebook']}Facebook</a></li>
      <li><a href="{CONFIG['instagram']}" target="_blank" rel="noopener">{ICO['instagram']}{CONFIG['instagram_handle']}</a></li></ul></div>
  </div>
  <div class="wrap footer__base"><p>© 2026 {E(CONFIG['name'])}</p></div>
</footer>
<a class="wa-float" href="{wa_link('Halo Dian Raya, saya ingin bertanya.')}" target="_blank" rel="noopener" aria-label="Chat WhatsApp Dian Raya">{ICO['whatsapp']}</a>
'''


def scripts(R, extra=()):
    s = f'<script src="{R}assets/vendor/gsap.min.js" defer></script>\n<script src="{R}assets/vendor/ScrollTrigger.min.js" defer></script>\n<script src="{R}assets/js/data.js" defer></script>\n<script src="{R}assets/js/app.js" defer></script>\n'
    for x in extra:
        s += f'<script src="{R}assets/js/{x}" defer></script>\n'
    return s + '</body>\n</html>\n'


def write(path, content, prio=0.6, sitemap=True):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(content)
    if sitemap:
        PAGES.append((path, prio))


def page(path, active, title, desc, body, R='', extra_js=(), ld=None, prio=0.6, og='assets/img/og.jpg'):
    write(path, head(title, desc, path, R, ld, og) + header(active, R) + body + footer(R) + scripts(R, extra_js), prio)


def pcard(p, R, cls=''):
    return (f'<a class="pcard {cls}" href="{R}produk/{p["slug"]}.html" data-cats="{" ".join(CAT_ID[c] for c in p["cats"])}">'
            f'<span class="pcard__img"><img src="{R}assets/img/produk/{p["slug"]}.webp" width="300" height="300" loading="lazy" decoding="async" '
            f'alt="{E(p["name"])} — contoh hasil cetak Dian Raya"></span>'
            f'<span class="pcard__name">{E(p["name"])}</span><span class="pcard__meta">{E(" · ".join(p["catlabels"]))}</span></a>')


def page_head(title, lead, crumbs=''):
    return f'''<section class="page-head"><div class="wrap">{crumbs}<h1>{title}</h1><p class="lead">{lead}</p></div></section>'''


def cta_band(R, text='Punya kebutuhan cetak atau kemasan?', sub='Ceritakan kebutuhan Anda. Konsultasi gratis lewat WhatsApp atau telepon.'):
    return f'''<section class="cta-band"><div class="wrap cta-band__in">
  <div><h2>{text}</h2><p>{sub}</p></div>
  <div class="cta-band__act"><a class="btn btn--primary btn--lg" href="{wa_link('Halo Dian Raya, saya ingin konsultasi kebutuhan cetak/packaging.')}" target="_blank" rel="noopener">{ICO['whatsapp']}Chat WhatsApp</a>
  <a class="btn btn--ghost btn--lg" href="tel:+62318704775">{ICO['phone']}(031) 8704775</a></div></div></section>'''


# ----------------------------------------------------------------- data.js
def build_data_js():
    data = dict(
        wa=CONFIG['wa'], waDisplay=CONFIG['wa_display'], fbVideo=CONFIG['fb_video'], facebook=CONFIG['facebook'],
        products=[{'slug': p['slug'], 'name': p['name'], 'cats': [CAT_ID[c] for c in p['cats']]} for p in products],
        cats=[{'id': i, 'label': l, 'count': cat_counts[k]} for k, l, i in CATS],
        options=TOOL_OPTIONS, pricing=PRICING,
    )
    os.makedirs(os.path.join(OUT, 'assets/js'), exist_ok=True)
    open(os.path.join(OUT, 'assets/js/data.js'), 'w', encoding='utf-8').write(
        '/* Dibuat otomatis oleh build.py — ubah CONFIG di build.py, bukan file ini. */\nwindow.DR = ' + json.dumps(data, ensure_ascii=False, indent=1) + ';\n')


# ----------------------------------------------------------------- HOME
def pic(n, alt, first=False):
    return (f'<picture><source media="(min-width: 1100px)" srcset="assets/img/hero-{n}.webp" width="2400" height="1100">'
            f'<img src="assets/img/hero-m-{n}.webp" alt="{E(alt)}" width="860" height="500"{" fetchpriority=\"high\"" if first else " loading=\"lazy\""} decoding="async"></picture>')


def build_home():
    slides = [('1', 'Packaging makanan dan snack', 'Contoh dus packaging krupuk, kakao, dan permen cetakan Dian Raya'),
              ('2', 'Packaging kosmetik dan skincare', 'Contoh kemasan skincare dan kosmetik cetakan Dian Raya'),
              ('3', 'Kalender, handbag, dan kemasan', 'Contoh kalender meja, handbag, dan dus kemasan cetakan Dian Raya')]
    hero_imgs = ''.join(f'<div class="hero__slide{" is-active" if i == 0 else ""}" data-slide>{pic(n, alt, i == 0)}</div>' for i, (n, _, alt) in enumerate(slides))
    caps = json.dumps([c for _, c, _ in slides], ensure_ascii=False)

    def tile(cid, cls, imgs, label):
        k = [kk for kk, _, ii in CATS if ii == cid][0]
        im = ''.join(f'<img src="assets/img/produk/{s}.webp" width="300" height="300" alt="" loading="lazy">' for s in imgs)
        return (f'<a class="tile {cls}" href="produk.html#{cid}" data-reveal><span class="tile__imgs tile__imgs--{len(imgs)}">{im}</span>'
                f'<span class="tile__txt"><span class="tile__name">{label}</span><span class="tile__count">{cat_counts[k]} produk</span></span></a>')

    bento = (tile('packaging', 'tile--lg', ['cone-sleeves-custom', 'kemasan-skincare', 'custom-box-cake-natal', 'packaging-parfum'], 'Packaging') +
             tile('kalender', '', ['kalender-meja-custom'], 'Kalender') +
             tile('label-stiker', '', ['stiker-label-produk-dengan-kualitas-terbaik'], 'Label & Stiker') +
             tile('stationery', '', ['pembuatan-cetak-block-note'], 'Stationery') +
             tile('paper-bag', '', ['paper-bag-hand-bag-berkualitas'], 'Paper Bag'))

    gal = [p for p in products if 'Packaging' in p['cats']][:12]
    gallery = ''.join(f'<a class="gitem" href="produk/{p["slug"]}.html"><img src="assets/img/produk/{p["slug"]}.webp" width="300" height="300" loading="lazy" alt="{E(p["name"])}"><span>{E(p["name"])}</span></a>' for p in gal)

    tools = [('estimasi-pesanan.html', ICO['calc'], 'Susun pesanan', 'Pilih produk, ukuran, bahan, dan jumlah. Hasilnya ringkasan siap kirim ke WhatsApp.'),
             ('simulasi-kemasan.html', ICO['box'], 'Simulasi kemasan', 'Unggah artwork dan lihat tampilannya pada dus, box jendela, atau paper bag.'),
             ('tata-letak-cetak.html', ICO['layout'], 'Tata letak cetak', 'Atur ukuran media dan posisi artwork, lihat berapa objek muat per lembar.')]
    toolcards = ''.join(f'<a class="toolcard" href="{h}" data-reveal><span class="toolcard__ico">{i}</span><span class="toolcard__t">{t}</span><span class="toolcard__d">{d}</span><span class="toolcard__go">Buka alat{ICO["arrow"]}</span></a>' for h, i, t, d in tools)

    body = f'''
<section class="hero" aria-label="Dian Raya Printing & Packaging">
  <div class="hero__media" data-hero data-captions='{caps}' aria-hidden="false">{hero_imgs}</div>
  <div class="wrap hero__body">
    <div class="hero__copy">
      <h1 data-hero-in>Kemasan dan cetakan yang presisi, dari satu tempat.</h1>
      <p class="lead" data-hero-in>Dian Raya Printing &amp; Packaging di Surabaya melayani packaging, label dan stiker, paper bag, kalender, brosur, dan kebutuhan cetak kantor. Konsultasi gratis.</p>
      <div class="hero__act" data-hero-in>
        <a class="btn btn--primary btn--lg" href="produk.html">Lihat katalog produk</a>
        <a class="btn btn--ghost btn--lg" href="{wa_link('Halo Dian Raya, saya ingin meminta penawaran.')}" target="_blank" rel="noopener">{ICO['whatsapp']}Minta penawaran</a>
      </div>
    </div>
    <p class="hero__cap" data-hero-cap aria-live="off"><span class="dot"></span><span data-hero-cap-text>Packaging makanan dan snack</span></p>
  </div>
  <div class="hero__bar" aria-hidden="true"><span data-hero-bar></span></div>
</section>

<section class="section section--video" id="profil">
  <div class="wrap split split--video">
    <div class="video" data-video>
      <div class="video__frame">
        <img src="assets/img/produksi-potong.webp" width="500" height="269" alt="Operator Dian Raya menyiapkan kertas pada mesin potong" loading="lazy">
        <a class="video__play" href="{CONFIG['facebook']}" target="_blank" rel="noopener" aria-label="Tonton video Dian Raya di Facebook">{ICO['play']}<span>Tonton di Facebook</span></a>
      </div>
    </div>
    <div class="split__txt" data-reveal>
      <h2>Percetakan dan packaging di Surabaya</h2>
      <p>Kami ahli mencetak brosur, katalog, hang tag, company profile, majalah, shopping bag, poster, packaging, kalender, agenda, ID card, stiker, serta label dan etiket sesuai kebutuhan Anda.</p>
      <dl class="facts">
        <div><dt>Lokasi</dt><dd>Rungkut, Surabaya</dd></div>
        <div><dt>Layanan</dt><dd>Desain grafis, cetak, dan packaging</dd></div>
        <div><dt>Konsultasi</dt><dd>Gratis via WhatsApp dan telepon</dd></div>
      </dl>
      <div class="row-act"><a class="btn btn--primary" href="tentang.html">Tentang Dian Raya</a><a class="btn btn--ghost" href="{CONFIG['facebook']}" target="_blank" rel="noopener">{ICO['facebook']}Facebook kami</a></div>
    </div>
  </div>
</section>

<section class="section" id="produk-unggulan">
  <div class="wrap">
    <div class="section__head" data-reveal><h2>Produk unggulan</h2><a class="link-arrow" href="produk.html">Lihat semua produk{ICO['arrow']}</a></div>
    <div class="bento scroller" data-scroller tabindex="0" role="region" aria-label="Kategori produk unggulan">{bento}</div>
  </div>
</section>

<section class="section section--tint">
  <div class="wrap split split--rev">
    <div class="photos" data-img-reveal>
      <img class="photos__a" src="assets/img/produksi-packing.webp" width="380" height="380" alt="Operator Dian Raya menata cetakan di area produksi" loading="lazy">
      <img class="photos__b" src="assets/img/produksi-press.webp" width="500" height="380" alt="Mesin cetak offset empat warna di pabrik Dian Raya" loading="lazy">
    </div>
    <div class="split__txt" data-reveal>
      <h2>Kualitas adalah prioritas</h2>
      <ul class="points">
        <li><strong>Kualitas profesional.</strong> Ukuran presisi dan akurasi pada setiap pesanan.</li>
        <li><strong>Beragam pilihan produk.</strong> Packaging, label, paper bag, kalender, brosur, sampai stationery kantor.</li>
        <li><strong>Disesuaikan kebutuhan.</strong> Bahan, ukuran, dan desain bisa menyesuaikan.</li>
      </ul>
      <a class="btn btn--primary" href="kontak.html">Diskusikan kebutuhan Anda</a>
    </div>
  </div>
</section>

<section class="section" id="galeri">
  <div class="wrap">
    <div class="section__head" data-reveal><h2>Hasil cetak dan kemasan</h2><a class="link-arrow" href="galeri.html">Buka galeri{ICO['arrow']}</a></div>
  </div>
  <div class="hscroll wrap-bleed" data-scroller tabindex="0" role="region" aria-label="Galeri hasil produksi">{gallery}</div>
</section>

<section class="section section--tint">
  <div class="wrap">
    <div class="section__head" data-reveal><h2>Alat bantu pesanan</h2></div>
    <p class="lead lead--sm" data-reveal>Tiga alat sederhana agar kebutuhan Anda jelas sebelum menghubungi kami.</p>
    <div class="tools scroller" data-scroller tabindex="0" role="region" aria-label="Alat bantu">{toolcards}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section__head" data-reveal><h2>Ikuti Dian Raya</h2></div>
    <div class="social">
      <a class="social__card" href="{CONFIG['facebook']}" target="_blank" rel="noopener" data-reveal>{ICO['facebook']}<span class="social__t">Facebook</span><span class="social__d">Dian Raya Printing &amp; Packaging</span><span class="social__go">Kunjungi akun{ICO['arrow']}</span></a>
      <a class="social__card" href="{CONFIG['instagram']}" target="_blank" rel="noopener" data-reveal>{ICO['instagram']}<span class="social__t">Instagram</span><span class="social__d">{CONFIG['instagram_handle']}</span><span class="social__go">Kunjungi akun{ICO['arrow']}</span></a>
    </div>
  </div>
</section>
{cta_band('')}
'''
    page('index.html', 'index', 'Dian Raya Printing & Packaging — Percetakan dan Packaging Surabaya',
         'Percetakan dan packaging di Surabaya: dus, label dan stiker, paper bag, kalender, brosur, dan cetak kantor. Konsultasi dan minta penawaran via WhatsApp.',
         body, ld=local_business_ld(), prio=1.0)


# ----------------------------------------------------------------- PRODUK
def build_products():
    chips = ''.join(f'<button type="button" class="chip" data-filter="{i}" aria-pressed="false">{l}<span>{cat_counts[k]}</span></button>' for k, l, i in CATS)
    cards = ''.join(pcard(p, '') for p in products)
    body = page_head('Produk', 'Katalog cetak dan packaging Dian Raya. Pilih produk untuk melihat detail dan meminta penawaran.') + f'''
<section class="section section--tight"><div class="wrap">
  <div class="chips" role="group" aria-label="Filter kategori"><button type="button" class="chip is-on" data-filter="all" aria-pressed="true">Semua<span>{len(products)}</span></button>{chips}</div>
  <p class="count" data-count aria-live="polite">{len(products)} produk</p>
  <div class="pgrid" data-grid>{cards}</div>
  <div class="empty" data-empty hidden>
    <h2>Foto produk kategori ini belum tersedia</h2>
    <p>Kami tetap melayani kebutuhan <strong data-empty-name></strong>. Ceritakan kebutuhan Anda lewat WhatsApp.</p>
    <a class="btn btn--primary" data-empty-wa href="{wa_link()}" target="_blank" rel="noopener">{ICO['whatsapp']}Tanya lewat WhatsApp</a>
  </div>
</div></section>
{cta_band('')}'''
    page('produk.html', 'produk', 'Katalog Produk Cetak & Packaging — Dian Raya Surabaya',
         'Katalog Dian Raya: packaging, stationery, label dan stiker, kalender, brosur, paper bag, dan amplop. Hubungi kami untuk harga.',
         body, extra_js=['catalog.js'], prio=0.9)

    for p in products:
        same = [q for q in products if q['slug'] != p['slug'] and set(q['cats']) & set(p['cats'])][:8]
        rel = ''.join(pcard(q, '../') for q in same)
        pack = any(c in p['cats'] for c in ('Packaging', 'PaperBag'))
        main_cat = p['cats'][0]
        crumbs = f'<nav class="crumbs" aria-label="Breadcrumb"><a href="../index.html">Beranda</a><span>/</span><a href="../produk.html">Produk</a><span>/</span><a href="../produk.html#{CAT_ID[main_cat]}">{CAT_LABEL[main_cat]}</a></nav>'
        msg = f'Halo Dian Raya, saya tertarik dengan "{p["name"]}". Mohon info dan penawarannya.'
        body = f'''
<section class="section section--tight"><div class="wrap">{crumbs}
  <div class="detail">
    <div class="detail__img"><img src="../assets/img/produk/{p['slug']}.webp" width="300" height="300" alt="{E(p['name'])} — contoh hasil cetak Dian Raya"></div>
    <div class="detail__txt">
      <p class="tags">{''.join(f'<a href="../produk.html#{CAT_ID[c]}">{CAT_LABEL[c]}</a>' for c in p['cats'])}</p>
      <h1>{E(p['name'])}</h1>
      <p class="price">Harga: hubungi kami</p>
      <p>Bahan, ukuran, jumlah, dan finishing disesuaikan dengan kebutuhan Anda. Kirim kebutuhan Anda dan tim kami membantu menyusun penawaran.</p>
      <div class="row-act">
        <a class="btn btn--primary btn--lg" href="{wa_link(msg)}" target="_blank" rel="noopener">{ICO['whatsapp']}Minta penawaran</a>
        <a class="btn btn--ghost btn--lg" href="../estimasi-pesanan.html?produk={p['slug']}">Susun kebutuhan pesanan</a>
      </div>
      {f'<a class="link-arrow" href="../simulasi-kemasan.html">Coba simulasi kemasan{ICO["arrow"]}</a>' if pack else ''}
    </div>
  </div>
</div></section>
<section class="section section--tint"><div class="wrap"><div class="section__head"><h2>Produk terkait</h2></div></div>
  <div class="hscroll wrap-bleed" data-scroller tabindex="0" role="region" aria-label="Produk terkait">{rel}</div></section>
{cta_band('../')}'''
        ld = json.dumps({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Beranda', 'item': CONFIG['base_url'] + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Produk', 'item': CONFIG['base_url'] + '/produk.html'},
            {'@type': 'ListItem', 'position': 3, 'name': p['name'], 'item': f"{CONFIG['base_url']}/produk/{p['slug']}.html"}]}, ensure_ascii=False)
        page(f'produk/{p["slug"]}.html', 'produk', f'{p["name"]} — Dian Raya Printing & Packaging Surabaya',
             f'{p["name"]} dari Dian Raya Printing & Packaging, Surabaya. Konsultasi dan minta penawaran lewat WhatsApp.',
             body.replace('{R}', '../'), R='../', ld=ld, prio=0.7, og=f'assets/img/produk/{p["slug"]}.webp')


# ----------------------------------------------------------------- GALERI
def build_gallery():
    chips = '<button type="button" class="chip is-on" data-filter="all" aria-pressed="true">Semua</button>' + ''.join(
        f'<button type="button" class="chip" data-filter="{i}" aria-pressed="false">{l}</button>' for k, l, i in CATS if cat_counts[k])
    items = ''.join(
        f'<button type="button" class="gtile" data-cats="{" ".join(CAT_ID[c] for c in p["cats"])}" data-slug="{p["slug"]}" data-name="{E(p["name"])}">'
        f'<img src="assets/img/produk/{p["slug"]}.webp" width="300" height="300" loading="lazy" alt="{E(p["name"])}"></button>' for p in products)
    prod = ''.join(f'<figure><img src="assets/img/{n}.webp" width="{w}" height="{h}" alt="{a}" loading="lazy"></figure>' for n, w, h, a in [
        ('produksi-press', 500, 380, 'Mesin cetak offset empat warna'), ('produksi-potong', 500, 269, 'Operator pada mesin potong kertas'),
        ('produksi-packing', 380, 380, 'Operator menata cetakan'), ('produksi-kerja', 420, 390, 'Operator di area produksi')])
    body = page_head('Galeri', 'Contoh hasil cetak dan kemasan Dian Raya, serta suasana produksi.') + f'''
<section class="section section--tight"><div class="wrap">
  <div class="chips" role="group" aria-label="Filter galeri">{chips}</div>
  <div class="ggrid" data-ggrid>{items}</div>
</div></section>
<section class="section section--tint"><div class="wrap"><div class="section__head"><h2>Di ruang produksi</h2></div></div>
  <div class="hscroll hscroll--photos wrap-bleed" data-scroller tabindex="0" role="region" aria-label="Foto produksi">{prod}</div></section>
<dialog class="lightbox" data-lightbox aria-label="Foto produk">
  <button type="button" class="lightbox__close" aria-label="Tutup" data-lb-close>{ICO['close']}</button>
  <img alt="" width="300" height="300"><p class="lightbox__name"></p>
  <a class="btn btn--primary" data-lb-link href="#">Lihat produk</a>
</dialog>
{cta_band('')}'''
    page('galeri.html', 'galeri', 'Galeri Hasil Cetak & Packaging — Dian Raya Surabaya',
         'Galeri contoh hasil cetak dan kemasan Dian Raya: packaging, kalender, label, paper bag, dan stationery.', body, extra_js=['catalog.js'], prio=0.7)


# ----------------------------------------------------------------- TENTANG
def build_about():
    groups = [('Promotion & advertising', 'Brosur, katalog dan booklet, poster, kalender, majalah dan buletin'),
              ('Packaging', 'Dus dan kemasan, shopping bag'),
              ('Perkantoran', 'Faktur dan invoice, kop surat, map dan folder, amplop, kartu nama, barcode'),
              ('Merchandise', 'Pin, mug, piring'),
              ('Lainnya', 'Desain grafis, kartu undangan pernikahan, X-banner, ID card, fotografi')]
    rows = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in groups)
    body = page_head('Tentang Dian Raya', 'Percetakan dan packaging di Rungkut, Surabaya. Kualitas adalah prioritas, dengan ukuran yang presisi dan akurat.') + f'''
<section class="section section--tight"><div class="wrap split">
  <div class="photos photos--one" data-img-reveal><img src="assets/img/produksi-press.webp" width="500" height="380" alt="Mesin cetak offset empat warna di pabrik Dian Raya" loading="lazy"></div>
  <div class="split__txt" data-reveal>
    <h2>True printing solutions</h2>
    <p>Dian Raya Printing &amp; Packaging berlokasi di {E(CONFIG['street'])}, {E(CONFIG['city'])}. Kami mengerjakan cetakan promosi, kemasan, dan kebutuhan kantor, dari desain sampai produk jadi.</p>
    <p>Bahan, ukuran, dan desain bisa disesuaikan dengan kebutuhan Anda. Konsultasi gratis lewat WhatsApp, telepon, atau datang langsung ke kantor kami.</p>
    <div class="row-act"><a class="btn btn--primary" href="produk.html">Lihat produk</a><a class="btn btn--ghost" href="kontak.html">Hubungi kami</a></div>
  </div>
</div></section>
<section class="section section--tint"><div class="wrap">
  <div class="section__head"><h2>Yang bisa kami kerjakan</h2></div>
  <dl class="scope">{rows}</dl>
</div></section>
<section class="section"><div class="wrap split split--rev">
  <div class="photos photos--duo" data-img-reveal>
    <img src="assets/img/produksi-potong.webp" width="500" height="269" alt="Operator pada mesin potong kertas" loading="lazy">
    <img src="assets/img/produksi-packing.webp" width="380" height="380" alt="Operator menata cetakan" loading="lazy">
  </div>
  <div class="split__txt" data-reveal>
    <h2>One stop packaging service</h2>
    <p>Dari desain, cetak, hingga finishing kemasan ditangani di satu tempat, sehingga proses lebih ringkas untuk Anda.</p>
    <a class="btn btn--primary" href="alat-bantu.html">Coba alat bantu pesanan</a>
  </div>
</div></section>
{cta_band('')}'''
    page('tentang.html', 'tentang', 'Tentang Dian Raya Printing & Packaging — Percetakan Surabaya',
         'Dian Raya Printing & Packaging, percetakan dan packaging di Rungkut, Surabaya. Cetak promosi, kemasan, dan kebutuhan kantor.', body, prio=0.7)


# ----------------------------------------------------------------- KONTAK
def build_contact():
    phones = ''.join(f'<li><a href="tel:{t}">{ICO["phone"]}<span>{n}</span></a></li>' for n, t in CONFIG['phones'])
    prods = ''.join(f'<option>{l}</option>' for k, l, i in CATS if cat_counts[k]) + '<option>Lainnya</option>'
    q = urllib.parse.quote('Dian Raya Printing and Packaging, Jl. Raya Medayu Utara No. 82, Medokan Ayu, Rungkut, Surabaya')
    body = page_head('Kontak', 'Ceritakan kebutuhan Anda. Kami balas lewat WhatsApp atau telepon.') + f'''
<section class="section section--tight"><div class="wrap contact">
  <div class="contact__info">
    <ul class="clist">
      <li><a href="{wa_link()}" target="_blank" rel="noopener">{ICO['whatsapp']}<span><b>WhatsApp</b>{CONFIG['wa_display']}</span></a></li>
      {''.join(f'<li><a href="tel:{t}">{ICO["phone"]}<span><b>Telepon kantor</b>{n}</span></a></li>' for n, t in CONFIG['phones'])}
      <li><a href="{CONFIG['facebook']}" target="_blank" rel="noopener">{ICO['facebook']}<span><b>Facebook</b>Dian Raya Printing &amp; Packaging</span></a></li>
      <li><a href="{CONFIG['instagram']}" target="_blank" rel="noopener">{ICO['instagram']}<span><b>Instagram</b>{CONFIG['instagram_handle']}</span></a></li>
      <li><a href="{CONFIG['maps']}" target="_blank" rel="noopener">{ICO['pin']}<span><b>Alamat</b>{E(CONFIG['street'])}, {E(CONFIG['city'])}</span></a></li>
    </ul>
  </div>
  <form class="form" data-contact-form novalidate>
    <h2>Kirim kebutuhan Anda</h2>
    <p class="form__note">Formulir ini membuka WhatsApp dengan pesan yang sudah terisi. Tidak ada data yang disimpan di situs ini.</p>
    <div class="field"><label for="f-nama">Nama</label><input id="f-nama" name="nama" required autocomplete="name"><p class="err" hidden>Nama wajib diisi.</p></div>
    <div class="field"><label for="f-perusahaan">Perusahaan atau brand (opsional)</label><input id="f-perusahaan" name="perusahaan" autocomplete="organization"></div>
    <div class="field-row">
      <div class="field"><label for="f-produk">Produk</label><select id="f-produk" name="produk"><option value="">Pilih produk</option>{prods}</select></div>
      <div class="field"><label for="f-jumlah">Perkiraan jumlah</label><input id="f-jumlah" name="jumlah" inputmode="numeric" placeholder="mis. 1000"></div>
    </div>
    <div class="field"><label for="f-pesan">Pesan</label><textarea id="f-pesan" name="pesan" rows="4" required></textarea><p class="err" hidden>Tulis kebutuhan Anda singkat saja.</p></div>
    <button class="btn btn--primary btn--lg" type="submit">{ICO['whatsapp']}Kirim lewat WhatsApp</button>
  </form>
</div></section>
<section class="section section--tight"><div class="wrap">
  <div class="map"><iframe title="Lokasi Dian Raya Printing & Packaging di Google Maps" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q={q}&amp;output=embed"></iframe></div>
  <p class="map__note"><a class="link-arrow" href="{CONFIG['maps']}" target="_blank" rel="noopener">Buka lokasi resmi di Google Maps{ICO['arrow']}</a></p>
</div></section>'''
    page('kontak.html', 'kontak', 'Kontak & Lokasi — Dian Raya Printing & Packaging Surabaya',
         'Hubungi Dian Raya Printing & Packaging: WhatsApp 0812-3239-492, telepon (031) 8704775, alamat Jl. Raya Medayu Utara No. 82 Rungkut Surabaya.',
         body, extra_js=['contact.js'], ld=local_business_ld(), prio=0.8)


# ----------------------------------------------------------------- TOOLS
def subnav(active):
    items = [('estimasi-pesanan.html', 'Susun pesanan', 'est'), ('simulasi-kemasan.html', 'Simulasi kemasan', 'pack'), ('tata-letak-cetak.html', 'Tata letak cetak', 'lay')]
    return '<nav class="subnav" aria-label="Alat bantu"><div class="wrap">' + ''.join(
        f'<a href="{h}"{" aria-current=\"page\"" if k == active else ""}>{t}</a>' for h, t, k in items) + '</div></nav>'


def build_tools_hub():
    rows = [('estimasi-pesanan.html', ICO['calc'], 'Susun pesanan', 'Pilih produk, ukuran, bahan, finishing, dan jumlah. Dapatkan ringkasan spesifikasi yang rapi untuk dikirim ke WhatsApp. Harga dikonfirmasi tim setelah spesifikasi ditinjau.'),
            ('simulasi-kemasan.html', ICO['box'], 'Simulasi kemasan', 'Masukkan ukuran, pilih model kemasan, lalu unggah artwork untuk melihat gambaran tampilannya pada dus, box jendela, atau paper bag.'),
            ('tata-letak-cetak.html', ICO['layout'], 'Tata letak cetak', 'Atur ukuran media dan objek, geser serta perbesar artwork, lalu lihat berapa objek yang muat dalam satu lembar.')]
    cards = ''.join(f'<a class="hubrow" href="{h}"><span class="hubrow__ico">{i}</span><span class="hubrow__t">{t}</span><span class="hubrow__d">{d}</span><span class="hubrow__go">Buka{ICO["arrow"]}</span></a>' for h, i, t, d in rows)
    body = page_head('Alat bantu', 'Tiga alat untuk menyiapkan kebutuhan cetak dan kemasan Anda sebelum berdiskusi dengan tim kami.') + f'<section class="section section--tight"><div class="wrap hub">{cards}</div></section>' + cta_band('')
    page('alat-bantu.html', 'alat', 'Alat Bantu Pesanan Cetak & Packaging — Dian Raya Surabaya',
         'Alat bantu Dian Raya: susun pesanan, simulasi kemasan, dan tata letak cetak. Siapkan kebutuhan lalu kirim ke WhatsApp.', body, prio=0.8)


def opts(lst):
    return ''.join(f'<option>{E(x)}</option>' for x in lst)


def build_tool_est():
    grouped = ''
    for k, l, i in CATS:
        ps = [p for p in products if p['cats'][0] == k]
        if ps:
            grouped += f'<optgroup label="{l}">' + ''.join(f'<option value="{p["slug"]}">{E(p["name"])}</option>' for p in ps) + '</optgroup>'
    fin = ''.join(f'<label class="check"><input type="checkbox" name="finishing" value="{E(f)}"><span>{E(f)}</span></label>' for f in TOOL_OPTIONS['finishings'])
    body = subnav('est') + page_head('Susun pesanan', 'Isi yang Anda tahu, sisanya biar tim kami bantu. Ringkasan di sebelah kanan siap dikirim ke WhatsApp.') + f'''
<section class="section section--tight"><div class="wrap tool">
  <form class="tool__form" data-est-form novalidate>
    <fieldset><legend>Produk</legend>
      <div class="field"><label for="e-produk">Pilih produk</label><select id="e-produk" name="produk"><option value="">Belum memilih / produk lain</option>{grouped}</select></div>
      <div class="field"><label for="e-lain">Atau tulis jenis produk</label><input id="e-lain" name="lain" placeholder="mis. dus kue, kartu garansi"></div>
    </fieldset>
    <fieldset><legend>Ukuran jadi (cm)</legend>
      <div class="field-row field-row--3">
        <div class="field"><label for="e-p">Panjang</label><input id="e-p" name="p" type="number" min="0" step="0.1" inputmode="decimal"></div>
        <div class="field"><label for="e-l">Lebar</label><input id="e-l" name="l" type="number" min="0" step="0.1" inputmode="decimal"></div>
        <div class="field"><label for="e-t">Tinggi (jika ada)</label><input id="e-t" name="t" type="number" min="0" step="0.1" inputmode="decimal"></div>
      </div>
    </fieldset>
    <fieldset><legend>Bahan dan finishing</legend>
      <div class="field"><label for="e-bahan">Preferensi bahan</label><select id="e-bahan" name="bahan"><option value="">Belum tahu, mohon rekomendasi</option>{opts(TOOL_OPTIONS['materials'])}</select></div>
      <div class="checks" role="group" aria-label="Finishing">{fin}</div>
      <p class="hint">Ketersediaan bahan dan finishing dikonfirmasi tim Dian Raya.</p>
    </fieldset>
    <fieldset><legend>Jumlah dan desain</legend>
      <div class="field"><label for="e-qty">Jumlah pesanan</label><input id="e-qty" name="qty" type="number" min="1" step="1" inputmode="numeric" placeholder="mis. 1000"></div>
      <div class="qchips" role="group" aria-label="Pilih jumlah cepat">{''.join(f'<button type="button" class="chip" data-qty="{n}">{n:,}</button>'.replace(',', '.') for n in (100, 500, 1000, 5000))}</div>
      <div class="radios" role="radiogroup" aria-label="Status desain">
        <label class="check"><input type="radio" name="desain" value="Desain sudah siap" checked><span>Desain sudah siap</span></label>
        <label class="check"><input type="radio" name="desain" value="Perlu dibuatkan desain"><span>Perlu dibuatkan desain</span></label>
      </div>
      <div class="field"><label for="e-target">Target selesai (opsional)</label><input id="e-target" name="target" type="date"></div>
      <div class="field"><label for="e-catatan">Catatan tambahan</label><textarea id="e-catatan" name="catatan" rows="3"></textarea></div>
    </fieldset>
  </form>
  <aside class="tool__result" aria-live="polite">
    <h2>Ringkasan pesanan</h2>
    <dl class="summary" data-est-summary></dl>
    <div class="estimate" data-est-price></div>
    <div class="tool__act">
      <a class="btn btn--primary btn--lg" data-est-wa href="{wa_link()}" target="_blank" rel="noopener">{ICO['whatsapp']}Kirim ke WhatsApp</a>
      <button class="btn btn--ghost" type="button" data-est-copy>Salin ringkasan</button>
    </div>
    <p class="hint" data-est-status role="status"></p>
  </aside>
</div></section>'''
    page('estimasi-pesanan.html', 'alat', 'Susun Pesanan Cetak & Packaging — Dian Raya Surabaya',
         'Susun kebutuhan pesanan cetak dan packaging: produk, ukuran, bahan, finishing, dan jumlah. Kirim ringkasannya ke WhatsApp Dian Raya.',
         body, extra_js=['tool-estimasi.js'], prio=0.8)


def build_tool_pack():
    body = subnav('pack') + page_head('Simulasi kemasan', 'Gambaran visual saja. Bentuk dan ukuran final dikonfirmasi tim produksi.') + f'''
<section class="section section--tight"><div class="wrap tool tool--preview">
  <div class="tool__stage">
    <div class="stage" data-pk-stage><canvas data-pk-canvas width="800" height="600" role="img" aria-label="Pratinjau kemasan"></canvas></div>
    <div class="seg" role="group" aria-label="Sudut pandang"><button type="button" class="is-on" data-pk-view="3d" aria-pressed="true">Tampak 3D</button><button type="button" data-pk-view="front" aria-pressed="false">Tampak depan</button></div>
    <p class="hint">Pratinjau 2D sederhana. Ini bukan dieline dan bukan jaminan bentuk akhir.</p>
  </div>
  <form class="tool__form" data-pk-form novalidate>
    <fieldset><legend>Model kemasan</legend>
      <div class="radios radios--cards" role="radiogroup" aria-label="Model kemasan">
        <label class="rcard"><input type="radio" name="model" value="box" checked><span><b>Dus / box</b><small>Kotak tertutup</small></span></label>
        <label class="rcard"><input type="radio" name="model" value="window"><span><b>Box jendela</b><small>Dengan jendela di depan</small></span></label>
        <label class="rcard"><input type="radio" name="model" value="bag"><span><b>Paper bag</b><small>Dengan tali</small></span></label>
      </div>
    </fieldset>
    <fieldset><legend>Ukuran (cm)</legend>
      <div class="field-row field-row--3">
        <div class="field"><label for="k-p" data-pk-lp>Panjang</label><input id="k-p" name="p" type="number" min="1" step="0.5" value="12" inputmode="decimal"></div>
        <div class="field"><label for="k-l" data-pk-ll>Lebar</label><input id="k-l" name="l" type="number" min="1" step="0.5" value="6" inputmode="decimal"></div>
        <div class="field"><label for="k-t" data-pk-lt>Tinggi</label><input id="k-t" name="t" type="number" min="1" step="0.5" value="16" inputmode="decimal"></div>
      </div>
    </fieldset>
    <fieldset><legend>Tampilan</legend>
      <div class="field"><label for="k-warna">Warna dasar</label><input id="k-warna" name="warna" type="color" value="#ffffff"></div>
      <div class="field"><label for="k-art">Unggah artwork (PNG, JPG, atau SVG)</label><input id="k-art" name="art" type="file" accept="image/png,image/jpeg,image/svg+xml,image/webp"></div>
      <div class="radios" role="radiogroup" aria-label="Penerapan artwork">
        <label class="check"><input type="radio" name="wrap" value="front" checked><span>Artwork di sisi depan</span></label>
        <label class="check"><input type="radio" name="wrap" value="all"><span>Artwork di semua sisi</span></label>
      </div>
      <button type="button" class="btn btn--ghost btn--sm" data-pk-clear hidden>Hapus artwork</button>
    </fieldset>
    <fieldset><legend>Bahan</legend>
      <div class="field"><label for="k-bahan">Preferensi bahan</label><select id="k-bahan" name="bahan"><option value="">Belum tahu, mohon rekomendasi</option>{opts(TOOL_OPTIONS['materials'])}</select></div>
    </fieldset>
    <div class="tool__act"><a class="btn btn--primary btn--lg" data-pk-wa href="{wa_link()}" target="_blank" rel="noopener">{ICO['whatsapp']}Konsultasi lewat WhatsApp</a></div>
    <p class="hint">Artwork tetap di perangkat Anda dan tidak diunggah ke server. Lampirkan file asli saat chat WhatsApp.</p>
    <p class="summary-line" data-pk-sum></p>
  </form>
</div></section>'''
    page('simulasi-kemasan.html', 'alat', 'Simulasi Kemasan & Packaging — Dian Raya Surabaya',
         'Simulasikan tampilan artwork pada dus, box jendela, atau paper bag. Atur ukuran, unggah desain, lalu konsultasi lewat WhatsApp Dian Raya.',
         body, extra_js=['tool-kemasan.js'], prio=0.8)


def build_tool_layout():
    body = subnav('lay') + page_head('Tata letak cetak', 'Alat bantu visual untuk melihat susunan objek pada lembar cetak. Bukan pemeriksaan teknis file.') + f'''
<section class="section section--tight"><div class="wrap tool tool--preview">
  <div class="tool__stage">
    <div class="stage stage--sheet" data-ly-stage><svg data-ly-svg role="img" aria-label="Pratinjau tata letak pada lembar cetak" xmlns="http://www.w3.org/2000/svg"></svg></div>
    <p class="metrics" data-ly-metrics aria-live="polite"></p>
    <p class="hint">Seret artwork di pratinjau untuk menggeser posisinya. Tim Dian Raya tetap memeriksa file Anda sebelum produksi.</p>
  </div>
  <form class="tool__form" data-ly-form novalidate>
    <fieldset><legend>Media cetak</legend>
      <div class="field"><label for="l-media">Ukuran media</label><select id="l-media" name="media">
        <option value="210x297">A4 (210 × 297 mm)</option><option value="297x420">A3 (297 × 420 mm)</option>
        <option value="329x483">A3+ (329 × 483 mm)</option><option value="215x330">F4 (215 × 330 mm)</option><option value="custom">Kustom</option></select></div>
      <div class="field-row" data-ly-custom hidden>
        <div class="field"><label for="l-mw">Lebar (mm)</label><input id="l-mw" name="mw" type="number" min="50" value="300" inputmode="decimal"></div>
        <div class="field"><label for="l-mh">Tinggi (mm)</label><input id="l-mh" name="mh" type="number" min="50" value="450" inputmode="decimal"></div>
      </div>
      <div class="seg" role="group" aria-label="Orientasi media"><button type="button" class="is-on" data-ly-orient="p" aria-pressed="true">Tegak</button><button type="button" data-ly-orient="l" aria-pressed="false">Mendatar</button></div>
    </fieldset>
    <fieldset><legend>Objek yang dicetak</legend>
      <div class="field"><label for="l-jenis">Jenis produk</label><select id="l-jenis" name="jenis">
        <option value="90x55">Kartu nama (90 × 55 mm)</option><option value="86x54">ID card (86 × 54 mm)</option>
        <option value="105x148">Brosur / flyer A6 (105 × 148 mm)</option><option value="148x210">Brosur / flyer A5 (148 × 210 mm)</option>
        <option value="50x50">Stiker / label (50 × 50 mm)</option><option value="custom">Ukuran kustom</option></select></div>
      <div class="field-row"><div class="field"><label for="l-ow">Lebar (mm)</label><input id="l-ow" name="ow" type="number" min="5" value="90" step="0.5" inputmode="decimal"></div>
        <div class="field"><label for="l-oh">Tinggi (mm)</label><input id="l-oh" name="oh" type="number" min="5" value="55" step="0.5" inputmode="decimal"></div></div>
      <div class="field-row field-row--3"><div class="field"><label for="l-margin">Margin (mm)</label><input id="l-margin" name="margin" type="number" min="0" value="5" step="0.5" inputmode="decimal"></div>
        <div class="field"><label for="l-gap">Jarak (mm)</label><input id="l-gap" name="gap" type="number" min="0" value="3" step="0.5" inputmode="decimal"></div>
        <div class="field"><label for="l-bleed">Bleed (mm)</label><input id="l-bleed" name="bleed" type="number" min="0" value="0" step="0.5" inputmode="decimal"></div></div>
      <label class="check"><input type="checkbox" name="marks" checked><span>Tampilkan garis potong</span></label>
      <label class="check"><input type="checkbox" name="rotate" checked><span>Putar objek 90° jika lebih muat</span></label>
    </fieldset>
    <fieldset><legend>Mode layout</legend>
      <div class="radios radios--cards" role="radiogroup" aria-label="Mode layout">
        <label class="rcard"><input type="radio" name="mode" value="auto" checked><span><b>Isi penuh</b><small>Otomatis sebanyak mungkin</small></span></label>
        <label class="rcard"><input type="radio" name="mode" value="grid"><span><b>Atur kolom × baris</b><small>Jumlah sesuai pilihan</small></span></label>
        <label class="rcard"><input type="radio" name="mode" value="single"><span><b>Satu objek</b><small>Di tengah lembar</small></span></label>
      </div>
      <div class="field-row" data-ly-grid hidden><div class="field"><label for="l-cols">Kolom</label><input id="l-cols" name="cols" type="number" min="1" value="2" inputmode="numeric"></div>
        <div class="field"><label for="l-rows">Baris</label><input id="l-rows" name="rows" type="number" min="1" value="2" inputmode="numeric"></div></div>
    </fieldset>
    <fieldset><legend>Artwork</legend>
      <div class="field"><label for="l-art">Unggah artwork (PNG, JPG, atau SVG)</label><input id="l-art" name="art" type="file" accept="image/png,image/jpeg,image/svg+xml,image/webp"></div>
      <div class="seg" role="group" aria-label="Penyesuaian artwork"><button type="button" class="is-on" data-ly-fit="cover" aria-pressed="true">Penuhi objek</button><button type="button" data-ly-fit="contain" aria-pressed="false">Muat utuh</button></div>
      <div class="field"><label for="l-zoom">Skala artwork <output data-ly-zoomv>100%</output></label><input id="l-zoom" name="zoom" type="range" min="100" max="300" value="100"></div>
      <div class="field-row"><div class="field"><label for="l-x">Geser horizontal</label><input id="l-x" name="x" type="range" min="-50" max="50" value="0"></div>
        <div class="field"><label for="l-y">Geser vertikal</label><input id="l-y" name="y" type="range" min="-50" max="50" value="0"></div></div>
      <button type="button" class="btn btn--ghost btn--sm" data-ly-reset>Setel ulang posisi</button>
    </fieldset>
    <fieldset><legend>Jumlah kebutuhan (opsional)</legend>
      <div class="field"><label for="l-qty">Jumlah objek yang dibutuhkan</label><input id="l-qty" name="qty" type="number" min="1" inputmode="numeric" placeholder="mis. 1000"></div>
    </fieldset>
    <div class="tool__act"><a class="btn btn--primary btn--lg" data-ly-wa href="{wa_link()}" target="_blank" rel="noopener">{ICO['whatsapp']}Kirim konfigurasi ke WhatsApp</a></div>
  </form>
</div></section>'''
    page('tata-letak-cetak.html', 'alat', 'Tata Letak Cetak — Dian Raya Printing & Packaging',
         'Atur ukuran media, posisi artwork, dan jumlah objek per lembar cetak. Alat bantu visual dari Dian Raya, lalu kirim konfigurasi ke WhatsApp.',
         body, extra_js=['tool-layout.js'], prio=0.8)


def build_misc():
    body = f'''<section class="page-head"><div class="wrap"><h1>Halaman tidak ditemukan</h1><p class="lead">Halaman yang Anda cari tidak ada atau sudah dipindahkan.</p>
<div class="row-act"><a class="btn btn--primary" href="index.html">Ke beranda</a><a class="btn btn--ghost" href="produk.html">Lihat produk</a></div></div></section>'''
    write('404.html', head('Halaman tidak ditemukan — Dian Raya', 'Halaman tidak ditemukan.', '404.html', '') + header('', '') + body + footer('') + scripts(''), sitemap=False)
    smap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.w3.org/2000/sitemap/0.9">\n'.replace('sitemap/0.9', 'schemas/sitemap/0.9')
    for path, prio in PAGES:
        loc = CONFIG['base_url'] + '/' + ('' if path == 'index.html' else path)
        smap += f'  <url><loc>{loc}</loc><priority>{prio}</priority></url>\n'
    smap += '</urlset>\n'
    write('sitemap.xml', smap, sitemap=False)
    write('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {CONFIG["base_url"]}/sitemap.xml\n', sitemap=False)


if __name__ == '__main__':
    build_data_js()
    build_home(); build_products(); build_gallery(); build_about(); build_contact()
    build_tools_hub(); build_tool_est(); build_tool_pack(); build_tool_layout(); build_misc()
    print('OK', len(PAGES), 'halaman')
