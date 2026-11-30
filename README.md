# visaku.net

Situs statis dwibahasa (Indonesia di akar situs, Inggris di `/en/`) — 100 halaman, 44 layanan.

## Struktur
- `index.html`, `layanan/index.html` (katalog + filter), `layanan/<slug>.html` (44 halaman detail),
  `panduan.html`, `faq.html`, `tentang.html`, `kontak.html`, `404.html`, `sitemap.xml`, `robots.txt`
- `assets/` — logo Visaku asli (diambil dari visaku.id), versi putih, favicon, OG image
- `css/style.css`, `js/main.js`, `js/search-index.js` (dibuat otomatis)

## Mengubah konten
Semua konten ada di file Python, lalu bangun ulang:

```powershell
python build.py
```

- `data_core.py` — kontak (WhatsApp/email), kategori, layanan Izin Tinggal
- `data_more.py` — Visa, TKA, Pendukung, Pelaporan, Usaha, Visa Luar Negeri
- `content.py` — FAQ, glosarium, tabel perbandingan, alur, Visa Finder (ID)
- `data_en_a.py`, `data_en_b.py`, `content_en.py` — terjemahan Inggris (layanan, FAQ, glosarium). Label UI dua bahasa ada di `build.py` via `tr(id, en)`

Tidak perlu mengedit HTML secara manual — file HTML dibuat ulang oleh `build.py`.

## Deploy
Unggah isi folder ini ke hosting statis (cPanel/Rumahweb, Netlify, Vercel, Cloudflare Pages).
File `*.py`, `README.md` boleh dikecualikan dari unggahan.

## Catatan
- Formulir kontak membuka WhatsApp dengan pesan terisi (tidak ada backend / penyimpanan data).
- Font Google (Cormorant Garamond & Inter) dimuat dari internet; ada fallback bawaan.
- Informasi persyaratan bersifat umum — verifikasi tarif PNBP & aturan terbaru sebelum publikasi.

## Update otomatis & SEO
- `update_news.py` mengambil kabar KITAS/visa/imigrasi terbaru (Google News RSS, termasuk Ditjen Imigrasi) → `data/news.json`.
  Hanya judul, sumber, tanggal, dan tautan yang disimpan (bukan isi artikel). Berita kriminal/olahraga/paspor WNI disaring.
- `build.py` menghasilkan: halaman `berita/` (ID & EN), widget di beranda, blok "Kabar terbaru terkait" di tiap layanan,
  `feed.xml` (RSS), `sitemap.xml` dengan `lastmod` jujur, `llms.txt` (untuk AI search), `robots.txt`, structured data (JSON-LD).
- `seo_ping.py` memberi tahu Bing/Yandex (IndexNow) tentang halaman yang berubah.
- `.github/workflows/auto-update.yml` menjalankan semuanya **otomatis setiap 6 jam** dan menerbitkan ke GitHub Pages.
  Setup satu kali: push folder ini ke repo GitHub (branch `main`) → Settings › Pages › Source: *GitHub Actions* → arahkan DNS visaku.net.
- Tanpa GitHub: jalankan `update.ps1` (bisa dijadwalkan lewat Task Scheduler / cron cPanel), lalu unggah hasilnya.
