"""
Version en aleman (de/) de las paginas principales.

Toma cada pagina inglesa YA terminada (despues de build.py + enhance.py), traduce sus textos con
i18n_de.py, ajusta rutas, idioma y enlaces, y la guarda en de/. Lo llama build.py al final.
Los articulos que no estan en DE_PAGES no tienen version alemana: desde de/ enlazan a la version inglesa.

Si un texto ingles no tiene traduccion, sale en ingles y se avisa en la consola.
"""
import json
import re
from pathlib import Path

from build import DE_PAGES, SITE_URL, url
from i18n_de import DE

ROOT = Path(__file__).parent
OUT = ROOT / "de"

COOKIES = {"t": "Cookies", "p": "Wir nutzen Analyse-Cookies, um zu sehen, welche Seiten Gästen bei der Wahl eines Hauses helfen. Nur wenn du zustimmst.",
           "ok": "Akzeptieren", "no": "Ablehnen", "set": "Cookie-Einstellungen"}

PATH_RE = re.compile(r"^[\w./%-]+\.(html|jpe?g|png|svg|webp|js|css|ico|webmanifest|xml|txt)([?#].*)?$")
SKIP_UNTRANSLATED = {"Lajares Houses", "Mali House", "Dudi House", "Lajares", "Houses", "EN", "ES", "DE", "B", "Borja", "Name",
                     "Instagram", "@lajareshouses", "lajaresvillarental@gmail.com", "C. la Costilla, 35650 Lajares", "Calderón Hondo",
                     "El Cotillo", "Majanicho", "Smart TV", "Mali House, Lajares", "Dudi House, Lajares", "· Dudi House", "Mali House ·",
                     "Dudi House ·", "Lajares, Fuerteventura", "Mali House &amp; Dudi House · C. la Costilla · Lajares"}


def fix_path(v):
    """relative link from de/: other German pages stay, everything else goes up one level"""
    if v.startswith(("http", "#", "/", "mailto:", "tel:", "data:", "javascript:", "../")):
        return v
    if not (PATH_RE.match(v) or v.startswith(("img/", "assets/", "data/", "icons/", "es/"))):
        return v
    page = re.split(r"[?#]", v)[0]
    return v if page in DE_PAGES else "../" + v


EN2DE = {url("en", p): url("de", p) for p in DE_PAGES}


def translate(s, missing):
    def text(m):
        raw = m.group(1); core = raw.strip()
        if not core or not re.search(r"[A-Za-z]", core):
            return m.group(0)
        if core in DE:
            lead = raw[: len(raw) - len(raw.lstrip())]; trail = raw[len(raw.rstrip()):]
            return ">" + lead + DE[core] + trail + "<"
        missing.add(core)
        return m.group(0)
    # text between tags (scripts/styles are left alone: they never match a whole dictionary entry)
    s = re.sub(r">([^<>]+)<", text, s)

    def attr(m):
        v = m.group(2)
        return f'{m.group(1)}="{DE[v]}"' if v in DE else m.group(0)
    s = re.sub(r'\b(alt|aria-label|title|placeholder|content)="([^"]*)"', attr, s)

    def ld(m):
        block = m.group(1)
        block = re.sub(r'("(?:name|description|text|headline)": ")((?:[^"\\]|\\.)*)(")',
                       lambda k: k.group(1) + json.dumps(DE[k.group(2)], ensure_ascii=False)[1:-1] + k.group(3) if k.group(2) in DE else k.group(0), block)
        # links to the German pages point at /de/ (the business @id stays shared)
        def link(k):
            base, frag = (k.group(2).split("#", 1) + [""])[:2]
            if frag == "business" or base not in EN2DE:
                return k.group(0)
            return k.group(1) + EN2DE[base] + ("#" + frag if frag else "") + '"'
        block = re.sub(r'("(?:url|@id|item)": ")([^"]*)"', link, block)
        return '<script type="application/ld+json">' + block + "</script>"
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, s, flags=re.S)


def convert(page, missing):
    s = (ROOT / page).read_text(encoding="utf-8")
    s = re.sub(r'(<html\b[^>]*?\blang=")en(")', r'\1de\2', s, count=1)
    s = s.replace('"inLanguage": "en"', '"inLanguage": "de"')
    # canonical, og:url, locale
    en_url = url("en", page)
    s = s.replace(f'<link rel="canonical" href="{en_url}">', f'<link rel="canonical" href="{url("de", page)}">', 1)
    s = s.replace(f'<meta property="og:url" content="{en_url}">', f'<meta property="og:url" content="{url("de", page)}">', 1)
    s = s.replace('<meta property="og:locale" content="en_GB">', '<meta property="og:locale" content="de_DE">', 1)
    s = s.replace('<meta property="og:locale:alternate" content="es_ES">',
                  '<meta property="og:locale:alternate" content="en_GB">\n<meta property="og:locale:alternate" content="es_ES">', 1)
    # cookie banner texts
    s = re.sub(r"window\.LH_TXT=\{[^}]*\}", "window.LH_TXT=" + json.dumps(COOKIES, ensure_ascii=False), s, count=1)
    # relative paths
    s = re.sub(r'\b(href|src|poster|data-[a-z-]+)="([^"]*)"', lambda m: f'{m.group(1)}="{fix_path(m.group(2))}"', s)
    s = re.sub(r'\b(srcset|data-srcset)="([^"]*)"',
               lambda m: m.group(1) + '="' + ", ".join(" ".join([fix_path(p.split()[0])] + p.split()[1:]) for p in m.group(2).split(",") if p.strip()) + '"', s)
    s = re.sub(r"url\((['\"]?)(img/|assets/)", r"url(\1../\2", s)
    # language switcher: EN / ES / DE with DE active
    s = re.sub(r'<a href="[^"]*" hreflang="en" class="[^"]*">EN</a>', f'<a href="../{page}" hreflang="en" class="">EN</a>', s)
    s = re.sub(r'<a href="[^"]*" hreflang="de" class="[^"]*">DE</a>', '<a href="#" hreflang="de" class="is-active">DE</a>', s)
    return translate(s, missing)


def run():
    OUT.mkdir(exist_ok=True)
    missing = set()
    for page in DE_PAGES:
        (OUT / page).write_text(convert(page, missing), encoding="utf-8")
        print("  ", f"de/{page}")
    left = sorted(m for m in missing - SKIP_UNTRANSLATED if len(m) > 2)
    if left:
        print(f"   ! {len(left)} textos sin traducir en de/ (salen en ingles):")
        for m in left[:40]:
            print("     -", m[:110])


if __name__ == "__main__":
    run()
