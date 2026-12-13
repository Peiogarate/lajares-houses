"""WebP copies of every photo, and the built pages point at them (13 dic 2026).
JPGs stay: social previews (og:image / twitter:image) and Google's structured data keep using them.
Runs at the end of `python build.py`; on its own: python webp.py
"""
import pathlib, re
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent
Q = 78
JPG = re.compile(r'((?:\.\./)?img/[^"\'()\s,]+?)\.jpg')
KEEP = re.compile(r'<script type="application/ld\+json">.*?</script>|<meta [^>]*(?:og:image|twitter:image)[^>]*>', re.S)


def convert():
    n = 0
    for j in ROOT.glob("img/**/*.jpg"):
        w = j.with_suffix(".webp")
        if not w.exists() or w.stat().st_mtime < j.stat().st_mtime:
            Image.open(j).save(w, "WEBP", quality=Q, method=6); n += 1
    return n


def rewrite(s):
    out, last = [], 0
    for m in KEEP.finditer(s):                      # leave social previews and JSON-LD on JPG
        out.append(JPG.sub(lambda k: k.group(1) + ".webp" if (ROOT / (k.group(1).lstrip("./") + ".webp")).exists() else k.group(0), s[last:m.start()]))
        out.append(m.group(0)); last = m.end()
    out.append(JPG.sub(lambda k: k.group(1) + ".webp" if (ROOT / (k.group(1).lstrip("./") + ".webp")).exists() else k.group(0), s[last:]))
    return "".join(out)


def run():
    n = convert()
    pages = [p for p in list(ROOT.glob("*.html")) + list(ROOT.glob("es/*.html")) + list(ROOT.glob("de/*.html"))]
    for p in pages:
        s = p.read_text(encoding="utf-8"); t = rewrite(s)
        if t != s: p.write_text(t, encoding="utf-8")
    print(f"webp: {n} new, {len(pages)} pages")


if __name__ == "__main__":
    run()
