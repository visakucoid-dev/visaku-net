# -*- coding: utf-8 -*-
"""Util berita: klasifikasi topik, penyaring relevansi, muat/simpan data/news.json."""
import json, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
NEWS_FILE = os.path.join(ROOT, "data", "news.json")

# kunci topik -> (label ID, label EN, slug layanan terkait, regex)
TOPICS = {
    "golden":   ("Golden Visa", "Golden Visa", "golden-visa", r"golden visa|visa emas"),
    "second":   ("Second Home Visa", "Second Home Visa", "itas-second-home", r"second home"),
    "nomad":    ("Remote Worker / Nomad", "Remote Worker / Nomad", "itas-remote-worker", r"digital nomad|remote worker|e33g|visa nomad|nomad visa"),
    "voa":      ("VOA & Visa Kunjungan", "VOA & Visit Visa", "visa-on-arrival", r"visa on arrival|\bvoa\b|visa kunjungan|bebas visa|visa[- ]free|e-?visa|evisa|visa wisata|tourist visa"),
    "kitap":    ("KITAP", "KITAP", "kitap", r"\bkitap\b|\bitap\b|izin tinggal tetap|permanent (stay|residen)"),
    "kitas":    ("KITAS / ITAS", "KITAS / ITAS", "itas-kerja-312", r"\bkitas\b|\bitas\b|izin tinggal terbatas|limited stay|stay permit|residence permit"),
    "tka":      ("Tenaga Kerja Asing", "Foreign Workers", "rptka", r"rptka|tenaga kerja asing|\btka\b|dkp-?tka|foreign worker|expat"),
    "overstay": ("Overstay & Sanksi", "Overstay & Sanctions", "perpanjangan-itas", r"overstay|deportasi|penangkalan|deport"),
    "investasi": ("Investasi & PT PMA", "Investment & PT PMA", "pt-pma", r"pt pma|penanaman modal asing|investor asing|foreign invest|kbli|oss"),
    "warga":    ("Kewarganegaraan", "Citizenship", "naturalisasi", r"naturalisasi|kewarganegaraan|citizenship|dwi kewarganegaraan"),
    "imigrasi": ("Kebijakan Imigrasi", "Immigration Policy", "visa-kunjungan-211", r"imigrasi|keimigrasian|immigration"),
}

MUST = re.compile("|".join(v[3] for v in TOPICS.values()) + r"|izin tinggal|paspor|visa", re.I)
BAD = re.compile(
    r"tersangka|ditangkap|diamankan|tppo|psk\b|narkoba|prostitusi|pelicin|korupsi|pembunuhan|penipuan|"
    r"konser|atlet|pemain|sepak ?bola|persib|padel|liga |klub|gol |juara|"
    r"arrested|smuggl|drug|murder|football|concert|footballer|scam|sex|prostitut|fraud|"
    r"paspor|passport|malaysia|umrah|haji|destinasi|bersalju|liburan|quiz|kuis|schengen|peringkat|kebocoran|rusia|"
    r"kanwil|korpri|asn|upacara|pelantikan|sertijab|hut |dies natalis|tolak terbang|ditolak masuk|warga indonesia|"
    r"peretas|siber|ruu kks|pungli|pemerasan|dituding|wni|jemaah|pmi|pekerja migran|tki", re.I)
FOREIGN = re.compile(r"wna|orang asing|asing|foreign|expat|turis|wisatawan|tourist|investor|izin tinggal|kitas|itas|kitap|"
                     r"visa|rptka|tka|golden|second home|nomad|naturalisasi|kewarganegaraan|stay permit|residen", re.I)


SOCIAL = re.compile(r"facebook|instagram|tiktok|youtube|twitter|reddit|pinterest|linkedin|whatsapp|telegram|^x$", re.I)
URLISH = re.compile(r"https?://|www\.|tinyurl|bit\.ly|t\.co/", re.I)
INDO = re.compile(r"indonesia|bali\b|jakarta|batam|lombok|surabaya|bandung|yogya|jogja|labuan bajo|nusa |ubud|canggu|sulawesi|papua|kalimantan|sumatra|jawa\b|java\b|ditjen|imigrasi|nusantara|\bikn\b|\bkitas\b|\bkitap\b|\bitas\b|\bitap\b|rptka|\bwna\b", re.I)
OTHER = re.compile(r"korea|korsel|filipina|philippin|portugal|thailand|thai\b|malaysia|singapura|singapore|vietnam|jepang|japan|australia|amerika|inggris|\buk\b|schengen|eropa|europe|china|tiongkok|\bindia\b|dubai|\buae\b|spanyol|spain|greece|yunani|turkey|turki|canada|kanada|mexico|brazil|new zealand|selandia", re.I)
TRUSTED_EN = re.compile(r"antara|jakarta (post|globe)|bali (times|sun)|indo bali|coconuts|tempo|kompas|detik|voi\b|imigrasi|kemenkumham|kemenko|cnbc indonesia|the bali|bisnis", re.I)


OUTBOUND = re.compile(r"turis (indonesia|ri)\b|wisatawan (indonesia|ri)\b|warga (indonesia|ri)\b|korsel|indonesian (tourists?|travell?ers|citizens|passport)|bagi (warga|turis|wisatawan) indonesia|paspor indonesia", re.I)


def usable(it):
    """Penyaring tambahan untuk tampilan: judul bersih, sumber bukan media sosial, topik terkait Indonesia."""
    t, s, lang = it.get("t", ""), it.get("s", ""), it.get("l", "id")
    if len(t) < 25 or URLISH.search(t) or SOCIAL.search(s or ""):
        return False
    if not relevant(t) or OUTBOUND.search(t):
        return False
    indo = bool(INDO.search(t))
    if OTHER.search(t) and not indo:
        return False
    if lang == "en" and not (indo or TRUSTED_EN.search(s or "")):
        return False
    return True


def classify(title):
    t = title.lower()
    return [k for k, v in TOPICS.items() if re.search(v[3], t, re.I)]


def relevant(title):
    if BAD.search(title):
        return False
    if not MUST.search(title):
        return False
    tp = classify(title)
    if not tp:
        return False
    if tp == ["imigrasi"] and not FOREIGN.search(title):
        return False
    return True


def load():
    try:
        with open(NEWS_FILE, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {"updated": None, "items": []}


def save(data):
    os.makedirs(os.path.dirname(NEWS_FILE), exist_ok=True)
    with open(NEWS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
