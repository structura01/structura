#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
STRUCTURA — language builder (zero dependencies):

    python3 tools/build_i18n.py            # writes docs/
    python3 tools/build_i18n.py --check    # fails if docs/ is out of date

* index.html and about.html (English) are the source. The German and French pages are GENERATED from
  them with the translations in i18n/de.json and i18n/fr.json: never edit *-de.html / *-fr.html by hand.
  The Portuguese pages are still written by hand.
* In all four languages it writes the shared parts: language menu, footer list, hreflang links and the
  ?v=<hash> of every CSS / JS file.
* An English text with no entry in the JSON stays in English. --missing lists them (names, commands and
  code are expected there; a new sentence means a translation is pending).
"""
import hashlib
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
SITE = "https://structura01.github.io/structura/"

# alphabetical order, by code and by native name
LANGS = {
    "de": {"tag": "de", "loc": "de_DE", "name": "Deutsch", "flag": "🇩🇪", "version": "Deutsche Version", "here": "Deutsch – du bist hier!", "label": "Sprache",
           "sug": "Diese Seite gibt es auch auf Deutsch.", "go": "Auf Deutsch lesen", "no": "Schließen"},
    "en": {"tag": "en", "loc": "en_US", "name": "English", "flag": "🇺🇸", "version": "English version", "here": "English — you are here!", "label": "Language",
           "sug": "This page is also available in English.", "go": "Read in English", "no": "Close"},
    "fr": {"tag": "fr", "loc": "fr_FR", "name": "Français", "flag": "🇫🇷", "version": "Version française", "here": "Français — vous êtes ici\u00a0!", "label": "Langue",
           "sug": "Cette page existe aussi en français.", "go": "Lire en français", "no": "Fermer"},
    "pt": {"tag": "pt-BR", "loc": "pt_BR", "name": "Português", "flag": "🇧🇷", "version": "Versão em Português", "here": "Português — você está aqui!", "label": "Idioma",
           "sug": "Esta página também existe em português.", "go": "Ler em português", "no": "Fechar"},
}
GENERATED = ("de", "fr")
PAGES = ("index", "about")


def fname(page, lang):
    return page + ("" if lang == "en" else "-" + lang) + ".html"


def url(page, lang):
    return SITE + ("" if (page, lang) == ("index", "en") else fname(page, lang))


# ---------------------------------------------------------------- shared parts
def menu(page, cur):
    """Language button: a <details> menu, so it also works without JavaScript."""
    items = "".join(
        f'<li><a href="{fname(page, c)}" hreflang="{l["tag"]}" lang="{l["tag"]}" data-sug="{l["sug"]}" data-go="{l["go"]}" data-no="{l["no"]}"'
        + (' aria-current="true"' if c == cur else "") + f'><b>{c.upper()}</b><span>{l["name"]}</span></a></li>' for c, l in LANGS.items())
    lab = LANGS[cur]["label"]
    return (f'<details class="lang" id="langMenu"><summary title="{lab}"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/>'
            f'<path d="M3 12h18M12 3c5 5 5 13 0 18M12 3c-5 5-5 13 0 18"/></svg><span class="sr">{lab}: {LANGS[cur]["name"]}</span>'
            f'<b aria-hidden="true">{cur.upper()}</b><i aria-hidden="true"></i></summary><ul>{items}</ul></details>')


def sub1(pattern, repl, doc, what):
    doc, n = re.subn(pattern, lambda m: repl, doc, count=1, flags=re.S)
    if not n:
        raise SystemExit(f"✗ {what} not found")
    return doc


def shared(doc, page, lang):
    l = LANGS[lang]
    alts = "".join(f'<link rel="alternate" hreflang="{x["tag"]}" href="{url(page, c)}">\n' for c, x in LANGS.items())
    alts += f'<link rel="alternate" hreflang="x-default" href="{url(page, "en")}">\n'
    foot = "".join(f'<li><span aria-current="page">{x["flag"]} {x["here"]}</span></li>' if c == lang else
                   f'<li><a href="{fname(page, c)}" hreflang="{x["tag"]}" lang="{x["tag"]}">{x["flag"]} {x["version"]}</a></li>' for c, x in LANGS.items())
    doc = sub1(r'<html lang="[^"]*"', f'<html lang="{l["tag"]}"', doc, "html lang")
    doc = sub1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url(page, lang)}">', doc, "canonical")
    doc = sub1(r'(?:<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n)+', alts, doc, "hreflang links")
    doc = sub1(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url(page, lang)}">', doc, "og:url")
    doc = sub1(r'<meta property="og:locale" content="[^"]*">', f'<meta property="og:locale" content="{l["loc"]}">', doc, "og:locale")
    doc = sub1(r'"inLanguage": \[[^\]]*\]', '"inLanguage": ' + json.dumps([x["tag"] for x in LANGS.values()]), doc, "inLanguage")
    doc = sub1(r'<details class="lang".*?</details>|<a class="lang".*?</a>', menu(page, lang), doc, "language menu")
    doc = sub1(r'<ul class="foot-lang">.*?</ul>', f'<ul class="foot-lang">{foot}</ul>', doc, "footer languages")

    def ver(m):
        with open(os.path.join(DOCS, m[1]), "rb") as f:
            return f"{m[1]}?v={hashlib.sha256(f.read()).hexdigest()[:10]}"
    return re.sub(r'(assets/(?:css|js)/[\w.-]+)\?v=[0-9a-f]+', ver, doc)


# ---------------------------------------------------------------- translation
INLINE = re.compile(r'</?(?:strong|em|code|b)>|<a href="[^"]*"(?: target="_blank" rel="noopener noreferrer")?>|</a>')
TOKEN = re.compile(r'(<!--.*?-->|<script\b.*?</script>|<[^>]+>)', re.S)
ATTR = re.compile(r'(\s(?:title|alt|aria-label|content|data-t|data-ok)=")([^"]*)(")')
DATA = re.compile(r'(\sdata-(?:lines|phrases|cmds)=")([^"]*)(")')
NOT_TEXT = re.compile(r'http-equiv|name="(?:viewport|referrer|color-scheme|theme-color|author)"|twitter:card"|og:(?:type|url|image|locale|site_name)')


def has_text(t):
    return re.search(r"[A-Za-zÀ-ÿ]{2}", html.unescape(re.sub(r"<[^>]+>", "", t)))


def translate(doc, fn):
    """Apply fn to every text unit (a run of text and attribute-less inline tags) and text attribute."""
    out, buf = [], []

    def flush():
        s = "".join(buf)
        buf.clear()
        if s:
            a, body, z = re.match(r"^(\s*)(.*?)(\s*)$", s, re.S).groups()
            out.append(a + (fn(body) if has_text(body) else body) + z)

    def deep(x):
        if isinstance(x, list):
            return [deep(y) for y in x]
        return html.unescape(fn(html.escape(x))) if isinstance(x, str) and has_text(x) else x

    for t in TOKEN.split(doc):
        if not t:
            continue
        if not t.startswith("<") or INLINE.fullmatch(t):
            buf.append(t)
            continue
        flush()
        if not t.startswith(("<script", "<!--")):
            if not NOT_TEXT.search(t):
                t = ATTR.sub(lambda m: m[1] + (fn(m[2]) if has_text(m[2]) and not m[2].startswith("http") else m[2]) + m[3], t)
            t = DATA.sub(lambda m: m[1] + html.escape(json.dumps(deep(json.loads(html.unescape(m[2]))), ensure_ascii=False)) + m[3], t)
        out.append(t)
    flush()
    return "".join(out)


def localize_links(doc, lang):
    for p in PAGES:
        doc = re.sub(rf'href="{p}\.html(?=["#])', f'href="{fname(p, lang)}', doc)
    # the hub (gerivan.me) has the same languages: open it in the reader's one
    return re.sub(r'href="https://gerivan\.me/(?=["#])', f'href="https://gerivan.me/index-{lang}.html', doc)


def build():
    files, missing = {}, {}
    for page in PAGES:
        for lang in LANGS:
            src = fname(page, "en" if lang in GENERATED else lang)
            with open(os.path.join(DOCS, src), encoding="utf-8") as f:
                doc = f.read()
            if lang in GENERATED:
                with open(os.path.join(ROOT, "i18n", lang + ".json"), encoding="utf-8") as f:
                    words = json.load(f)
                miss = missing.setdefault(lang, [])

                def fn(x):
                    if x not in words and x not in miss:
                        miss.append(x)
                    return words.get(x, x)
                doc = localize_links(translate(doc, fn), lang)
                doc = doc.replace("<head>\n", f"<head>\n<!-- generated by tools/build_i18n.py from {src} + i18n/{lang}.json: do not edit by hand -->\n", 1)
            files[fname(page, lang)] = shared(doc, page, lang)
    return files, missing


def main():
    files, missing = build()
    if "--missing" in sys.argv:
        for lang, xs in missing.items():
            print(f"— {lang}: {len(xs)} texts kept in English")
            print("\n".join("   " + x.replace("\n", "⏎")[:140] for x in xs))
        return 0
    stale = []
    for name, text in files.items():
        path = os.path.join(DOCS, name)
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if old == text:
            continue
        stale.append(name)
        if "--check" not in sys.argv:
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
    if "--check" in sys.argv:
        print("✗ out of date: " + ", ".join(stale) if stale else "✓ docs/ matches the sources in every language")
        return 1 if stale else 0
    print("✓ written: " + (", ".join(stale) or "nothing to change"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
