# -*- coding: utf-8 -*-
"""Ambil berita terbaru seputar KITAS/visa Indonesia secara otomatis (tanpa API key, tanpa pengaturan).
Sumber: Google News RSS (termasuk Ditjen Imigrasi, Antara, media nasional). Hanya judul, sumber, tanggal, dan tautan
yang disimpan — isi artikel tidak disalin (hak cipta). Jalankan:  python update_news.py
"""
import datetime as dt, re, sys, urllib.parse, urllib.request, xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
import news

QUERIES = {
    "id": [
        "KITAS OR ITAS OR KITAP when:45d",
        "visa Indonesia imigrasi when:45d",
        "izin tinggal WNA imigrasi when:45d",
        'RPTKA OR "tenaga kerja asing" izin when:45d',
        '"golden visa" OR "second home visa" OR "visa nomad" Indonesia when:90d',
        "site:imigrasi.go.id when:60d",
        "visa on arrival OR bebas visa Indonesia when:45d",
        "naturalisasi OR kewarganegaraan WNA Indonesia when:90d",
    ],
    "en": [
        "Indonesia visa KITAS when:45d",
        'Indonesia "golden visa" OR "second home visa" OR "digital nomad visa" when:90d',
        "Indonesia immigration foreigners stay permit when:45d",
        "Indonesia visa on arrival OR visa-free when:45d",
    ],
}
KEEP_DAYS, MAX_ITEMS = 180, 160
UA = {"User-Agent": "Mozilla/5.0 (compatible; VisakuNewsBot/1.0; +https://visaku.net)"}


def fetch(q, lang):
    hl, gl, ceid = ("id", "ID", "ID:id") if lang == "id" else ("en", "ID", "ID:en")
    url = f"https://news.google.com/rss/search?q={urllib.parse.quote(q)}&hl={hl}&gl={gl}&ceid={ceid}"
    raw = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=25).read()
    out = []
    for it in ET.fromstring(raw).findall(".//item"):
        title = (it.findtext("title") or "").strip()
        src_el = it.find("source")
        src = (src_el.text or "").strip() if src_el is not None else ""
        if src and title.endswith(" - " + src):
            title = title[: -(len(src) + 3)].strip()
        try:
            d = parsedate_to_datetime(it.findtext("pubDate")).astimezone(dt.timezone.utc)
        except Exception:
            continue
        link = (it.findtext("link") or "").strip()
        if title and link:
            out.append(dict(t=title, s=src or "—", d=d.strftime("%Y-%m-%d"), u=link, l=lang))
    return out


def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()[:90]


def words(t):
    return {w for w in re.findall(r"[a-z0-9]+", t.lower()) if len(w) > 3}


def stems(t):
    """Akar kata kasar (6 huruf, awalan di- dibuang) agar 'deportasi' dan 'dideportasi' dianggap sama."""
    out = set()
    for w in re.findall(r"[a-z0-9]+", t.lower()):
        if len(w) <= 3:
            continue
        if w.startswith("di") and len(w) > 6:
            w = w[2:]
        elif w.startswith("ber") and len(w) > 7:
            w = w[3:]
        out.add(w[:6])
    return out


def similar(it, merged):
    """Buang berita kembar (judul sangat mirip dari media berbeda, termasuk kejadian yang sama)."""
    a, sa = words(it["t"]), stems(it["t"])
    for o in merged[:80]:
        if o["l"] != it["l"]:
            continue
        b = words(o["t"])
        if a and b and len(a & b) / len(a | b) >= 0.55:
            return True
        sb = stems(o["t"])
        inter = len(sa & sb)
        if inter >= 3 and sa and sb and inter / min(len(sa), len(sb)) >= 0.5:
            return True
    return False


def main():
    data = news.load()
    old = data.get("items", [])
    fresh, errors = [], 0
    for lang, qs in QUERIES.items():
        for q in qs:
            try:
                fresh += fetch(q, lang)
            except Exception as e:  # jaringan putus -> pertahankan data lama
                errors += 1
                print("WARN", q, e, file=sys.stderr)
    if not fresh:
        print("Tidak ada data baru; data lama dipertahankan.")
        return 0
    cutoff = (dt.date.today() - dt.timedelta(days=KEEP_DAYS)).isoformat()
    merged, seen = [], set()
    for it in sorted(fresh + old, key=lambda x: x["d"], reverse=True):
        if it["d"] < cutoff or not news.usable(it):
            continue
        k = (it["l"], norm(it["t"]))
        if k in seen or similar(it, merged):
            continue
        seen.add(k)
        it["tp"] = news.classify(it["t"])
        merged.append(it)
    merged = merged[:MAX_ITEMS]
    added = len({(i["l"], norm(i["t"])) for i in merged} - {(i["l"], norm(i["t"])) for i in old})
    news.save({"updated": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "items": merged})
    print(f"OK: {len(merged)} berita tersimpan (+{added} baru), {errors} kueri gagal.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
