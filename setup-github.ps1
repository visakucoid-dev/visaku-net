# Setup GitHub otomatis untuk visaku.net — jalankan di PowerShell, di folder ini:
#   powershell -ExecutionPolicy Bypass -File .\setup-github.ps1
Set-Location $PSScriptRoot
$user = Read-Host "Username GitHub Anda"
if (-not $user) { Write-Host "Username kosong, dibatalkan."; exit 1 }
$repo = "visaku-net"

Write-Host "`n[1/3] Buat repo KOSONG & PUBLIK bernama '$repo' (tanpa README/.gitignore). Halaman GitHub akan dibuka..." -ForegroundColor Cyan
Start-Process "https://github.com/new?name=$repo&visibility=public"
Read-Host "Setelah klik 'Create repository', tekan Enter di sini"

Write-Host "`n[2/3] Mengirim kode (login GitHub akan muncul di browser)..." -ForegroundColor Cyan
git remote remove origin 2>$null
git remote add origin "https://github.com/$user/$repo.git"
git push -u origin main
if ($LASTEXITCODE -ne 0) { Write-Host "Push gagal. Pastikan repo sudah dibuat & login benar, lalu jalankan ulang." -ForegroundColor Red; exit 1 }

Write-Host "`n[3/3] Membuka pengaturan Pages & Actions..." -ForegroundColor Cyan
Start-Process "https://github.com/$user/$repo/settings/pages"
Write-Host @"

Lakukan di halaman yang terbuka:
  1. Pages  > Build and deployment > Source = 'GitHub Actions'
  2. Settings > Actions > General > Workflow permissions = 'Read and write permissions' > Save
  3. Tab Actions > 'Auto update & deploy visaku.net' > Run workflow
Setelah hijau, situs hidup di https://$user.github.io/$repo/ lalu sambungkan domain (lihat SETUP-GITHUB.md bagian 5).
"@
Start-Process "https://github.com/$user/$repo/actions"
