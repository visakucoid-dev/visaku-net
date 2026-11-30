# Perbarui berita & bangun ulang situs (jalankan manual atau lewat Task Scheduler)
Set-Location $PSScriptRoot
python update_news.py
python build.py
Write-Host "Selesai. Unggah isi folder ini ke hosting bila tidak memakai GitHub Pages." 
