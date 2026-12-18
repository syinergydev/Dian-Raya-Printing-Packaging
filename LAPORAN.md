# Laporan — Website Dian Raya Printing & Packaging

## Tahap A — Audit sumber
**Dian-Raya-Website-Reference.zip** (366 file): `index.html`, `contact-us.html`, 14 halaman kategori, 45 foto produk unik (hanya thumbnail 300×300), 6 banner promosi 1400×600, 4 foto produksi 900×450, logo 185×64.
- Kategori: Packaging (22), Stationery (10), Label/Stiker (6), Kalender (3), Brosur (3), Paper Bag (2), Amplop (2), Formulir (1). **Kosong di arsip:** Kop Surat, Buku Pelajaran, Buku Tulis, Label, Wrapping Paper, Katalog Produk (tetap dipertahankan sebagai kategori).
- **Tidak ada di arsip:** halaman detail produk, halaman Tentang Kami, artikel, harga (semua "Call"), spesifikasi bahan, email.
- Banner promosi memuat teks/logo/nomor telepon yang sudah menyatu dengan gambar, sehingga dipotong (crop) hanya pada bagian produk.

**REJEKICETAK-WEBSITE.zip** (1.448 file): tiga alat ditemukan — `alat-numerator.html` (penomoran nota di kertas), `kalkulator-huruf.html` (simulasi 3D + rincian harga), `alat-cetak-foto.html` (tata letak cetak foto). Hanya konsepnya yang diadaptasi; tidak ada nama, teks, foto, atau kode yang disalin.

## Halaman (54)
Beranda, Produk (filter 14 kategori), 45 halaman detail produk, Galeri (lightbox), Tentang, Kontak, Alat Bantu (hub), Susun Pesanan, Simulasi Kemasan, Tata Letak Cetak, 404, sitemap.xml, robots.txt.

## Tiga alat (frontend murni, berjalan di browser)
1. **Susun pesanan** — produk, ukuran, bahan, finishing, jumlah, desain → ringkasan + WhatsApp + salin. Estimasi harga HANYA muncul jika `PRICING` di `_build/build.py` diisi pemilik.
2. **Simulasi kemasan** — dus, box jendela, paper bag; ukuran; unggah artwork (diproses lokal); tampak 3D/depan.
3. **Tata letak cetak** — media A4/A3/A3+/F4/kustom, objek, margin/jarak/bleed, mode isi penuh / kolom×baris / satu objek, geser & skala artwork, hitung objek per lembar dan lembar yang dibutuhkan.

## Pengujian yang dijalankan
7 lebar layar (320, 375, 390, 430, 768, 1024, 1440) × 11 halaman: tanpa error konsol/JS, tanpa scroll horizontal halaman. Ketiga alat, filter katalog, lightbox, validasi formulir diuji interaktif. Pengujian di browser nyata (perangkat fisik) belum dilakukan.

## Data yang masih dibutuhkan dari pemilik
1. **URL video Facebook langsung** (`fb_video` di build.py). Tautan share yang diberikan belum tentu video; sampai diisi, tombol membuka Facebook.
2. **Foto resolusi tinggi**: semua foto produk hanya 300 px; hero memakai potongan banner promosi. Disarankan foto asli ≥1600 px.
3. **Logo vektor** (SVG/PNG transparan); saat ini logo JPG 185×64.
4. **Harga dan rumus** untuk Alat 1; **daftar bahan/finishing resmi** (isi saat ini placeholder umum di `TOOL_OPTIONS`, harus dikonfirmasi).
5. Teks "Tentang" lebih lengkap (sejarah, kapasitas mesin, sertifikasi) — saat ini hanya fakta dari arsip. Artikel: tidak ada di arsip, belum dibuat.
6. Domain final (`base_url`) untuk canonical, sitemap, dan Open Graph.
7. Formulir kontak hanya membuka WhatsApp; belum ada backend/email.

## Catatan desain
Hero: tiga foto crossfade 6 detik tanpa panah, dengan bilah progres; berhenti di tab tersembunyi dan mengikuti prefers-reduced-motion. Tablet (<1100px) memakai hero bertumpuk agar teks tidak menimpa produk.

## Cara membangun ulang
`_build/build.py` membuat semua halaman dari data. Perlu `npm i simple-icons` untuk ikon WhatsApp/Facebook/Instagram. Belum ada deployment.
