# -*- coding: utf-8 -*-
"""Generator situs statis visaku.net (ID + EN)  ->  python build.py"""
import json, os, shutil, hashlib, datetime as dt, html as _html
from urllib.parse import quote
import data_core as DC
from data_core import (WA_NUMBER, WA_DISPLAY, EMAIL, HOURS, CATEGORIES, IZIN_TINGGAL)
from data_more import VISA, TKA, PENDUKUNG, LAPOR, USAHA, LUAR_NEGERI
import content as CID
import content_en as CEN
import news as NW
import data_en_a as DA
import data_en_b as DB  # noqa: F401  (mengisi DA.E)

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://visaku.net"
SERVICES_ID = IZIN_TINGGAL + VISA + TKA + PENDUKUNG + LAPOR + USAHA + LUAR_NEGERI
CAT_ID = {c["id"]: c for c in CATEGORIES}
E = _html.escape

LANG = "id"; B = ""; PFX = ""; PATH = "index.html"


def _asset_ver():
    h = hashlib.md5()
    for f in ("css/style.css", "css/vsk.css", "js/main.js"):
        try:
            h.update(open(os.path.join(ROOT, f), "rb").read())
        except OSError:
            pass
    return h.hexdigest()[:8]


ASSET_V = _asset_ver()


def EN():
    return LANG == "en"


def tr(a, b):
    return b if EN() else a


# ----------------------------------------------------------------- language-aware data
STEPS_IDS = {id(DC.STEPS_STAY): "STAY"}
from data_more import STEPS_VISA, STEPS_DOC, STEPS_COMPANY
STEPS_IDS.update({id(STEPS_VISA): "VISA", id(STEPS_DOC): "DOC", id(STEPS_COMPANY): "COMPANY"})


def sv(s):
    """Layanan dalam bahasa aktif."""
    if not EN():
        d = dict(s)
        d["steps"] = s["steps"] or DC.STEPS_STAY
        d["sub"] = s["en"]
        return d
    e = DA.E[s["slug"]]
    steps = e.get("steps")
    if not steps:
        key = STEPS_IDS.get(id(s["steps"]), "STAY") if s["steps"] is not None else "STAY"
        steps = DA.STEPS_MAP_EN[key]
    d = dict(s)
    d.update(name=e["name"], sub=e["sub"], short=e["short"], intro=e["intro"], facts=e["facts"], who=e["who"],
             reqs=e["reqs"], steps=steps, warn=e.get("warn", []), faqs=e.get("faqs", []), law=e.get("law"),
             tag=DA.TAG_EN.get(s["tag"], s["tag"]) if s["tag"] else None)
    return d


def SERVICES():
    return [sv(s) for s in SERVICES_ID]


def BY():
    return {s["slug"]: s for s in SERVICES()}


def cat(cid):
    c = dict(CAT_ID[cid])
    if EN():
        n, sub, bl = DA.CAT_EN[cid]
        c.update(name=n, en=sub, blurb=bl)
    return c


def cats():
    return [cat(c["id"]) for c in CATEGORIES]


def C():
    return CEN if EN() else CID


# ----------------------------------------------------------------- icons
ICONS = {
 "card": '<rect width="20" height="14" x="2" y="5" rx="2"/><path d="M2 10h20"/><path d="M6 15h4"/>',
 "plane": '<path d="M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2z"/>',
 "briefcase": '<rect width="20" height="14" x="2" y="7" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
 "repeat": '<path d="m17 2 4 4-4 4"/><path d="M3 11v-1a4 4 0 0 1 4-4h14"/><path d="m7 22-4-4 4-4"/><path d="M21 13v1a4 4 0 0 1-4 4H3"/>',
 "file": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M9 13h6M9 17h6"/>',
 "building": '<rect width="16" height="20" x="4" y="2" rx="2"/><path d="M9 22v-4h6v4"/><path d="M8 6h.01M12 6h.01M16 6h.01M8 10h.01M12 10h.01M16 10h.01M8 14h.01M12 14h.01M16 14h.01"/>',
 "globe": '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
 "check": '<path d="M20 6 9 17l-5-5"/>',
 "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
 "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
 "mail": '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-10 6L2 7"/>',
 "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "shield": '<path d="M20 13c0 5-3.5 7.5-7.7 8.9a1 1 0 0 1-.6 0C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.2-2.7a1.2 1.2 0 0 1 1.6 0C14.5 3.8 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
 "search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
 "plus": '<path d="M5 12h14"/><path d="M12 5v14"/>',
 "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>',
 "x": '<path d="M18 6 6 18M6 6l12 12"/>',
 "chev": '<path d="m6 9 6 6 6-6"/>',
 "chat": '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22z"/>',
 "star": '<path d="M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
 "alert": '<path d="m21.7 18-8-14a2 2 0 0 0-3.4 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.7-3z"/><path d="M12 9v4M12 17h.01"/>',
}


def ico(name, cls=""):
    return f'<svg class="ico {cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


def wa(text):
    return f"https://wa.me/{WA_NUMBER}?text={quote(text)}"


def H(p):
    """tautan halaman dalam bahasa aktif (beranda memakai bentuk kanonik / dan /en/, bukan index.html)"""
    if p == "index.html":
        return f"{B}{PFX}" or "./"
    return f"{B}{PFX}{p}"


ORG_ID = SITE + "/#org"
HUB_ORG_ID = "https://visaku.id/#org"      # entitas organisasi pusat jaringan Visaku (visaku.id)
WEB_ID = SITE + "/#website"


def crumbs_ld(*items):
    """BreadcrumbList; items = [(nama, path relatif bahasa aktif)], path '' = beranda."""
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": n + 1, "name": name, "item": f"{SITE}/{PFX}{path}"} for n, (name, path) in enumerate(items)]}


def page_ld(kind, name, desc, path, **extra):
    """Skema halaman biasa (CollectionPage/AboutPage/ContactPage/WebPage) yang terhubung ke WebSite dan organisasi."""
    o = {"@context": "https://schema.org", "@type": kind, "name": name, "description": desc, "url": f"{SITE}/{PFX}{path}",
         "inLanguage": LANG, "isPartOf": {"@id": WEB_ID}, "publisher": {"@id": ORG_ID}}
    o.update(extra)
    return o


def svc_title(s):
    """Judul halaman layanan, maksimal ~62 karakter: '<nama layanan> | Visaku' (nama tanpa kurung bila terlalu panjang)."""
    suffix = " | Visaku"
    n = s["name"]
    if len(n + suffix) > 62:
        n = short_name(s)                       # buang keterangan dalam kurung
    while len(n + suffix) > 62 and (" & " in n or "," in n):
        n = n.rsplit(" & ", 1)[0] if " & " in n else n.rsplit(",", 1)[0]   # buang butir terakhir daftar
    if len(n + suffix) > 62:
        n = n[:62 - len(suffix) - 1].rsplit(" ", 1)[0] + "…"
    return n + suffix


def svc_desc(s):
    """Deskripsi layanan; bila terlalu pendek (< 95 karakter) ditambah satu kalimat umum agar informatif."""
    d = s["short"].strip()
    if len(d) < 95:
        d = d.rstrip(".") + ". " + tr("Persyaratan, alur proses, dan konsultasi gratis via WhatsApp.", "Requirements, process and free WhatsApp consultation.")
    return d


def A(p):
    return f"{B}{p}"


def url_of(s):
    return f"layanan/{s['slug']}.html"


def cat_count(cid):
    return sum(1 for s in SERVICES_ID if s["cat"] == cid)


def short_name(s):
    return s["name"].split(" (")[0]


# ----------------------------------------------------------------- partials
def nav_mega():
    cols = [["izin-tinggal"], ["visa", "tka"], ["pendukung", "lapor"], ["usaha", "luarnegeri"]]
    svs = SERVICES()
    out = ['<div class="mega" role="menu">']
    for col in cols:
        out.append("<div>")
        for cid in col:
            c = cat(cid)
            items = [s for s in svs if s["cat"] == cid]
            more = ""
            if len(items) > 8:
                items = items[:8]
                more = f'<li><a class="more" href="{H("layanan/index.html")}#cat-{cid}">{tr("Semua", "All")} {cat_count(cid)} {tr("layanan", "services")} →</a></li>'
            out.append(f'<h5>{ico(c["icon"])} {E(c["name"])}</h5><ul style="margin-bottom:1.3rem">')
            for s in items:
                out.append(f'<li><a href="{H(url_of(s))}">{E(short_name(s))}</a></li>')
            out.append(more + "</ul>")
        out.append("</div>")
    out.append("</div>")
    return "".join(out)


def lang_switch():
    home = PATH == "index.html"
    if EN():
        href, label, name = ((B or "./") if home else f"{B}{PATH}"), "ID", "Bahasa Indonesia"
    else:
        href, label, name = (f"{B}en/" if home else f"{B}en/{'index.html' if PATH == '404.html' else PATH}"), "EN", "English"
    return f'<a class="lang" href="{href}" hreflang="{label.lower()}" lang="{label.lower()}" title="{name}" aria-label="{name}">{ico("globe")}<b>{label}</b></a>'


def header(active):
    def a(href, label, key):
        cur = ' aria-current="page"' if active == key else ""
        return f'<li><a href="{H(href)}"{cur}>{label}</a></li>'
    msg = tr("Halo Visaku, saya ingin konsultasi.", "Hello Visaku, I would like a consultation.")
    return f'''
<a class="skip" href="#main">{tr("Lewati ke konten", "Skip to content")}</a>
<div class="topbar"><div class="container">
  <div class="grp"><span class="item">{ico("clock")}{tr(HOURS, "Mon–Sun · 08.00–19.45 WIB")}</span><span class="item hide-m">{ico("shield")}{tr("Proses resmi melalui kanal pemerintah", "Official process through government channels")}</span></div>
  <div class="grp"><a class="item" href="tel:+{WA_NUMBER}">{ico("phone")}{WA_DISPLAY}</a><a class="item hide-m" href="mailto:{EMAIL}">{ico("mail")}{EMAIL}</a>{lang_switch()}</div>
</div></div>
<header class="header"><div class="container">
  <a class="logo" href="{H("index.html")}" aria-label="Visaku"><img src="{A("assets/logo.png")}" alt="Visaku" width="162" height="46"></a>
  <ul class="nav">
    {a("index.html", tr("Beranda", "Home"), "home")}
    <li class="has-mega"><button aria-haspopup="true" aria-expanded="false">{tr("Layanan", "Services")} {ico("chev")}</button>{nav_mega()}</li>
    {a("panduan.html", tr("Panduan", "Guide"), "panduan")}
    {a("berita/index.html", tr("Kabar", "Updates"), "berita")}
    {a("faq.html", "FAQ", "faq")}
    {a("tentang.html", tr("Tentang", "About"), "tentang")}
    {a("kontak.html", tr("Kontak", "Contact"), "kontak")}
  </ul>
  <div class="header-cta">
    <button class="icon-btn" data-open-search aria-label="{tr("Cari layanan (Ctrl+K)", "Search services (Ctrl+K)")}">{ico("search")}</button>
    <a class="btn btn-gold btn-sm" target="_blank" rel="noopener" href="{wa(msg)}">{ico("chat")} {tr("Konsultasi Gratis", "Free Consultation")}</a>
    <button class="icon-btn burger" data-open-drawer aria-label="{tr("Buka menu", "Open menu")}">{ico("menu")}</button>
  </div>
</div></header>'''


def drawer():
    det = []
    svs = SERVICES()
    for c in cats():
        items = "".join(f'<li><a href="{H(url_of(s))}">{E(short_name(s))}</a></li>' for s in svs if s["cat"] == c["id"])
        det.append(f'<details><summary>{E(c["name"])} {ico("chev")}</summary><ul>{items}</ul></details>')
    msg = tr("Halo Visaku, saya ingin konsultasi.", "Hello Visaku, I would like a consultation.")
    return f'''
<div class="drawer" id="drawer"><div class="drawer-panel">
  <div class="drawer-top"><img src="{A("assets/logo.png")}" alt="Visaku" height="38" style="height:38px;width:auto"><button class="icon-btn" data-close-drawer aria-label="{tr("Tutup menu", "Close menu")}">{ico("x")}</button></div>
  <div class="plain"><a href="{H("index.html")}">{tr("Beranda", "Home")}</a></div>
  {"".join(det)}
  <div class="plain"><a href="{H("panduan.html")}">{tr("Panduan", "Guide")}</a><a href="{H("berita/index.html")}">{tr("Kabar Terbaru", "Latest Updates")}</a><a href="{H("faq.html")}">FAQ</a><a href="{H("tentang.html")}">{tr("Tentang", "About")}</a><a href="{H("kontak.html")}">{tr("Kontak", "Contact")}</a></div>
  <p style="margin-top:1.4rem"><a class="btn btn-gold" style="width:100%;justify-content:center" target="_blank" rel="noopener" href="{wa(msg)}">{ico("chat")} {tr("Konsultasi via WhatsApp", "Consult via WhatsApp")}</a></p>
  <p style="margin-top:1rem">{lang_switch()}</p>
</div></div>
<div class="palette" id="palette" role="dialog" aria-modal="true" aria-label="{tr("Cari layanan", "Search services")}"><div class="palette-box">
  <div class="palette-input">{ico("search")}<input id="palette-input" type="search" placeholder="{tr("Cari layanan: KITAS kerja, MERP, RPTKA, PT PMA…", "Search services: work KITAS, MERP, RPTKA, PT PMA…")}" autocomplete="off"><span class="kbd">Esc</span></div>
  <div class="palette-list" id="palette-list"></div>
</div></div>'''


def footer():
    svs = SERVICES()

    def col(title, cids):
        lis = []
        for cid in cids:
            for s in [x for x in svs if x["cat"] == cid][:7]:
                lis.append(f'<li><a href="{H(url_of(s))}">{E(short_name(s))}</a></li>')
        return f'<div><h5>{title}</h5><ul>{"".join(lis)}</ul></div>'
    msg = tr("Halo Visaku, saya ingin konsultasi.", "Hello Visaku, I would like a consultation.")
    return f'''
<footer class="footer"><div class="container">
  <div class="f-grid">
    <div>
      <a class="f-logo" href="https://visaku.id/amertakerta" target="_blank" rel="noopener" aria-label="Amertakerta"><img src="{A("assets/amertakerta.png")}" alt="Amertakerta" width="143" height="55"></a>
      <p style="max-width:340px">{tr("Mitra legalitas ekspatriat, investor, dan keluarga WNA di Indonesia: visa, KITAS/KITAP, izin kerja TKA, hingga legalitas usaha — resmi, transparan, tepat waktu.", "Legal partner for expatriates, investors and foreign families in Indonesia: visas, KITAS/KITAP, work authorization and business legality — official, transparent, on time.")}</p>
      <ul>
        <li><a href="tel:+{WA_NUMBER}">{WA_DISPLAY}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{tr(HOURS, "Mon–Sun · 08.00–19.45 WIB")}</li>
      </ul>
      <div class="domains"><span>visaku.id</span><span>visaku.co.id</span><span>visaku.net</span></div>
    </div>
    {col(tr("Izin Tinggal", "Stay Permits"), ["izin-tinggal"])}
    {col(tr("Visa & Izin Kerja", "Visas & Work Permits"), ["visa", "tka"])}
    <div><h5>{tr("Perusahaan", "Company")}</h5><ul>
      <li><a href="{H("layanan/index.html")}">{tr("Semua layanan", "All services")}</a></li>
      <li><a href="{H("panduan.html")}">{tr("Panduan &amp; glosarium", "Guide &amp; glossary")}</a></li>
      <li><a href="{H("berita/index.html")}">{tr("Kabar terbaru", "Latest updates")}</a></li>
      <li><a href="{H("faq.html")}">FAQ</a></li>
      <li><a href="{H("tentang.html")}">{tr("Tentang Visaku", "About Visaku")}</a></li>
      <li><a href="{H("kontak.html")}">{tr("Kontak &amp; konsultasi", "Contact &amp; consultation")}</a></li>
      <li><a href="https://www.trustindex.io/reviews/visaku.id-1" target="_blank" rel="noopener">{tr("Ulasan Google", "Google reviews")}</a></li>
    </ul></div>
  </div>
</div></footer>
<a class="wa-float" target="_blank" rel="noopener" href="{wa(msg)}" aria-label="WhatsApp">{ico("chat")}<span>{tr("Chat WhatsApp", "WhatsApp Chat")}</span></a>'''


def search_index():
    cs = {c["id"]: c for c in cats()}
    return [dict(u=url_of(s), t=s["name"], e=s["sub"], c=cs[s["cat"]]["name"], k=s["keywords"], s=s["short"], top=bool(s["tag"])) for s in SERVICES()]


JS_STRINGS = {
    "id": dict(noRes="Tidak ada hasil untuk", noResTail="Coba kata lain atau hubungi kami via WhatsApp.", docs="dokumen siap", of="dari",
               q1="Apa tujuan Anda tinggal di Indonesia?", q2="Di mana Anda saat ini?", q3="Rekomendasi untuk Anda",
               abroad="Saya masih di luar negeri", inid="Saya sudah berada di Indonesia", back="← Kembali", restart="Ulangi",
               waBtn="Konsultasi gratis via WhatsApp", hello="Halo Visaku, saya ingin konsultasi. Tujuan: ",
               stAbroad="masih di luar negeri", stIn="sudah di Indonesia",
               f0="Halo Visaku, saya ingin berkonsultasi.", fName="Nama", fNat="Kewarganegaraan", fSvc="Layanan", fPos="Posisi saat ini", fMail="Email", fMsg="Pesan"),
    "en": dict(noRes="No results for", noResTail="Try another word or contact us on WhatsApp.", docs="documents ready", of="of",
               q1="What is your purpose of stay in Indonesia?", q2="Where are you now?", q3="Recommendations for you",
               abroad="I am still abroad", inid="I am already in Indonesia", back="← Back", restart="Start over",
               waBtn="Free consultation via WhatsApp", hello="Hello Visaku, I would like a consultation. Purpose: ",
               stAbroad="still abroad", stIn="already in Indonesia",
               f0="Hello Visaku, I would like a consultation.", fName="Name", fNat="Nationality", fSvc="Service", fPos="Current location", fMail="Email", fMsg="Message"),
}


def layout(title, desc, body, active="", schema=None):
    sch = "".join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>\n' for o in (schema or []))
    cfg = {"base": B + PFX, "assetBase": B, "wa": WA_NUMBER, "s": JS_STRINGS[LANG]}
    pid = PATH
    canon = f"{SITE}/{PFX}{pid}" if pid != "index.html" else f"{SITE}/{PFX}"
    alt_id = f"{SITE}/" + ("" if pid == "index.html" else pid)
    alt_en = f"{SITE}/en/" + ("" if pid == "index.html" else pid)
    idx_js = "search-index-en.js" if EN() else "search-index.js"
    return f'''<!doctype html>
<html lang="{LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="id" href="{alt_id}"><link rel="alternate" hreflang="en" href="{alt_en}"><link rel="alternate" hreflang="x-default" href="{alt_id}">
<meta name="robots" content="{"noindex,follow" if PATH == "404.html" else "index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1"}">
<link rel="alternate" type="application/rss+xml" title="Visaku" href="{A(PFX + "feed.xml")}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{SITE}/assets/og.png">
<meta name="theme-color" content="#003B76">
<meta property="og:type" content="website"><meta property="og:site_name" content="Visaku"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{SITE}/assets/og.png"><meta property="og:image:alt" content="Visaku — KITAS, KITAP & Visa Indonesia"><meta property="og:locale" content="{"en_US" if EN() else "id_ID"}">
<link rel="icon" type="image/png" href="{A("assets/favicon.png")}"><link rel="apple-touch-icon" href="{A("assets/apple-touch-icon.png")}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{A("css/style.css") + "?v=" + ASSET_V}">
<link rel="stylesheet" href="{A("css/vsk.css") + "?v=" + ASSET_V}">
{sch}</head>
<body>
{vsk_header()}
{header(active)}
<main id="main">
{body}
</main>
{footer()}
{vsk_footer()}
{drawer()}
<script>window.VISAKU={json.dumps(cfg, ensure_ascii=False)};</script>
<script src="{A("js/" + idx_js) + "?v=" + ASSET_V + NEWS_V}"></script>
<script src="{A("js/main.js") + "?v=" + ASSET_V}"></script>
<script>document.querySelectorAll('.vsk-yr').forEach(function(e){{e.textContent=new Date().getFullYear()}});</script>
</body></html>'''


LASTMOD_FILE = os.path.join(ROOT, "data", "lastmod.json")
try:
    LASTMOD = json.load(open(LASTMOD_FILE, encoding="utf-8"))
except Exception:
    LASTMOD = {}
TODAY = dt.date.today().isoformat()
INDEXNOW_KEY = hashlib.md5(b"visaku.net-indexnow").hexdigest()


def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    if path.endswith(".html"):  # lastmod jujur: berubah hanya bila isi halaman berubah
        h = hashlib.md5(content.encode("utf-8")).hexdigest()
        old = LASTMOD.get(path)
        if not old or old["h"] != h:
            LASTMOD[path] = {"h": h, "d": TODAY}


def cta_band(title=None, text=None):
    title = title or tr("Siap mengurus izin tinggal Anda tanpa drama?", "Ready to handle your stay permit without the drama?")
    text = text or tr("Konsultasi awal gratis. Ceritakan kebutuhan Anda — kami pilihkan jalur yang paling tepat, aman, dan efisien.", "Free initial consultation. Tell us what you need — we will pick the most suitable, safe and efficient route.")
    return f'''
<section class="sec" style="padding-top:0"><div class="container"><div class="cta-band rv">
  <div><span class="eyebrow" style="color:#e8cd85">{tr("Mulai sekarang", "Start now")}</span><h2>{E(title)}</h2><p>{E(text)}</p></div>
  <div class="acts">
    <a class="btn btn-gold" target="_blank" rel="noopener" href="{wa(tr("Halo Visaku, saya ingin konsultasi gratis.", "Hello Visaku, I would like a free consultation."))}">{ico("chat")} Chat WhatsApp {ico("arrow", "arrow")}</a>
    <a class="btn btn-outline-light" href="{H("kontak.html")}">{tr("Kirim formulir konsultasi", "Send a consultation form")}</a>
  </div></div></div></section>'''


def svc_card(s, show_cat=False):
    tag = f'<span class="tag">{E(s["tag"])}</span>' if s["tag"] else ""
    c = f'<span class="tag cat">{E(cat(s["cat"])["name"])}</span>' if show_cat else ""
    hay = f'{s["name"]} {s["sub"]} {s["short"]} {s["keywords"]} {cat(s["cat"])["name"]}'
    return f'''<div class="svc-item" data-cat="{s["cat"]}" data-hay="{E(hay)}"><a class="svc-card" href="{H(url_of(s))}">
  <div style="display:flex;gap:.4rem;flex-wrap:wrap">{tag}{c}</div>
  <h3>{E(s["name"])}</h3><div class="en">{E(s["sub"])}</div>
  <p>{E(s["short"])}</p>
  <div class="meta"><span>{tr("Lihat detail", "View details")}</span>{ico("arrow", "arrow")}</div></a></div>'''


def cmp_table():
    c = C()
    head = c.COMPARE_HEAD if EN() else ("", "Visa", "KITAS / ITAS", "KITAP / ITAP")
    h = "<tr>" + "".join(f"<th>{E(x)}</th>" for x in head) + "</tr>"
    rows = "".join(f"<tr><th>{E(r[0])}</th><td>{E(r[1])}</td><td>{E(r[2])}</td><td>{E(r[3])}</td></tr>" for r in c.COMPARE_ROWS)
    return f'<div class="tbl-wrap rv"><table class="cmp"><thead>{h}</thead><tbody>{rows}</tbody></table></div>'


# ----------------------------------------------------------------- BAR VISAKU (header atas & footer bawah)
VSK_MENU = [("https://visaku.id", "Home", "Home"),
            ("https://visaku.id/jasa-pendirian-usaha/", "Legal", "Legal"),
            ("https://visaku.id/kbli-2025/index.html", "KBLI 2025", "KBLI 2025"),
            ("https://visaku.id/social/index.html", "Social", "Social"),
            ("https://visaku.id/map/index.html", "Map", "Map"),
            ("https://visaku.id/housing/index.html", "Housing", "Housing"),
            ("https://visaku.id/shop/", "Shop", "Shop"),
            ("https://visaku.id/my-account/", "Account", "Account")]
VSK_CART_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9" cy="20" r="1.4"></circle><circle cx="18" cy="20" r="1.4"></circle><path d="M2.5 3.5h2.7l2.4 11.2a1.5 1.5 0 0 0 1.5 1.2h8.4a1.5 1.5 0 0 0 1.5-1.1l1.5-6.6H6.2"></path></svg>'
VSK_SCRIPT = r"""<script>
  /* Satu skrip untuk: link satu tab, menu aktif otomatis, tinggi bar, dan status akun Visaku (Supabase). */
  (function () {
    var h = document.querySelector('.vsk-header');
    if (!h) return;

    /* Plugin SEO/WordPress sering menambah target="_blank": paksa semua link bar ini buka di tab yang sama */
    h.querySelectorAll('a').forEach(function (a) {
      function sameTab() { a.removeAttribute('target'); a.removeAttribute('rel'); }
      sameTab();
      a.addEventListener('click', sameTab, true);
    });

    /* tinggi bar dipakai header lain agar tidak saling menimpa saat gulir */
    function setH() { document.documentElement.style.setProperty('--vsk-h', h.offsetHeight + 'px'); }
    setH();
    window.addEventListener('resize', setH);

    /* menu aktif sesuai halaman yang dibuka */
    h.querySelectorAll('[aria-current]').forEach(function (a) { a.removeAttribute('aria-current'); });
    var path = location.pathname.replace(/index\.html$/, ''), host = location.hostname.replace(/^www\./, ''), best = null, bestLen = -1;
    h.querySelectorAll('.vsk-left a').forEach(function (a) {
      var u; try { u = new URL(a.href); } catch (e) { return; }
      if (u.hostname.replace(/^www\./, '') !== host) return;
      var p = u.pathname.replace(/index\.html$/, '');
      var hit = p === '/' ? path === '/' : (path === p || path.indexOf(p) === 0);
      if (a.classList.contains('vsk-cart') && /^\/checkout/.test(path)) hit = true;
      if (/\/my-account\/$/.test(p) && /^\/housing\//.test(path)) hit = false;
      if (hit && p.length > bestLen) { best = a; bestLen = p.length; }
    });
    if (best) best.setAttribute('aria-current', 'page');
    h.querySelectorAll('.vsk-right a').forEach(function (a) {
      try { if (new URL(a.href).hostname.replace(/^www\./, '') === host) a.setAttribute('aria-current', 'page'); } catch (e) {}
    });

    /* akun: satu login Supabase yang sama untuk semua halaman di visaku.id (localStorage satu origin) */
    var acct = h.querySelector('.vsk-left a[href$="/my-account/"], .vsk-left a.vsk-acct');
    function setAcct() { if (!acct.querySelector('svg')) acct.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="8" r="4"></circle><path d="M4 21c0-4.2 3.6-7 8-7s8 2.8 8 7"></path></svg><span>Account</span>'; }
    function updateAcct() {
      if (!acct) return;
      var sess = null;
      try { sess = JSON.parse(localStorage.getItem('sb-rerfjzcpmmwqzufzclsx-auth-token') || 'null'); } catch (e) {}
      var home = 'https://visaku.id/member/';
      acct.classList.add('vsk-acct');
      if (sess && sess.access_token && sess.user) {
        var meta = sess.user.user_metadata || {};
        setAcct();
        var uname = '@' + (meta.username || 'akun');
        acct.href = home;
        acct.title = 'Akun Visaku ' + uname;
      } else {
        setAcct();
        acct.href = home + (host === 'visaku.id' && !/^\/member\//.test(location.pathname) ? '?next=' + encodeURIComponent(location.pathname + location.search) : '');
        acct.title = 'Masuk atau daftar akun Visaku';
      }
    }
    updateAcct();
    window.vskUpdateAccount = updateAcct;
    window.addEventListener('storage', function (e) { if (!e.key || e.key.indexOf('sb-rerfjzcpmmwqzufzclsx') === 0) updateAcct(); });
  })();
</script>"""


def vsk_header():
    items = "".join(f'<li><a href="{u}">{tr(a, b)}</a></li>' for u, a, b in VSK_MENU)
    cart = (f'<li><a class="vsk-cart" href="https://visaku.id/cart/" aria-label="{tr("Keranjang", "Cart")}" title="{tr("Keranjang", "Cart")}">'
            f'{VSK_CART_SVG}<span class="vsk-cart-t">{tr("Keranjang", "Cart")}</span></a></li>')
    return f"""<!-- Header Visaku: bar hijau, menu sama di semua situs Visaku -->
<header class="vsk-header">
  <div class="vsk-bar">
    <div class="vsk-bar__in">
      <input type="checkbox" id="vsk-toggle" class="vsk-toggle" aria-label="{tr("Buka menu", "Open menu")}">
      <label for="vsk-toggle" class="vsk-burger" aria-hidden="true"><i></i></label>
      <div class="vsk-panel">
        <div class="vsk-left">
          <ul class="vsk-list" aria-label="Menu">{items}{cart}</ul>
        </div>
        <div class="vsk-right">{vsk_domains("vsk-list")}</div>
      </div>
    </div>
  </div>
</header>
""" + VSK_SCRIPT


def vsk_domains(cls):
    """Daftar domain Visaku. aria-current="page" hanya pada domain situs ini (.net)."""
    doms = [("https://visaku.id", ".id"), ("https://visaku.co.id", ".co.id"), ("https://visaku.co", ".co"),
            ("https://visaku.net", ".net"), ("https://visaku.org", ".org"), ("https://visaku.sbs", ".sbs")]
    cur = ' aria-current="page"'
    lis = "".join(f'<li><a href="{u}" rel="nofollow"{cur if l == ".net" else ""}>{l}</a></li>' for u, l in doms)
    return f'<ul class="{cls}" aria-label="{tr("Domain Visaku", "Visaku domains")}">{lis}</ul>'


VSK_FOOT_SCRIPT = r"""<script>
(function () {
  /* tandai halaman dan domain yang sedang dibuka di footer */
  var path = location.pathname.replace(/index\.html$/, ''), host = location.hostname.replace(/^www\./, '');
  Array.prototype.forEach.call(document.querySelectorAll('.vsk-footer'), function (f) {
    Array.prototype.forEach.call(f.querySelectorAll('[aria-current]'), function (a) { a.removeAttribute('aria-current'); });
    var best = null, bl = -1;
    Array.prototype.forEach.call(f.querySelectorAll('.vsk-footer__col a'), function (a) {
      var u; try { u = new URL(a.href); } catch (e) { return; }
      if (u.hostname.replace(/^www\./, '') !== host) return;
      var p = u.pathname.replace(/index\.html$/, '');
      var hit = p === '/' ? path === '/' : (path === p || path.indexOf(p) === 0);
      if (hit && p.length > bl) { best = a; bl = p.length; }
    });
    if (best) best.setAttribute('aria-current', 'page');
    Array.prototype.forEach.call(f.querySelectorAll('.is-inline a'), function (a) {
      try { if (new URL(a.href).hostname.replace(/^www\./, '') === host) a.setAttribute('aria-current', 'page'); } catch (e) {}
    });
  });
})();
</script>"""


def vsk_footer():
    def col(label, aria, links):
        lis = "".join(f'<li><a href="{u}">{t}</a></li>' for u, t in links)
        return f'<nav class="vsk-footer__col" aria-label="{aria}"><span class="vsk-footer__label">{label}</span><ul class="vsk-footer__list">{lis}</ul></nav>'
    layanan = col(tr("Layanan", "Services"), tr("Layanan", "Services"), [
        ("https://visaku.id/kbli-2025/index.html", "KBLI 2025"),
        ("https://visaku.id/jasa-pendirian-usaha/", "Legal"),
        ("https://visaku.id/shop/", "Shop"),
        ("https://visaku.id/cart/", tr("Keranjang", "Cart"))])
    komunitas = col("Community", "Community", [
        ("https://visaku.id/social/index.html", "Social Event"), ("https://visaku.id/map/index.html", "WNA Map"),
        ("https://visaku.id/housing/index.html", "Housing"), ("https://visaku.id/wiki/index.html", "Wiki")])
    bantuan = col(tr("Bantuan", "Help"), tr("Bantuan", "Help"), [
        ("https://visaku.id/kitas-affiliate/index.html", "Kitas Affiliate"), ("https://visaku.id/visa-affiliate/index.html", "Visa Affiliate"),
        ("https://visaku.id/faq/index.html", "FAQ"), ("https://visaku.id/ads/visaku-company-profile-2026.pdf", "Compro")])
    return f"""<!-- Footer Visaku -->
<footer class="vsk-footer" role="contentinfo" aria-label="Footer Visaku">
<div class="vsk-footer__in">
<div class="vsk-footer__top">
<div class="vsk-footer__brand">
<a href="https://visaku.id/landing/index.html" aria-label="Visaku"><img class="vsk-footer__logo" src="{A("assets/logo-footer-color.png")}" alt="VISAKU" width="120" height="34" loading="lazy"></a>
<p class="vsk-footer__about">{tr("Informasi dan layanan keimigrasian, perizinan, dan pendirian usaha untuk warga negara asing di Indonesia.", "Immigration information and services, permits and business setup for foreign nationals in Indonesia.")}</p>
<a class="vsk-footer__acct" href="https://visaku.id/member/"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="8" r="4"></circle><path d="M4 21c0-4.2 3.6-7 8-7s8 2.8 8 7"></path></svg><span>{tr("Akun", "Account")}</span></a>
</div>
{layanan}{komunitas}{bantuan}
</div>
<div class="vsk-footer__bottom">
<div>
<p class="vsk-footer__note">{tr("Acara, berita, dan komunitas dikumpulkan dari sumber yang tertaut di tiap item. Jadwal dan harga bisa berubah, jadi cek tautan sumbernya sebelum datang. Informasi ini bukan nasihat hukum.", "Events, news and community items are gathered from the sources linked on each item. Schedules and prices may change, so check the source link before you go. This information is not legal advice.")}</p>
<p class="vsk-footer__copy">&copy; <span class="vsk-yr">2026</span> Visaku. {tr("Semua hak dilindungi.", "All rights reserved.")}</p>
</div>
{vsk_domains("vsk-footer__list is-inline")}
<a class="vsk-footer__totop" href="#" onclick="window.scrollTo({{top:0,behavior:'smooth'}});return false;" aria-label="{tr("Kembali ke atas", "Back to top")}">&uarr; {tr("Ke atas", "Back to top")}</a>
</div>
</div>
</footer>""" + VSK_FOOT_SCRIPT


# ----------------------------------------------------------------- NEWS (otomatis dari data/news.json)
NEWS = NW.load()
NEWS_V = "-" + "".join(ch for ch in (NEWS.get("updated") or "") if ch.isdigit())
MONTHS = {"id": ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"],
          "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]}


def fmt_date(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {MONTHS[LANG][int(m) - 1]} {y}"


def news_for_lang():
    return [i for i in NEWS.get("items", []) if i.get("l") == LANG]


def topic_label(k):
    t = NW.TOPICS[k]
    return t[1] if EN() else t[0]


def item_slug(i):
    tp = [k for k in i.get("tp", []) if k != "imigrasi"] or i.get("tp", ["imigrasi"])
    return NW.TOPICS[tp[0]][2]


def news_li(i, by):
    tags = "".join(f'<span class="tag cat">{E(topic_label(k))}</span>' for k in i["tp"][:2])
    sv_ = by.get(item_slug(i))
    link = f'<a class="nsvc" href="{H(url_of(sv_))}">{tr("Layanan terkait", "Related service")}: {E(short_name(sv_))} →</a>' if sv_ else ""
    return (f'<li class="news-item" data-tp="{" ".join(i["tp"])}"><div class="nmeta"><time datetime="{i["d"]}">{fmt_date(i["d"])}</time>'
            f'<span class="src">{E(i["s"])}</span></div>'
            f'<a class="ntitle" href="{E(i["u"])}" target="_blank" rel="nofollow noopener">{E(i["t"])}</a>'
            f'<div class="ntags">{tags}{link}</div></li>')


def news_block(items, limit, title, with_more=False):
    if not items:
        return ""
    by = BY()
    lis = "".join(news_li(i, by) for i in items[:limit])
    more = f'<p style="margin-top:1.4rem"><a class="btn btn-ghost" href="{H("berita/index.html")}">{tr("Lihat semua kabar", "See all updates")} {ico("arrow", "arrow")}</a></p>' if with_more else ""
    upd = NEWS.get("updated")
    stamp = f'<span class="pill-lite">{ico("clock")} {tr("Diperbarui otomatis", "Auto-updated")}: {E(upd)}</span>' if upd else ""
    return f'<section class="newsblk"><div class="nhead"><h2>{E(title)}</h2>{stamp}</div><ul class="news">{lis}</ul>{more}</section>'


def news_for_service(s):
    items = news_for_lang()
    rel = set(s.get("related", []))
    out = [i for i in items if any(NW.TOPICS[k][2] == s["slug"] or (NW.TOPICS[k][2] in rel and k != "imigrasi") for k in i["tp"])]
    return out[:3]


def page_news():
    items = news_for_lang(); by = BY()
    counts = {}
    cutoff = (dt.date.today() - dt.timedelta(days=45)).isoformat()
    for i in items:
        if i["d"] >= cutoff:
            for k in i["tp"]:
                counts[k] = counts.get(k, 0) + 1
    top = sorted(counts.items(), key=lambda x: -x[1])[:6]
    topic_cards = "".join(
        f'<a class="cat-card" href="{H(url_of(by[NW.TOPICS[k][2]]))}"><span class="tag">{n} {tr("kabar · 45 hari", "stories · 45 days")}</span>'
        f'<h3 style="font-size:1.4rem">{E(topic_label(k))}</h3><p>{tr("Pelajari layanan & persyaratannya", "See the related service & requirements")} →</p></a>' for k, n in top)
    chips = f'<button class="chip nchip on" data-tp="all">{tr("Semua", "All")}<small>{len(items)}</small></button>' + "".join(
        f'<button class="chip nchip" data-tp="{k}">{E(topic_label(k))}<small>{sum(1 for i in items if k in i["tp"])}</small></button>'
        for k in NW.TOPICS if any(k in i["tp"] for i in items))
    upd = NEWS.get("updated") or "—"
    lis = "".join(news_li(i, by) for i in items)
    empty = "" if items else f'<p>{tr("Belum ada kabar.", "No updates yet.")}</p>'
    note = tr("Daftar ini dikompilasi otomatis dari judul berita media dan situs resmi yang tersedia publik; hak cipta isi tetap milik penerbitnya (klik judul untuk membaca sumber). Informasi bukan nasihat hukum — selalu verifikasi ke Direktorat Jenderal Imigrasi atau konsultasikan dengan tim Visaku sebelum mengambil keputusan.",
              "This list is compiled automatically from publicly available news and official-site headlines; article content remains the publisher's copyright (click a headline to read the source). It is not legal advice — always verify with the Directorate General of Immigration or consult the Visaku team before acting.")
    body = f'''
<section class="page-hero"><div class="container">
  <nav class="crumbs"><a href="{H("index.html")}">{tr("Beranda", "Home")}</a><span class="sep">/</span><span>{tr("Kabar Terbaru", "Latest Updates")}</span></nav>
  <h1>{tr("Kabar terbaru KITAS, visa &amp; imigrasi Indonesia", "Latest KITAS, visa &amp; Indonesian immigration news")}</h1>
  <p class="sub">{tr("Pemantauan otomatis berita dan kebijakan keimigrasian, izin tinggal, tenaga kerja asing, dan investasi — diperbarui setiap hari tanpa campur tangan manual.", "Automatic monitoring of news and policy on immigration, stay permits, foreign workers and investment — refreshed every day with no manual work.")}</p>
  <p style="position:relative;z-index:1"><span class="pill-lite">{ico("clock")} {tr("Diperbarui otomatis", "Auto-updated")}: {E(upd)}</span> <a class="pill-lite" href="{H("feed.xml")}">RSS</a></p>
</div></section>
<section class="sec" style="padding-top:2.5rem"><div class="container">
  <div class="sec-head"><span class="eyebrow">{tr("Topik terhangat", "Trending topics")}</span><h2>{tr("Apa yang sedang berubah?", "What is changing?")}</h2></div>
  <div class="grid" style="grid-template-columns:repeat(auto-fill,minmax(250px,1fr))">{topic_cards}</div>
</div></section>
<section class="sec bg-paper"><div class="container" style="max-width:980px">
  <div class="chips">{chips}</div>
  <ul class="news" id="news-list">{lis}</ul>{empty}
  <div class="legal" style="margin-top:2rem"><b>{tr("Catatan", "Note")}:</b> {note}</div>
</div></section>
{cta_band(tr("Aturan berubah? Kami selalu update.", "Rules changing? We keep up."), tr("Tim Visaku memantau regulasi terbaru sehingga permohonan Anda selalu mengikuti ketentuan yang berlaku.", "The Visaku team tracks the latest regulations so your application always follows the rules in force."))}'''
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": tr("Kabar terbaru KITAS, visa & imigrasi Indonesia", "Latest KITAS, visa & Indonesian immigration news"),
           "url": f"{SITE}/{PFX}berita/index.html", "inLanguage": LANG, "dateModified": (NEWS.get("updated") or "")[:10] or None,
           "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": n + 1, "name": i["t"], "url": i["u"]} for n, i in enumerate(items[:20])]}}]
    return layout(tr("Kabar KITAS, Visa & Imigrasi Indonesia Terbaru | Visaku", "Latest KITAS, Visa & Immigration News Indonesia | Visaku"),
                  tr("Update harian otomatis: kebijakan visa, KITAS, KITAP, izin kerja TKA, VOA, golden visa, dan imigrasi Indonesia dari sumber terpercaya.",
                     "Automatic daily updates: Indonesian visa, KITAS, KITAP, work-permit, VOA, golden visa and immigration news from trusted sources."),
                  body, "berita", ld)


def feed_xml():
    items = news_for_lang()[:40]
    base = f"{SITE}/{PFX}"
    its = "".join(
        f"<item><title>{E(i['t'])}</title><link>{E(i['u'])}</link><guid isPermaLink=\"false\">{hashlib.md5(i['u'].encode()).hexdigest()}</guid>"
        f"<pubDate>{dt.datetime.strptime(i['d'], '%Y-%m-%d').strftime('%a, %d %b %Y 00:00:00 +0000')}</pubDate><source url=\"{base}\">{E(i['s'])}</source></item>" for i in items)
    return (f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>Visaku — {E(tr("Kabar KITAS & Visa", "KITAS & Visa Updates"))}</title>'
            f'<link>{base}berita/index.html</link><description>{tr("Kabar terbaru KITAS, visa, dan imigrasi Indonesia", "Latest KITAS, visa and Indonesian immigration updates")}</description>'
            f'<language>{LANG}</language>{its}</channel></rss>')


# ----------------------------------------------------------------- HOME
def page_home():
    svs = SERVICES(); n = len(svs); c = C()
    popular = [s for s in svs if s["tag"] in ("Terpopuler", "Populer", "Most popular", "Popular")][:8]
    cats_html = "".join(f'''<a class="cat-card rv" href="{H("layanan/index.html")}#cat-{x["id"]}">
      <div class="cat-ic">{ico(x["icon"])}</div><div><h3>{E(x["name"])}</h3><div class="en">{E(x["en"])}</div></div>
      <p>{E(x["blurb"])}</p>
      <div class="count"><span>{cat_count(x["id"])} {tr("layanan", "services")}</span>{ico("arrow", "arrow")}</div></a>''' for x in cats())
    pop = "".join(svc_card(s, True).replace('class="svc-item"', 'class="svc-item rv"') for s in popular)
    proc = "".join(f'<div class="proc rv"><div class="n">{n_}</div><h4>{E(t)}</h4><p>{E(d)}</p></div>' for n_, t, d in c.PROCESS)
    why = "".join(f'<div class="why-i rv"><div class="num">0{i+1}</div><h4>{E(t)}</h4><p>{E(d)}</p></div>' for i, (t, d) in enumerate(c.WHY))
    faqs = []
    for g in c.FAQ_GROUPS[:2]:
        faqs += g[1][:3]
    faq_html = "".join(f'<details><summary>{E(q)}{ico("plus")}</summary><div class="ans">{E(a)}</div></details>' for q, a in faqs)
    purposes = c.FINDER_PURPOSE
    finder_data = {"purposes": purposes, "results": CID.FINDER_RESULTS,
                   "services": {s["slug"]: {"t": s["name"], "s": s["short"][:90] + ("…" if len(s["short"]) > 90 else ""), "u": url_of(s)} for s in svs}}
    total_faq = sum(len(g[1]) for g in c.FAQ_GROUPS)
    nitems = news_for_lang()
    home_news = (f'<section class="sec"><div class="container">{news_block(nitems, 5, tr("Kabar terbaru KITAS & visa Indonesia", "Latest KITAS & Indonesia visa news"), True)}</div></section>') if nitems else ""
    body = f'''
<section class="hero"><div class="hero-aurora" aria-hidden="true"><i></i><i></i><i></i></div><canvas class="hero-fx" aria-hidden="true"></canvas><div class="container hero-grid">
  <div>
    <span class="eyebrow">{tr("Layanan Visa · KITAS · KITAP · Izin Kerja", "Visa · KITAS · KITAP · Work Permit Services")}</span>
    <h1>{tr("Izin tinggal &amp; visa Indonesia, <em>diurus tuntas.</em>", "Indonesian stay permits &amp; visas, <em>handled end to end.</em>")}</h1>
    <p class="lead">{tr("Visaku mendampingi ekspatriat, investor, dan keluarga WNA — dari RPTKA, e-Visa, KITAS, dan MERP hingga KITAP serta legalitas usaha — melalui kanal resmi, biaya transparan, dan tepat waktu.", "Visaku supports expatriates, investors and foreign families — from RPTKA, e-Visa, KITAS and MERP through to KITAP and business legality — via official channels, with transparent fees and on-time delivery.")}</p>
    <div class="hero-actions">
      <a class="btn btn-gold" target="_blank" rel="noopener" href="{wa(tr("Halo Visaku, saya ingin konsultasi gratis.", "Hello Visaku, I would like a free consultation."))}">{ico("chat")} {tr("Konsultasi Gratis", "Free Consultation")} {ico("arrow", "arrow")}</a>
      <a class="btn btn-ghost" href="{H("layanan/index.html")}">{tr("Jelajahi", "Explore")} {n} {tr("layanan", "services")}</a>
    </div>
    <div class="proof">
      <div><b>2009</b><span>{tr("Berdiri sejak", "Established")}</span></div>
      <div><b data-count="5.0">5.0</b><span>{tr("Rating Google · 120+ ulasan", "Google rating · 120+ reviews")}</span></div>
      <div><b data-count="{n}">{n}</b><span>{tr("Layanan lengkap", "Complete services")}</span></div>
    </div>
  </div>
  <div class="hero-visual">
    <div class="float-card fc2">{ico("star")}<div><b>5.0 / 5.0</b><small>{tr("120+ ulasan Google", "120+ Google reviews")}</small></div></div>
    <div class="permit">
      <div class="permit-top"><div><small>{tr("Ilustrasi pemantauan berkas", "File tracking illustration")}</small><b>{tr("ITAS Kerja · 12 bulan", "Work ITAS · 12 months")}</b></div><span class="pill"><i></i>{tr("Diproses", "In progress")}</span></div>
      <ul class="track">
        <li class="done"><span class="dot">{ico("check")}</span><div><b>{tr("RPTKA disahkan", "RPTKA approved")}</b><span>Kemnaker · TKA Online</span></div></li>
        <li class="done"><span class="dot">{ico("check")}</span><div><b>{tr("Notifikasi &amp; DKP-TKA", "Notification &amp; DKP-TKA")}</b><span>{tr("Pembayaran terverifikasi", "Payment verified")}</span></div></li>
        <li class="done"><span class="dot">{ico("check")}</span><div><b>{tr("e-Visa 312 terbit", "e-Visa 312 issued")}</b><span>Imigrasi · e-Visa</span></div></li>
        <li class="now"><span class="dot">4</span><div><b>{tr("ITAS sedang diproses", "ITAS in progress")}</b><span>{tr("Foto &amp; sidik jari dijadwalkan", "Photo &amp; fingerprints scheduled")}</span></div></li>
        <li><span class="dot">5</span><div><b>MERP · STM · SKTT</b><span>{tr("Menunggu ITAS terbit", "Awaiting ITAS issuance")}</span></div></li>
      </ul>
      <div class="permit-foot"><span>Sponsor <b>PT Contoh Indonesia</b></span><span>{tr("Pengingat perpanjangan", "Renewal reminder")} <b>{tr("aktif", "active")}</b></span></div>
    </div>
    <div class="float-card fc1">{ico("shield")}<div><b>{tr("Resmi &amp; patuh hukum", "Official &amp; compliant")}</b><small>Imigrasi · Kemnaker · AHU</small></div></div>
  </div>
</div></section>

<section class="sec" id="finder-sec" style="padding-top:2rem"><div class="container">
  <div class="finder rv" id="finder">
    <div class="finder-side">
      <span class="eyebrow">Visa Finder</span>
      <h3>{tr("Tidak yakin harus mulai dari mana?", "Not sure where to start?")}</h3>
      <p>{tr("Jawab dua pertanyaan singkat dan dapatkan rekomendasi layanan yang paling relevan — lengkap dengan tautan ke daftar dokumen dan alur prosesnya.", "Answer two short questions and get the most relevant service recommendations — with links to document lists and process flows.")}</p>
      <ul style="margin-top:1.4rem;display:grid;gap:.6rem;font-size:.92rem">
        <li style="display:flex;gap:.6rem">{ico("check")} {tr("Tanpa data pribadi", "No personal data")}</li>
        <li style="display:flex;gap:.6rem">{ico("check")} {tr("Hasil instan", "Instant results")}</li>
        <li style="display:flex;gap:.6rem">{ico("check")} {tr("Lanjut konsultasi gratis", "Continue to a free consultation")}</li>
      </ul>
    </div>
    <div class="finder-body"></div>
  </div>
</div></section>

<section class="sec"><div class="container">
  <div class="sec-head"><span class="eyebrow">{tr("Layanan lengkap", "Complete services")}</span><h2>{tr("Satu pintu untuk seluruh kebutuhan izin &amp; legalitas", "One door for every permit &amp; legal need")}</h2>
  <p>{tr(f"Tujuh kategori, {n} layanan — dirancang mengikuti perjalanan WNA: dari tiba di Indonesia, bekerja atau berinvestasi, membawa keluarga, hingga menetap jangka panjang.", f"Seven categories, {n} services — designed around a foreigner's journey: arriving in Indonesia, working or investing, bringing family, through to settling long term.")}</p></div>
  <div class="grid g-3" style="grid-template-columns:repeat(auto-fill,minmax(270px,1fr))">{cats_html}</div>
</div></section>

<section class="sec bg-paper"><div class="container">
  <div class="sec-head"><span class="eyebrow">{tr("Paling dicari", "Most requested")}</span><h2>{tr("Layanan populer", "Popular services")}</h2><p>{tr("Jalur yang paling sering dipilih ekspatriat, investor, dan keluarga WNA.", "The routes most often chosen by expatriates, investors and foreign families.")}</p></div>
  <div class="grid" style="grid-template-columns:repeat(auto-fill,minmax(260px,1fr))" id="catalog-pop">{pop}</div>
  <p style="margin-top:2rem"><a class="btn btn-primary" href="{H("layanan/index.html")}">{tr("Lihat seluruh", "See all")} {n} {tr("layanan", "services")} {ico("arrow", "arrow")}</a></p>
</div></section>

{home_news}
<section class="sec bg-navy"><div class="container">
  <div class="sec-head center"><span class="eyebrow">{tr("Cara kerja kami", "How we work")}</span><h2>{tr("Lima langkah, satu alur yang jelas", "Five steps, one clear flow")}</h2><p>{tr("Setiap tahap transparan — Anda selalu tahu posisi berkas dan langkah berikutnya.", "Every stage is transparent — you always know where your file is and what comes next.")}</p></div>
  <div class="process">{proc}</div>
</div></section>

<section class="sec"><div class="container">
  <div class="sec-head"><span class="eyebrow">{tr("Pahami perbedaannya", "Understand the difference")}</span><h2>{tr("Visa, KITAS, dan KITAP — apa bedanya?", "Visa, KITAS and KITAP — what is the difference?")}</h2><p>{tr("Banyak masalah keimigrasian berawal dari salah memilih jenis izin. Ringkasannya:", "Many immigration problems start with choosing the wrong permit. In short:")}</p></div>
  {cmp_table()}
  <p class="note" style="margin-top:1rem">{tr("*Masa berlaku bergantung jenis visa. Detail tiap layanan ada pada halaman masing-masing.", "*Validity depends on the visa type. Details are on each service page.")} <a href="{H("panduan.html")}">{tr("Baca panduan lengkap →", "Read the full guide →")}</a></p>
</div></section>

<section class="sec bg-paper"><div class="container">
  <div class="sec-head"><span class="eyebrow">{tr("Mengapa Visaku", "Why Visaku")}</span><h2>{tr("Ketelitian yang membuat izin Anda aman", "The care that keeps your permit safe")}</h2></div>
  <div class="why">{why}</div>
</div></section>

<section class="sec"><div class="container" style="display:grid;grid-template-columns:.8fr 1.2fr;gap:3rem;align-items:start" id="faq-teaser">
  <div><span class="eyebrow">{tr("Pertanyaan umum", "Common questions")}</span><h2>{tr("Jawaban singkat untuk keraguan Anda", "Quick answers to your doubts")}</h2><p style="color:var(--muted)">{tr(f"Masih ada pertanyaan? Lihat {total_faq} pertanyaan lengkap kami atau tanya langsung tim Visaku.", f"Still have questions? See our full {total_faq} Q&amp;As or ask the Visaku team directly.")}</p><a class="btn btn-ghost" href="{H("faq.html")}">{tr("Buka semua FAQ", "Open all FAQs")}</a></div>
  <div class="faq">{faq_html}</div>
</div></section>
<style>@media(max-width:900px){{#faq-teaser{{grid-template-columns:1fr!important}}}}</style>
{cta_band()}
<script>window.VISAKU_FINDER={json.dumps(finder_data, ensure_ascii=False)};</script>
'''
    # Catatan: aggregateRating sengaja tidak ditulis di schema (angka tetap yang tak bisa diverifikasi; Google tidak
    # menampilkan bintang untuk ulasan mandiri). Tampilkan lagi hanya bila diambil dari sumber nyata dan disebut sumbernya.
    org = {"@context": "https://schema.org", "@type": "ProfessionalService", "@id": ORG_ID, "name": "Visaku", "url": SITE + "/", "logo": f"{SITE}/assets/logo.png",
           "telephone": f"+{WA_NUMBER}", "email": EMAIL, "foundingDate": "2009", "areaServed": "ID",
           "description": tr("Jasa visa, KITAS, KITAP, izin kerja TKA, dan legalitas usaha di Indonesia.", "Visa, KITAS, KITAP, work authorization and business legality services in Indonesia."),
           "parentOrganization": {"@id": HUB_ORG_ID},
           "sameAs": ["https://visaku.id/", "https://www.facebook.com/visaku.id/", "https://www.instagram.com/myvisaku.id", "https://twitter.com/visakuindonesia"]}
    site = {"@context": "https://schema.org", "@type": "WebSite", "@id": WEB_ID, "name": "Visaku", "alternateName": "Visaku.net", "url": SITE + "/",
            "inLanguage": ["id", "en"], "publisher": {"@id": ORG_ID}}
    return layout(tr("Visaku — Jasa KITAS, Visa & Izin Tinggal Indonesia Terlengkap", "Visaku — Complete KITAS, Visa & Stay Permit Services in Indonesia"),
                  tr(f"Layanan KITAS, KITAP, visa, RPTKA, MERP, dan legalitas usaha untuk WNA di Indonesia. {n} layanan lengkap dengan persyaratan, alur, dan konsultasi gratis.",
                     f"KITAS, KITAP, visa, RPTKA, MERP and business legality services for foreigners in Indonesia. {n} complete services with requirements, process and free consultation."),
                  body, "home", [org, site])


# ----------------------------------------------------------------- CATALOG
def page_catalog():
    svs = SERVICES()
    chips = f'<button class="chip on" data-cat="all">{tr("Semua", "All")}<small>{len(svs)}</small></button>' + "".join(
        f'<button class="chip" data-cat="{c["id"]}">{E(c["name"])}<small>{cat_count(c["id"])}</small></button>' for c in cats())
    blocks = ""
    for c in cats():
        cards = "".join(svc_card(s) for s in svs if s["cat"] == c["id"])
        blocks += f'''<div class="cat-block" id="cat-{c["id"]}"><header><div><span class="eyebrow">{E(c["en"])}</span><h2>{E(c["name"])}</h2><p>{E(c["blurb"])}</p></div></header>
        <div class="grid" style="grid-template-columns:repeat(auto-fill,minmax(270px,1fr))">{cards}</div></div>'''
    body = f'''
<section class="page-hero"><div class="container">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{H("index.html")}">{tr("Beranda", "Home")}</a><span class="sep">/</span><span>{tr("Layanan", "Services")}</span></nav>
  <h1>{tr("Seluruh layanan visa, KITAS &amp; legalitas", "All visa, KITAS &amp; legal services")}</h1>
  <p class="sub">{len(svs)} {tr("layanan dalam", "services in")} {len(CATEGORIES)} {tr("kategori. Setiap layanan dilengkapi persyaratan dokumen, alur proses, estimasi waktu, dan hal yang perlu diwaspadai.", "categories. Each service includes document requirements, process flow, timeline estimates and things to watch out for.")}</p>
</div></section>
<section class="sec" style="padding-top:2.5rem"><div class="container">
  <div class="tools"><label class="searchbox">{ico("search")}<input id="cat-q" type="search" placeholder="{tr("Cari layanan, misalnya “KITAS kerja”, “MERP”, “PT PMA”…", "Search services, e.g. “work KITAS”, “MERP”, “PT PMA”…")}" aria-label="{tr("Cari layanan", "Search services")}"></label></div>
  <div class="chips" role="tablist">{chips}</div>
  <div id="catalog">{blocks}<div class="no-res"><h3>{tr("Layanan tidak ditemukan", "No services found")}</h3><p>{tr("Coba kata kunci lain, atau", "Try another keyword, or")} <a target="_blank" rel="noopener" href="{wa(tr("Halo Visaku, saya mencari layanan: ", "Hello Visaku, I am looking for: "))}">{tr("tanyakan langsung via WhatsApp", "ask us directly via WhatsApp")}</a>.</p></div></div>
</div></section>
{cta_band()}'''
    return layout(tr("Semua Layanan Visa, KITAS, KITAP & Legalitas — Visaku", "All Visa, KITAS, KITAP & Legal Services — Visaku"),
                  tr(f"Daftar lengkap {len(svs)} layanan Visaku: KITAS kerja, investor, keluarga, lansia, KITAP, visa kunjungan, RPTKA, MERP, PT PMA, dan lainnya.",
                     f"Full list of {len(svs)} Visaku services: work, investor, family and retirement KITAS, KITAP, visit visas, RPTKA, MERP, PT PMA and more."),
                  body, "layanan", [
                      page_ld("CollectionPage", tr("Semua layanan visa, KITAS & legalitas", "All visa, KITAS & legal services"),
                              tr(f"Daftar lengkap {len(svs)} layanan Visaku.", f"Full list of {len(svs)} Visaku services."), "layanan/index.html"),
                      crumbs_ld((tr("Beranda", "Home"), ""), (tr("Layanan", "Services"), "layanan/index.html"))])


# ----------------------------------------------------------------- DETAIL
def page_service(s):
    by = BY(); cc = cat(s["cat"])
    facts = "".join(f'<div class="fact"><small>{E(k)}</small><span>{E(v)}</span></div>' for k, v in s["facts"])
    who = "".join(f'<li>{ico("check")}<span>{E(w)}</span></li>' for w in s["who"])
    reqs = ""
    for title, items in s["reqs"]:
        reqs += f'<div class="req-group"><h4>{E(title)}</h4>' + "".join(
            f'<label class="chk"><input type="checkbox"><span class="box">{ico("check")}</span><span class="tx">{E(i)}</span></label>' for i in items) + "</div>"
    steps_html = "".join(f"<li><h4>{E(t)}</h4><p>{E(d)}</p></li>" for t, d in s["steps"])
    warn = ""
    if s["warn"]:
        warn = f'<section id="waspada"><div class="alert"><h4>{ico("alert")} {tr("Hal yang perlu diwaspadai", "Things to watch out for")}</h4><ul>' + "".join(f'<li>{ico("alert")}<span>{E(w)}</span></li>' for w in s["warn"]) + "</ul></div></section>"
    faq = ""
    if s["faqs"]:
        faq = f'<section id="faq"><h2>{tr("Pertanyaan umum", "Common questions")}</h2><div class="faq">' + "".join(
            f'<details><summary>{E(q)}{ico("plus")}</summary><div class="ans">{E(a)}</div></details>' for q, a in s["faqs"]) + "</div></section>"
    rel = ""
    if s["related"]:
        rel = f'<section id="terkait"><h2>{tr("Layanan terkait", "Related services")}</h2><div class="grid" style="grid-template-columns:repeat(auto-fill,minmax(240px,1fr))">' + "".join(
            svc_card(by[r]) for r in s["related"] if r in by) + "</div></section>"
    legal = f'<div class="legal"><b>{tr("Dasar hukum", "Legal basis")}:</b> {E(s["law"])}</div>' if s["law"] else ""
    toc_items = [("ringkasan", tr("Ringkasan", "Overview")), ("cocok", tr("Cocok untuk siapa", "Who it is for")), ("fakta", tr("Fakta ringkas", "Key facts")),
                 ("dokumen", tr("Persyaratan dokumen", "Document requirements")), ("proses", tr("Alur proses", "Process"))]
    if s["warn"]: toc_items.append(("waspada", tr("Perlu diwaspadai", "Watch out")))
    if s["faqs"]: toc_items.append(("faq", tr("Pertanyaan umum", "FAQ")))
    if s["related"]: toc_items.append(("terkait", tr("Layanan terkait", "Related")))
    toc = "".join(f'<a href="#{i}">{E(t)}</a>' for i, t in toc_items)
    svc_news = news_block(news_for_service(s), 3, tr("Kabar terbaru terkait", "Latest related updates"))
    msg = tr(f"Halo Visaku, saya ingin konsultasi layanan: {s['name']}.", f"Hello Visaku, I would like a consultation about: {s['name']}.")
    intro = "".join(f"<p>{E(p)}</p>" for p in s["intro"])
    tag = f'<span class="tag" style="margin-bottom:.8rem">{E(s["tag"])}</span>' if s["tag"] else ""
    body = f'''
<section class="page-hero"><div class="container">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{H("index.html")}">{tr("Beranda", "Home")}</a><span class="sep">/</span><a href="{H("layanan/index.html")}">{tr("Layanan", "Services")}</a><span class="sep">/</span><a href="{H("layanan/index.html")}#cat-{cc["id"]}">{E(cc["name"])}</a><span class="sep">/</span><span>{E(short_name(s))}</span></nav>
  {tag}
  <h1>{E(s["name"])}</h1>
  <div class="en-name">{E(s["sub"])}</div>
  <p class="sub">{E(s["short"])}</p>
  <div class="hero-btns">
    <a class="btn btn-gold" target="_blank" rel="noopener" href="{wa(msg)}">{ico("chat")} {tr("Konsultasi layanan ini", "Consult on this service")} {ico("arrow", "arrow")}</a>
    <a class="btn btn-ghost" href="#dokumen">{tr("Lihat daftar dokumen", "See document list")}</a>
  </div>
</div></section>
<div class="container detail">
  <div class="detail-main">
    <section id="ringkasan"><h2>{tr("Ringkasan", "Overview")}</h2>{intro}</section>
    <section id="cocok"><h2>{tr("Cocok untuk siapa", "Who it is for")}</h2><ul class="who">{who}</ul></section>
    <section id="fakta"><h2>{tr("Fakta ringkas", "Key facts")}</h2><div class="facts">{facts}</div></section>
    <section id="dokumen"><h2>{tr("Persyaratan dokumen", "Document requirements")}</h2>
      <p>{tr("Centang dokumen yang sudah Anda siapkan — progres tersimpan di perangkat ini. Daftar bersifat umum; kami menyesuaikannya dengan kasus Anda.", "Tick the documents you have ready — progress is saved on this device. The list is general; we tailor it to your case.")}</p>
      <div class="progress"><div class="bar"><i></i></div><span class="progress-txt">0 {tr("dokumen siap", "documents ready")}</span></div>
      <div data-checklist="{s["slug"]}">{reqs}</div>
    </section>
    <section id="proses"><h2>{tr("Alur proses", "Process")}</h2><ol class="steps">{steps_html}</ol></section>
    {warn}
    {faq}
    {rel}
    {svc_news}
    {legal}
    <p class="disclaimer">{tr("Informasi ini bersifat umum dan edukatif; ketentuan, tarif PNBP, dan estimasi waktu dapat berubah sewaktu-waktu mengikuti kebijakan Imigrasi, Kemnaker, dan instansi terkait. Tim Visaku memverifikasi persyaratan terbaru sebelum pengajuan.", "This information is general and educational; rules, PNBP fees and timelines may change at any time following Immigration, Manpower Ministry and other agency policy. The Visaku team verifies the latest requirements before filing.")}</p>
  </div>
  <aside class="sidebar">
    <div class="side-card dark"><h3>{tr("Butuh bantuan ahli?", "Need expert help?")}</h3><p>{tr("Konsultasi awal gratis. Kami cek kelayakan, susun daftar dokumen, dan jelaskan estimasi biaya secara tertulis.", "Free initial consultation. We check eligibility, prepare your document list and explain the cost estimate in writing.")}</p>
      <a class="btn btn-gold" target="_blank" rel="noopener" href="{wa(msg)}">{ico("chat")} Chat WhatsApp</a>
      <a class="btn btn-outline-light" href="{H("kontak.html")}?layanan={quote(s["name"])}">{tr("Isi formulir", "Fill in the form")}</a>
      <div class="contact-mini"><a href="tel:+{WA_NUMBER}">{ico("phone")}{WA_DISPLAY}</a><a href="mailto:{EMAIL}">{ico("mail")}{EMAIL}</a><span style="display:flex;gap:.6rem;align-items:center;color:#aab8cf">{ico("clock")}{tr(HOURS, "Mon–Sun · 08.00–19.45 WIB")}</span></div>
    </div>
    <div class="side-card toc"><h4 style="font-family:var(--sans);font-size:.72rem;letter-spacing:.16em;text-transform:uppercase;color:var(--gold-700);margin-bottom:.8rem">{tr("Di halaman ini", "On this page")}</h4>{toc}</div>
  </aside>
</div>
{cta_band()}'''
    schema = [
        {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "alternateName": s["sub"], "description": s["short"],
         "provider": {"@type": "ProfessionalService", "@id": ORG_ID, "name": "Visaku", "url": SITE + "/"}, "areaServed": "ID", "serviceType": cc["name"]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": tr("Beranda", "Home"), "item": f"{SITE}/{PFX}"},
            {"@type": "ListItem", "position": 2, "name": tr("Layanan", "Services"), "item": f"{SITE}/{PFX}layanan/index.html"},
            {"@type": "ListItem", "position": 3, "name": s["name"], "item": f"{SITE}/{PFX}{url_of(s)}"}]},
    ]
    if s["faqs"]:
        schema.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faqs"]]})
    return layout(svc_title(s), svc_desc(s), body, "layanan", schema)


# ----------------------------------------------------------------- PANDUAN
def page_panduan():
    c = C()
    roadmap = c.ROADMAP if EN() else [
        ("RPTKA disahkan", "Kemnaker · TKA Online", "3–7 hari kerja"),
        ("Notifikasi & DKP-TKA", "Pembayaran USD 100/bulan/TKA", "1–3 hari kerja"),
        ("e-Visa (VITAS 312) terbit", "Imigrasi · e-Visa", "3–7 hari kerja"),
        ("Tiba di Indonesia", "Wajib ajukan ITAS ≤ 30 hari", "—"),
        ("ITAS terbit", "Foto & sidik jari di kantor imigrasi", "5–10 hari kerja"),
        ("MERP · STM · SKTT", "Mobilitas & kewajiban lapor", "3–7 hari kerja"),
    ]
    rm = "".join(f'<li><h4>{E(t)}</h4><p>{E(d)} · <b style="color:var(--gold-700)">{E(w)}</b></p></li>' for t, d, w in roadmap)
    pit = "".join(f'<div class="pit rv">{ico("alert")}<div><b>{E(t)}</b><span>{E(d)}</span></div></div>' for t, d in c.PITFALLS)
    gl = "".join(f"<div><dt>{E(t)}</dt><dd>{E(d)}</dd></div>" for t, d in c.GLOSSARY)
    body = f'''
<section class="page-hero"><div class="container">
  <nav class="crumbs"><a href="{H("index.html")}">{tr("Beranda", "Home")}</a><span class="sep">/</span><span>{tr("Panduan", "Guide")}</span></nav>
  <h1>{tr("Panduan visa &amp; izin tinggal Indonesia", "Indonesia visa &amp; stay permit guide")}</h1>
  <p class="sub">{tr("Memahami perbedaan jenis izin, urutan proses, kesalahan yang sering terjadi, dan istilah keimigrasian — ditulis sederhana untuk WNA dan HRD perusahaan.", "Understand permit types, the order of the process, common mistakes and immigration terms — written simply for foreigners and company HR teams.")}</p>
</div></section>
<section class="sec"><div class="container">
  <div class="sec-head"><span class="eyebrow">{tr("Dasar", "Basics")}</span><h2>Visa vs KITAS vs KITAP</h2></div>
  {cmp_table()}
  <p class="note" style="margin-top:1rem">{tr("*Masa berlaku visa berbeda per jenis (VOA 30 hari, C1 60 hari, D1 hingga 1–5 tahun, dsb.).", "*Visa validity differs by type (VOA 30 days, C1 60 days, D1 up to 1–5 years, etc.).")}</p>
</div></section>
<section class="sec bg-paper"><div class="container" style="display:grid;grid-template-columns:1fr 1fr;gap:3.5rem;align-items:start" id="road">
  <div><span class="eyebrow">{tr("Contoh alur", "Sample flow")}</span><h2>{tr("Perjalanan KITAS Kerja", "The Work KITAS journey")}</h2><p style="color:var(--muted)">{tr("Estimasi bersifat perkiraan dan bergantung kelengkapan dokumen serta antrean instansi. Total waktu biasanya 3–6 minggu.", "Estimates are approximate and depend on document completeness and agency queues. Total time is usually 3–6 weeks.")}</p>
  <a class="btn btn-ghost" href="{H("layanan/itas-kerja-312.html")}">{tr("Detail KITAS Kerja", "Work KITAS details")}</a></div>
  <ol class="steps">{rm}</ol>
</div></section>
<style>@media(max-width:900px){{#road{{grid-template-columns:1fr!important}}}}</style>
<section class="sec"><div class="container">
  <div class="sec-head"><span class="eyebrow">{tr("Hindari risiko", "Avoid risk")}</span><h2>{tr("Kesalahan yang paling sering terjadi", "The most common mistakes")}</h2><p>{tr("Overstay dikenai Rp1.000.000 per hari, dan pelanggaran jenis visa dapat berujung deportasi serta penangkalan.", "Overstay is charged Rp1,000,000 per day, and breaching visa conditions can lead to deportation and a re-entry ban.")}</p></div>
  <div class="grid g-3" style="grid-template-columns:repeat(auto-fill,minmax(300px,1fr))">{pit}</div>
</div></section>
<section class="sec bg-paper"><div class="container">
  <div class="sec-head"><span class="eyebrow">{tr("Glosarium", "Glossary")}</span><h2>{tr("Istilah keimigrasian A–Z", "Immigration terms A–Z")}</h2></div>
  <dl class="gloss">{gl}</dl>
</div></section>
{cta_band()}'''
    return layout(tr("Panduan Visa, KITAS & KITAP Indonesia + Glosarium | Visaku", "Indonesia Visa, KITAS & KITAP Guide + Glossary | Visaku"),
                  tr("Panduan lengkap perbedaan visa, KITAS, KITAP, alur proses KITAS kerja, kesalahan umum, serta glosarium istilah keimigrasian Indonesia.",
                     "A complete guide to the differences between visas, KITAS and KITAP, the Work KITAS process, common mistakes and a glossary of Indonesian immigration terms."),
                  body, "panduan", [
                      page_ld("WebPage", tr("Panduan visa, KITAS & KITAP Indonesia + glosarium", "Indonesia visa, KITAS & KITAP guide + glossary"),
                              tr("Panduan perbedaan visa, KITAS, KITAP dan glosarium istilah keimigrasian.", "Guide to visas, KITAS, KITAP and a glossary of immigration terms."), "panduan.html"),
                      crumbs_ld((tr("Beranda", "Home"), ""), (tr("Panduan", "Guide"), "panduan.html"))])


# ----------------------------------------------------------------- FAQ
def page_faq():
    c = C(); groups = ""; ld = []
    for title, qa in c.FAQ_GROUPS:
        groups += f'<div class="faq-group"><h3>{E(title)}</h3>' + "".join(
            f'<details><summary>{E(q)}{ico("plus")}</summary><div class="ans">{E(a)}</div></details>' for q, a in qa) + "</div>"
        ld += [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]
    body = f'''
<section class="page-hero"><div class="container">
  <nav class="crumbs"><a href="{H("index.html")}">{tr("Beranda", "Home")}</a><span class="sep">/</span><span>FAQ</span></nav>
  <h1>{tr("Pertanyaan yang sering diajukan", "Frequently asked questions")}</h1>
  <p class="sub">{tr("Jawaban singkat dan jelas tentang visa, KITAS, KITAP, izin kerja TKA, biaya, dan keamanan proses.", "Short, clear answers about visas, KITAS, KITAP, work authorization, fees and process safety.")}</p>
</div></section>
<section class="sec" style="padding-top:2.5rem"><div class="container" style="max-width:900px">
  <label class="searchbox" style="margin-bottom:1.5rem">{ico("search")}<input id="faq-q" type="search" placeholder="{tr("Cari pertanyaan…", "Search questions…")}" aria-label="{tr("Cari pertanyaan", "Search questions")}"></label>
  <div class="faq">{groups}</div>
  <div class="cta-band" style="margin-top:3rem;grid-template-columns:1fr"><div style="position:relative;z-index:1"><h2 style="font-size:2rem">{tr("Pertanyaan Anda belum terjawab?", "Question not answered?")}</h2><p>{tr("Tim kami siap membantu setiap hari.", "Our team is ready to help every day.")}</p><p style="margin-top:1.2rem"><a class="btn btn-gold" target="_blank" rel="noopener" href="{wa(tr("Halo Visaku, saya punya pertanyaan: ", "Hello Visaku, I have a question: "))}">{ico("chat")} {tr("Tanya via WhatsApp", "Ask via WhatsApp")}</a></p></div></div>
</div></section>'''
    return layout(tr("FAQ Visa, KITAS & Izin Tinggal Indonesia | Visaku", "FAQ: Indonesia Visa, KITAS & Stay Permits | Visaku"),
                  tr("Jawaban atas pertanyaan umum seputar visa, KITAS, KITAP, RPTKA, MERP, overstay, biaya, dan proses pengurusan izin tinggal di Indonesia.",
                     "Answers to common questions about visas, KITAS, KITAP, RPTKA, MERP, overstay, fees and the stay-permit process in Indonesia."),
                  body, "faq", [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": ld}])


# ----------------------------------------------------------------- ABOUT
def page_about():
    c = C(); n = len(SERVICES_ID)
    why = "".join(f'<div class="why-i rv"><div class="num">0{i+1}</div><h4>{E(t)}</h4><p>{E(d)}</p></div>' for i, (t, d) in enumerate(c.WHY))
    body = f'''
<section class="page-hero"><div class="container">
  <nav class="crumbs"><a href="{H("index.html")}">{tr("Beranda", "Home")}</a><span class="sep">/</span><span>{tr("Tentang", "About")}</span></nav>
  <h1>{tr("Legalitas WNA yang rapi, aman, dan tanpa kejutan", "Foreigner legality that is tidy, safe and free of surprises")}</h1>
  <p class="sub">{tr("Visaku adalah mitra perizinan bagi ekspatriat, investor, dan keluarga WNA di Indonesia — berfokus pada visa, KITAS/KITAP, izin kerja TKA, dan legalitas usaha.", "Visaku is the permit partner for expatriates, investors and foreign families in Indonesia — focused on visas, KITAS/KITAP, work authorization and business legality.")}</p>
</div></section>
<section class="sec"><div class="container" style="display:grid;grid-template-columns:1.1fr .9fr;gap:3.5rem;align-items:center" id="about-g">
  <div><span class="eyebrow">{tr("Cerita kami", "Our story")}</span><h2>{tr("Lebih dari satu dekade mendampingi WNA di Indonesia", "More than a decade supporting foreigners in Indonesia")}</h2>
  <p style="color:var(--muted)">{tr("Sejak 2009, Visaku membantu perusahaan dan individu menavigasi regulasi keimigrasian dan ketenagakerjaan yang terus berubah. Kami percaya urusan izin harus transparan: Anda tahu dokumen apa yang dibutuhkan, berapa lama prosesnya, dan apa risikonya sebelum membayar.", "Since 2009, Visaku has helped companies and individuals navigate ever-changing immigration and manpower regulations. We believe permit work must be transparent: you know which documents are needed, how long it takes and what the risks are before you pay.")}</p>
  <p style="color:var(--muted)">{tr("Pendekatan kami sederhana — gunakan jalur resmi, verifikasi setiap dokumen, jelaskan dengan bahasa yang mudah dipahami, dan ingatkan tenggat sebelum terlambat.", "Our approach is simple — use official channels, verify every document, explain in plain language and remind you of deadlines before it is too late.")}</p>
  <a class="btn btn-gold" href="{H("kontak.html")}">{tr("Mulai konsultasi", "Start a consultation")} {ico("arrow", "arrow")}</a></div>
  <div class="stat-row" style="grid-template-columns:1fr 1fr">
    <div class="stat rv"><b>2009</b><span>{tr("Berdiri sejak", "Established")}</span></div>
    <div class="stat rv"><b data-count="5.0">5.0</b><span>{tr("Rating Google", "Google rating")}</span></div>
    <div class="stat rv"><b data-count="120" data-suffix="+">120+</b><span>{tr("Ulasan Google", "Google reviews")}</span></div>
    <div class="stat rv"><b data-count="{n}">{n}</b><span>{tr("Layanan", "Services")}</span></div>
  </div>
</div></section>
<style>@media(max-width:900px){{#about-g{{grid-template-columns:1fr!important}}}}</style>
<section class="sec bg-paper"><div class="container"><div class="sec-head"><span class="eyebrow">{tr("Prinsip", "Principles")}</span><h2>{tr("Nilai yang kami pegang", "The values we hold")}</h2></div><div class="why">{why}</div></div></section>
<section class="sec"><div class="container">
  <div class="sec-head"><span class="eyebrow">{tr("Jejaring resmi", "Official network")}</span><h2>{tr("Ekosistem domain Visaku", "The Visaku domain ecosystem")}</h2><p>{tr("Visaku dikenal melalui beberapa domain resmi. Situs ini (visaku.net) menghadirkan katalog layanan yang lebih lengkap dan mudah dijelajahi.", "Visaku is reached through several official domains. This site (visaku.net) presents a more complete, easier-to-browse service catalog.")}</p></div>
  <div class="grid" style="grid-template-columns:repeat(auto-fill,minmax(220px,1fr))">
    <a class="cat-card" target="_blank" rel="noopener" href="https://visaku.id/"><div class="cat-ic">{ico("globe")}</div><h3 style="font-size:1.4rem">visaku.id</h3><p>{tr("Situs utama &amp; komunitas Visaku.", "Main Visaku site &amp; community.")}</p></a>
    <a class="cat-card" target="_blank" rel="noopener" href="https://visaku.co.id/"><div class="cat-ic">{ico("globe")}</div><h3 style="font-size:1.4rem">visaku.co.id</h3><p>{tr("Situs resmi korporat.", "Official corporate site.")}</p></a>
    <a class="cat-card" href="{H("index.html")}"><div class="cat-ic">{ico("globe")}</div><h3 style="font-size:1.4rem">visaku.net</h3><p>{tr("Katalog layanan visa &amp; KITAS lengkap.", "Complete visa &amp; KITAS service catalog.")}</p></a>
  </div>
</div></section>
{cta_band()}'''
    return layout(tr("Tentang Visaku — Mitra Legalitas WNA di Indonesia", "About Visaku — Legal Partner for Foreigners in Indonesia"),
                  tr("Visaku sejak 2009 mendampingi ekspatriat, investor, dan keluarga WNA dalam visa, KITAS, KITAP, izin kerja TKA, dan legalitas usaha.",
                     "Since 2009 Visaku has supported expatriates, investors and foreign families with visas, KITAS, KITAP, work authorization and business legality."),
                  body, "tentang", [
                      page_ld("AboutPage", tr("Tentang Visaku", "About Visaku"),
                              tr("Visaku sejak 2009 mendampingi WNA dalam visa, KITAS, KITAP, izin kerja TKA, dan legalitas usaha.", "Since 2009 Visaku has supported foreigners with visas, KITAS, KITAP, work authorization and business legality."),
                              "tentang.html", about={"@id": ORG_ID}),
                      crumbs_ld((tr("Beranda", "Home"), ""), (tr("Tentang", "About"), "tentang.html"))])


# ----------------------------------------------------------------- CONTACT
def page_contact():
    svs = SERVICES()
    opts = f'<option value="">{tr("Pilih layanan (opsional)", "Choose a service (optional)")}</option>' + "".join(
        f'<optgroup label="{E(c["name"])}">' + "".join(f'<option value="{E(s["name"])}">{E(s["name"])}</option>' for s in svs if s["cat"] == c["id"]) + "</optgroup>" for c in cats())
    body = f'''
<section class="page-hero"><div class="container">
  <nav class="crumbs"><a href="{H("index.html")}">{tr("Beranda", "Home")}</a><span class="sep">/</span><span>{tr("Kontak", "Contact")}</span></nav>
  <h1>{tr("Konsultasi gratis dengan tim Visaku", "Free consultation with the Visaku team")}</h1>
  <p class="sub">{tr("Ceritakan kebutuhan Anda. Kami balas dengan rekomendasi jalur, daftar dokumen, dan estimasi tertulis.", "Tell us what you need. We reply with a recommended route, document list and written estimate.")}</p>
</div></section>
<section class="sec" style="padding-top:2.5rem"><div class="container contact-grid">
  <div>
    <div class="info-row"><div class="cat-ic">{ico("chat")}</div><div><b>WhatsApp</b><a target="_blank" rel="noopener" href="{wa(tr("Halo Visaku, saya ingin konsultasi.", "Hello Visaku, I would like a consultation."))}">{WA_DISPLAY}</a></div></div>
    <div class="info-row"><div class="cat-ic">{ico("phone")}</div><div><b>{tr("Telepon", "Phone")}</b><a href="tel:+{WA_NUMBER}">{WA_DISPLAY}</a></div></div>
    <div class="info-row"><div class="cat-ic">{ico("mail")}</div><div><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></div></div>
    <div class="info-row"><div class="cat-ic">{ico("clock")}</div><div><b>{tr("Jam layanan", "Service hours")}</b><span>{tr(HOURS, "Mon–Sun · 08.00–19.45 WIB")}</span></div></div>
    <p class="note" style="margin-top:1.4rem">{tr("Formulir ini membuka WhatsApp dengan pesan yang sudah terisi — data Anda tidak disimpan di situs ini.", "This form opens WhatsApp with a pre-filled message — your data is not stored on this site.")}</p>
  </div>
  <form class="form" id="contact-form" novalidate>
    <div class="two"><div class="field"><label for="nama">{tr("Nama lengkap", "Full name")}</label><input id="nama" name="nama" required autocomplete="name"></div>
    <div class="field"><label for="warga">{tr("Kewarganegaraan", "Nationality")}</label><input id="warga" name="warga"></div></div>
    <div class="two"><div class="field"><label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email"></div>
    <div class="field"><label for="posisi">{tr("Posisi saat ini", "Current location")}</label><select id="posisi" name="posisi"><option>{tr("Masih di luar negeri", "Still abroad")}</option><option>{tr("Sudah di Indonesia", "Already in Indonesia")}</option></select></div></div>
    <div class="field"><label for="layanan">{tr("Layanan yang dibutuhkan", "Service needed")}</label><select id="layanan" name="layanan">{opts}</select></div>
    <div class="field"><label for="pesan">{tr("Ceritakan kebutuhan Anda", "Tell us what you need")}</label><textarea id="pesan" name="pesan" placeholder="{tr("Contoh: Saya akan bekerja sebagai manajer di Jakarta mulai bulan depan…", "Example: I will start work as a manager in Jakarta next month…")}"></textarea></div>
    <button class="btn btn-gold" type="submit">{ico("chat")} {tr("Kirim via WhatsApp", "Send via WhatsApp")} {ico("arrow", "arrow")}</button>
  </form>
</div></section>'''
    return layout(tr("Kontak & Konsultasi Gratis — Visaku", "Contact & Free Consultation — Visaku"),
                  tr("Hubungi Visaku via WhatsApp, telepon, atau email untuk konsultasi gratis visa, KITAS, KITAP, RPTKA, dan legalitas usaha.",
                     "Contact Visaku via WhatsApp, phone or email for a free consultation on visas, KITAS, KITAP, RPTKA and business legality."),
                  body, "kontak", [
                      page_ld("ContactPage", tr("Kontak & konsultasi gratis", "Contact & free consultation"),
                              tr("Hubungi Visaku via WhatsApp, telepon, atau email.", "Contact Visaku via WhatsApp, phone or email."),
                              "kontak.html", mainEntity={"@id": ORG_ID}),
                      crumbs_ld((tr("Beranda", "Home"), ""), (tr("Kontak", "Contact"), "kontak.html"))])


def page_404():
    body = '''<section class="sec"><div class="container" style="text-align:center;max-width:640px"><span class="eyebrow" style="justify-content:center">Error 404</span><h1 style="font-size:4rem">Halaman tidak ditemukan</h1><p style="color:var(--muted)">Tautan yang Anda buka mungkin sudah berpindah. / The link may have moved.</p><p><a class="btn btn-primary" href="/">Beranda</a> <a class="btn btn-ghost" href="/en/">Home (EN)</a></p></div></section>'''
    return layout("404 — Visaku", "404", body, "", [])


# ----------------------------------------------------------------- MAIN
def render(lang):
    global LANG, PFX, B, PATH
    LANG = lang; PFX = "en/" if lang == "en" else ""
    pages = [("index.html", page_home), ("layanan/index.html", page_catalog), ("panduan.html", page_panduan),
             ("faq.html", page_faq), ("tentang.html", page_about), ("kontak.html", page_contact),
             ("berita/index.html", page_news)]
    pages += [(url_of(s), (lambda s=s: page_service(s))) for s in SERVICES()]
    if lang == "id":
        pages.append(("404.html", page_404))
    for path, fn in pages:
        PATH = path
        B = "../" * (path.count("/") + (1 if lang == "en" else 0))
        if path == "404.html":
            B = ""
        write(PFX + path, fn())
    write(PFX + "feed.xml", feed_xml())
    write("js/search-index.js" if lang == "id" else "js/search-index-en.js",
          "window.VISAKU_INDEX=" + json.dumps(search_index(), ensure_ascii=False) + ";")
    return [PFX + p for p, _ in pages if p != "404.html"]


def llms_txt():
    out = ["# Visaku", "",
           "> Visaku (visaku.net) adalah penyedia jasa visa, KITAS/ITAS, KITAP, izin kerja TKA (RPTKA), dan legalitas usaha untuk WNA di Indonesia sejak 2009. "
           "Visaku.net provides Indonesian visa, KITAS/ITAS, KITAP, work-permit (RPTKA) and business-legality services for foreigners, since 2009.", "",
           f"Kontak / Contact: WhatsApp +{WA_NUMBER} · {EMAIL}", "",
           "## Halaman utama / Key pages",
           f"- [Beranda]({SITE}/): ringkasan layanan, Visa Finder", f"- [Home (EN)]({SITE}/en/)",
           f"- [Semua layanan]({SITE}/layanan/index.html)", f"- [All services]({SITE}/en/layanan/index.html)",
           f"- [Panduan & glosarium]({SITE}/panduan.html)", f"- [Guide & glossary]({SITE}/en/panduan.html)",
           f"- [Kabar terbaru (otomatis)]({SITE}/berita/index.html)", f"- [Latest updates (auto)]({SITE}/en/berita/index.html)",
           f"- [FAQ]({SITE}/faq.html)", ""]
    for c in CATEGORIES:
        out.append(f"## {c['name']} / {DA.CAT_EN[c['id']][0]}")
        for sv_ in SERVICES_ID:
            if sv_["cat"] == c["id"]:
                e = DA.E[sv_["slug"]]
                out.append(f"- [{sv_['name']}]({SITE}/layanan/{sv_['slug']}.html) · [{e['name']}]({SITE}/en/layanan/{sv_['slug']}.html): {sv_['short']}")
        out.append("")
    out.append("Catatan: informasi bersifat umum dan dapat berubah; verifikasi ke Ditjen Imigrasi. / Information is general and may change; verify with the Directorate General of Immigration.")
    return "\n".join(out) + "\n"


def main():
    for d in ("layanan", "en", "berita"):
        p = os.path.join(ROOT, d)
        if os.path.isdir(p):
            shutil.rmtree(p)
    urls = render("id") + render("en")
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    for u in urls:
        loc = u if u != "index.html" else ""
        loc = loc if loc != "en/index.html" else "en/"
        base = u[3:] if u.startswith("en/") else u
        b2 = "" if base == "index.html" else base
        lm = LASTMOD.get(u, {}).get("d", TODAY)
        pr = "1.0" if base == "index.html" else ("0.9" if base in ("layanan/index.html", "berita/index.html") else "0.8")
        cf = "daily" if base in ("index.html", "berita/index.html") else "weekly"
        sm += (f"  <url><loc>{SITE}/{loc}</loc><lastmod>{lm}</lastmod><changefreq>{cf}</changefreq><priority>{pr}</priority>"
               f'<xhtml:link rel="alternate" hreflang="id" href="{SITE}/{b2}"/>'
               f'<xhtml:link rel="alternate" hreflang="en" href="{SITE}/en/{b2}"/></url>\n')
    sm += "</urlset>\n"
    write("sitemap.xml", sm)
    bots = "".join(f"User-agent: {b}\nAllow: /\n" for b in ("GPTBot", "ClaudeBot", "PerplexityBot", "Google-Extended"))
    write("robots.txt", f"User-agent: *\nAllow: /\n\n{bots}\nSitemap: {SITE}/sitemap.xml\n")
    write("llms.txt", llms_txt())
    feed = {"updated": NEWS.get("updated"), "items": [
        {k: i[k] for k in ("t", "s", "d", "u", "l")} for l in ("id", "en") for i in [x for x in NEWS.get("items", []) if x.get("l") == l][:40]]}
    write("news-feed.json", json.dumps(feed, ensure_ascii=False))
    write(f"{INDEXNOW_KEY}.txt", INDEXNOW_KEY)
    os.makedirs(os.path.dirname(LASTMOD_FILE), exist_ok=True)
    json.dump(LASTMOD, open(LASTMOD_FILE, "w", encoding="utf-8"), indent=0)
    print(f"OK: {len(SERVICES_ID)} layanan x 2 bahasa, {len(urls)} halaman, {sum(1 for v in LASTMOD.values() if v['d'] == TODAY)} berubah hari ini")


if __name__ == "__main__":
    main()
