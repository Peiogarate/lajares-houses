"""
Capa de diseño (tema). Se ejecuta al final de build.py.
No cambia textos, títulos, enlaces ni datos estructurados: solo
  1) cambia las fuentes de Google por las del tema (assets/theme/fonts.txt)
  2) añade assets/theme/theme.css después de todas las demás hojas de estilo.
Así el SEO (H1, H2, schema, alt, hreflang, canonical) queda exactamente igual.
"""
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).parent
THEME = ROOT / "assets" / "theme"
SKIP = {"templates", "_ideas", "_boceto", ".claude", ".git", ".github", "node_modules"}
OLD_FONTS = re.compile(r'<link[^>]+href="https://fonts\.googleapis\.com/css2\?[^"]*"[^>]*>\s*')
STYLE = re.compile(r'href="([^"]*?)assets/style\.css')


def _pre(sel):
    """'html:root' delante de cada selector: gana a las capas antiguas (style.css, extra*.css) sin !important."""
    out = []
    for part in sel.split(","):
        p = part.strip()
        if not p:
            continue
        if p.startswith(":root") or p.startswith("from") or p.startswith("to") or p[0].isdigit():
            out.append(p)
        elif p.startswith("html"):
            out.append("html:root" + p[4:])
        else:
            out.append("html:root " + p)
    return ",".join(out)


def compile_css(src):
    """Recorre el CSS por llaves y antepone el prefijo a los selectores de reglas (no a @media/@keyframes/@font-face)."""
    out, buf, stack, i = [], "", [], 0
    while i < len(src):
        c = src[i]
        if src.startswith("/*", i):
            j = src.index("*/", i) + 2
            i = j
            continue
        if c == "{":
            head = buf.strip()
            if head.startswith("@"):
                out.append(head + "{")
                stack.append("kf" if "keyframes" in head or "font-face" in head else "at")
            elif stack and stack[-1] == "kf":
                out.append(head + "{")
                stack.append("rule")
            else:
                out.append(_pre(head) + "{")
                stack.append("rule")
            buf = ""
        elif c == "}":
            out.append(buf.strip() + "}")
            buf = ""
            stack.pop()
        else:
            buf += c
        i += 1
    return "\n".join(out)


def run():
    src = THEME / "theme.src.css"
    if not src.exists():
        return
    css = THEME / "theme.css"
    css.write_text("/* generado por theme.py a partir de theme.src.css: no editar */\n" + compile_css(src.read_text(encoding="utf-8")), encoding="utf-8")
    ver = hashlib.md5(css.read_bytes()).hexdigest()[:8]
    fonts = (THEME / "fonts.txt").read_text(encoding="utf-8").strip()
    n = 0
    for f in ROOT.rglob("*.html"):
        if SKIP & set(p.name for p in f.relative_to(ROOT).parents) or SKIP & set(f.relative_to(ROOT).parts):
            continue
        html = f.read_text(encoding="utf-8")
        if "assets/theme/theme.css" in html:
            new = re.sub(r"assets/theme/theme\.css\?v=\w+", f"assets/theme/theme.css?v={ver}", html)
            if new != html:
                f.write_text(new, encoding="utf-8"); n += 1
            continue
        m = STYLE.search(html)
        if not m:
            continue
        root = m.group(1)
        html = OLD_FONTS.sub("", html)
        tag = f'<link href="{fonts}" rel="stylesheet">\n<link rel="stylesheet" href="{root}assets/theme/theme.css?v={ver}">\n'
        html = html.replace("</head>", tag + "</head>", 1)
        f.write_text(html, encoding="utf-8")
        n += 1
    print(f"   tema aplicado a {n} páginas")


if __name__ == "__main__":
    run()
