# Aktivasi auto-update (sekali saja, ±10 menit)

Repo git lokal sudah siap (branch `main`, 1 commit). Tinggal kirim ke GitHub.

## 1. Buat repo kosong di GitHub
1. Buka https://github.com/new
2. Nama: `visaku-net` · **Public** (GitHub Pages gratis butuh repo publik) · jangan centang README/.gitignore.
3. Create repository.

## 2. Kirim kode (PowerShell di folder ini)
```powershell
git remote add origin https://github.com/NAMA-AKUN-ANDA/visaku-net.git
git push -u origin main
```

## 3. Aktifkan Pages
Repo › **Settings › Pages › Build and deployment › Source: GitHub Actions**.

## 4. Jalankan pertama kali
Repo › **Actions › Auto update & deploy visaku.net › Run workflow**. Selanjutnya jalan sendiri tiap 6 jam.
(Pastikan Settings › Actions › General › Workflow permissions = *Read and write*.)

## 5. Domain visaku.net
Di panel DNS domain:
| Tipe | Host | Nilai |
|---|---|---|
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| CNAME | www | NAMA-AKUN-ANDA.github.io |

Lalu Settings › Pages › Custom domain = `visaku.net` › centang **Enforce HTTPS** (setelah sertifikat terbit).

## 6. Daftarkan ke mesin pencari (sekali, opsional tapi dianjurkan)
- Google Search Console → tambah `visaku.net` → kirim `https://visaku.net/sitemap.xml`.
- Bing Webmaster Tools → import dari Search Console.
IndexNow (Bing/Yandex) sudah otomatis lewat `seo_ping.py`.
