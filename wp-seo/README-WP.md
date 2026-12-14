# Visaku Rank Engine — paket SEO untuk situs WordPress (id, co.id, co, org, sbs)

> Nama plugin: **Visaku Rank Engine** (v1.3.1, satu file, nama fungsi unik). Pasang lewat `wp-seo/visaku-rank-engine.zip` (Plugins → Add New → Upload). Hapus dulu semua versi lama (folder visaku-seo-engine*, visaku-rank-engine*-OFF, file mu-plugins/visaku-seo-engine.php*).
> Saklar per situs di file: `indexnow`, `autolinks`, `auto_news` (kabar otomatis di beranda).

Tanpa ubah DNS, tanpa pindah hosting. Satu file PHP per situs, dipasang lewat cPanel Rumahweb.

## Apa yang dikerjakan otomatis
| Fitur | Efek SEO |
|---|---|
| Judul & deskripsi beranda bersih dan **unik per domain** | Mengganti judul menggelembung/berulang (mis. di visaku.co.id) |
| Hapus `<meta keywords>` raksasa | HTML lebih ringan, tidak terkesan spam |
| `lang` & `og:locale` benar (id-ID / en-US) | Sinyal bahasa tepat (sebelumnya semua en-US) |
| JSON-LD: ProfessionalService + sameAs 6 domain + sosial, Breadcrumb, Article | Entitas merek tunggal, peluang rich result & knowledge panel |
| noindex untuk tag/tanggal/penulis/lampiran/pencarian/arsip halaman ke-2 | Anggaran crawl fokus ke halaman bernilai |
| `max-image-preview:large`, `max-snippet:-1` | Cuplikan & gambar besar di hasil pencarian |
| IndexNow otomatis saat publish + harian | Bing, Yandex, DuckDuckGo (lewat indeks Bing) cepat menemukan halaman |
| `llms.txt` dinamis & robots.txt untuk bot AI | Terlihat di pencarian AI (ChatGPT, Claude, Perplexity, Gemini) |
| Redirect www ↔ non-www sesuai pengaturan WordPress (anti-loop) | Tidak ada duplikat host |
| Hapus emoji/embed/generator, alt gambar otomatis, `decoding=async` | Core Web Vitals lebih baik |
| Header keamanan (nosniff, referrer, HSTS) | Sinyal kepercayaan |
| Tautan internal otomatis (hanya situs sendiri, maks 3/halaman) | Memperkuat halaman penting |
| Shortcode `[visaku_news]` | **Kabar KITAS/visa terbaru otomatis** (dari visaku.net, tiap 6 jam) — tanpa input manual |

Aman bersama AIOSEO/Yoast/RankMath: tidak menggandakan data terstruktur yang sudah ada, dan semua fungsi dibungkus penanganan galat.

## Pasang (±5 menit per situs)
1. Login cPanel Rumahweb → **File Manager** → buka folder situs (mis. `public_html` untuk visaku.id).
2. Masuk ke `wp-content/`. Jika belum ada folder `mu-plugins`, **buat** (huruf kecil semua).
3. Unggah `visaku-seo-engine.php` ke `wp-content/mu-plugins/`. Langsung aktif.
4. Ulangi untuk tiap domain (file **sama**; ia mengenali domainnya sendiri).
5. Jika memakai cache (LiteSpeed/WP Rocket): **purge cache** sekali.

**Coba satu situs dulu** (mis. visaku.org), cek halaman berfungsi normal, baru lanjut ke yang lain.
Kalau terjadi masalah: hapus file itu lewat File Manager — situs kembali seperti semula.

## Cek hasil
- Lihat sumber halaman beranda: ada `<title>` baru, `application/ld+json id="vsk-seo-jsonld"`, tidak ada `meta keywords`.
- `https://DOMAIN/llms.txt` menampilkan daftar halaman.
- `https://DOMAIN/robots.txt` memuat blok "Visaku SEO Engine" (jika tidak ada file robots.txt fisik).
- Uji di https://search.google.com/test/rich-results dan https://validator.schema.org.

## Kabar otomatis di halaman
Tambahkan shortcode di Elementor (widget *Shortcode*) pada beranda/sidebar/footer:
```
[visaku_news limit="6"]
```
Bahasa mengikuti domain (id untuk .id/.co.id/.org, en untuk .co/.sbs). Diperbarui otomatis; tautan ke sumber memakai `nofollow`.

## Menyesuaikan
Buka file, bagian **1. KONFIGURASI**:
- `home_title` / `home_desc` — judul & deskripsi beranda per domain.
- `auto_links` — kata kunci → halaman internal.
- `verify` — token verifikasi Google/Bing: `'verify' => array('google' => 'TOKEN', 'bing' => 'TOKEN')`.

## Verifikasi Google & Bing per domain (tanpa DNS)
Di Search Console pilih **URL prefix** → metode **HTML tag** → salin kode `content="..."` ke `verify.google` di file → unggah ulang → klik Verify. Lalu kirim sitemap: `wp-sitemap.xml` (atau sitemap AIOSEO).
Bing Webmaster Tools bisa *Import from Google Search Console*.
