# -*- coding: utf-8 -*-
"""Beritahu mesin pencari (Bing, Yandex, dll. via IndexNow) tentang halaman yang berubah hari ini. Tanpa akun/pengaturan."""
import datetime as dt, hashlib, json, os, sys, urllib.request

SITE = "https://visaku.net"
KEY = hashlib.md5(b"visaku.net-indexnow").hexdigest()
ROOT = os.path.dirname(os.path.abspath(__file__))

def main():
    lm = json.load(open(os.path.join(ROOT, "data", "lastmod.json"), encoding="utf-8"))
    today = dt.date.today().isoformat()
    urls = []
    for path, v in lm.items():
        if v["d"] != today:
            continue
        u = path[:-len("index.html")] if path.endswith("index.html") and path.count("/") == 0 else path
        if path == "en/index.html":
            u = "en/"
        urls.append(f"{SITE}/{u}")
    if not urls:
        print("Tidak ada halaman berubah."); return 0
    body = json.dumps({"host": "visaku.net", "key": KEY, "keyLocation": f"{SITE}/{KEY}.txt", "urlList": urls[:9000]}).encode()
    try:
        req = urllib.request.Request("https://api.indexnow.org/IndexNow", data=body, headers={"Content-Type": "application/json; charset=utf-8"})
        r = urllib.request.urlopen(req, timeout=30)
        print("IndexNow:", r.status, len(urls), "URL")
    except Exception as e:
        print("IndexNow gagal (tidak fatal):", e)
    return 0

if __name__ == "__main__":
    sys.exit(main())
