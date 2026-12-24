import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SITE = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "site"
BASE = "https://docs.dubas.pro/"
LANGS = {"en": "", "pl": "pl/", "de": "de/"}
EXCLUDE = ("llms/", "wiki/", "misc/", "videos/")
INTRO = {
    "en": "Documentation of EspoCRM extensions developed by dubas s.c. (Warsaw, Poland): installation, configuration and reference for premium and open source extensions. Extensions are sold at https://devcrm.it/marketplace/.",
    "pl": "Dokumentacja rozszerzeń EspoCRM tworzonych przez dubas s.c. (Warszawa): instalacja, konfiguracja i opis rozszerzeń płatnych i open source. Rozszerzenia można kupić na https://devcrm.it/pl/marketplace/.",
    "de": "Dokumentation der EspoCRM-Erweiterungen von dubas s.c. (Warschau, Polen): Installation, Konfiguration und Referenz. Erweiterungen erhältlich unter https://devcrm.it/marketplace/.",
}

DEVCRM = "https://devcrm.it/"
PRICED, QUOTE, FREE = "priced", "quote", "free"
PRODUCTS = [
    ("Booking", "extensions/booking/index.md", "https://dubas.pro/product/booking-extension/", QUOTE),
    ("Cal.com Integration", "extensions/calcom.md", "cal-com", PRICED),
    ("Chat", "extensions/chat/index.md", "chat", QUOTE),
    ("DAV Integration", "extensions/dav/index.md", "dav", PRICED),
    ("GUS Integration", "extensions/gus/index.md", "gus", QUOTE),
    ("KSeF Integration", "extensions/ksef/index.md", "ksef", QUOTE),
    ("Open Banking", "extensions/open-banking/index.md", None, QUOTE),
    ("PayPal Integration", "extensions/paypal/index.md", "paypal", PRICED),
    ("QuickBooks Online Integration", "extensions/quickbooks/index.md", "quickbooks", QUOTE),
    ("Send", "extensions/send/index.md", "send", PRICED),
    ("Stripe Integration", "extensions/stripe/index.md", "stripe", PRICED),
    ("Tawk.to Integration", "extensions/tawk/index.md", "tawk", PRICED),
    ("Time Tracker", "extensions/time-tracker/index.md", "time-tracker", PRICED),
    ("VIES Integration", "extensions/vies/index.md", "vies", PRICED),
    ("WooCommerce Integration", "extensions/woocommerce/index.md", "woocommerce", PRICED),
    ("Address Field", "extensions/address.md", "address", FREE),
    ("Custom Formulas", "extensions/custom-formulas.md", "custom-formulas", FREE),
    ("Dark Theme", "extensions/themes/dark.md", "dark-theme", FREE),
    ("Google Fonts", "extensions/google-fonts.md", "google-fonts", FREE),
    ("Light Theme", "extensions/themes/light.md", "light-theme", FREE),
    ("Shipping Manager", "extensions/shipping-manager/index.md", "shipping-manager", FREE),
    ("Short URL", "extensions/short-url.md", "short-url", FREE),
    ("Template Helper", "extensions/template-helper.md", "template-helper", FREE),
    ("UUID Field", "extensions/uuid.md", "uuid-field", FREE),
]
LABELS = {
    "en": {"title": "Products", "intro": "All public EspoCRM extensions by dubas s.c. Prices and license terms are on each product page.", PRICED: "paid, price on the product page", QUOTE: "paid, price on request", FREE: "free, open source", "docs": "documentation", "shop": "product page", "ask": "contact", "contact": "https://dubas.pro/form/contact"},
    "pl": {"title": "Produkty", "intro": "Wszystkie publiczne rozszerzenia EspoCRM od dubas s.c. Ceny i warunki licencji są na stronie każdego produktu.", PRICED: "płatne, cena na stronie produktu", QUOTE: "płatne, cena do wyceny", FREE: "darmowe, open source", "docs": "dokumentacja", "shop": "strona produktu", "ask": "kontakt", "contact": "https://dubas.pro/form/contact"},
    "de": {"title": "Produkte", "intro": "Alle öffentlichen EspoCRM-Erweiterungen von dubas s.c. Preise und Lizenzbedingungen stehen auf der jeweiligen Produktseite.", PRICED: "kostenpflichtig, Preis auf der Produktseite", QUOTE: "kostenpflichtig, Preis auf Anfrage", FREE: "kostenlos, Open Source", "docs": "Dokumentation", "shop": "Produktseite", "ask": "Kontakt", "contact": "https://dubas.pro/form/contact"},
}


def shop_url(target, lang):
    if target is None:
        return None
    if target.startswith("http"):
        return target
    return DEVCRM + ("pl/" if lang == "pl" else "") + f"product/{target}/"


def products(lang):
    t = LABELS[lang]
    lines = []
    for name, rel, target, kind in PRODUCTS:
        docs = url(rel, lang) if source(rel, lang) else url(rel, "en")
        shop = shop_url(target, lang)
        link = f"[{t['shop']}]({shop})" if shop else f"[{t['ask']}]({t['contact']})"
        lines.append(f"- {name} ({t[kind]}): [{t['docs']}]({docs}), {link}")
    return f"\n## {t['title']}\n\n{t['intro']}\n\n" + "\n".join(lines) + "\n"


def source(rel, lang):
    if lang == "en":
        return DOCS / rel
    p = DOCS / rel.replace(".md", f".{lang}.md")
    return p if p.exists() else None


def url(rel, lang):
    path = re.sub(r"(index)?\.md$", "", rel)
    if not path.endswith("/") and path:
        path += "/"
    return BASE + LANGS[lang] + path


def meta(text):
    fm = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    body = text[fm.end():] if fm else text
    title = re.search(r"^#\s+(.+)$", body, re.M)
    fm_title = re.search(r"^title:\s*(.+)$", fm.group(1), re.M) if fm else None
    desc = re.search(r"^description:\s*(.+)$", fm.group(1), re.M) if fm else None
    title = title.group(1).strip() if title else (fm_title.group(1).strip().strip("'\"") if fm_title else None)
    return title, (desc.group(1).strip().strip("'\"") if desc else ""), body


def section(rel):
    parts = rel.split("/")
    if parts[0] == "extensions" and len(parts) > 2:
        return parts[1]
    return "general"


for lang in LANGS:
    entries = {}
    full = []
    for path in sorted(DOCS.rglob("*.md")):
        rel = path.relative_to(DOCS).as_posix()
        if re.search(r"\.(pl|de)\.md$", rel) or rel.startswith(EXCLUDE):
            continue
        src = source(rel, lang)
        if src is None:
            continue
        title, desc, body = meta(src.read_text(encoding="utf-8"))
        if not title:
            continue
        line = f"- [{title}]({url(rel, lang)})" + (f": {desc}" if desc else "")
        entries.setdefault(section(rel), []).append(line)
        full.append(f"# {title}\n\nSource: {url(rel, lang)}\n\n{body.strip()}\n")
    head = f"# dubas s.c. – EspoCRM Extensions Documentation\n\n> {INTRO[lang]}\n"
    groups = sorted(entries.items(), key=lambda kv: (kv[0] != "general", kv[0]))
    txt = head + products(lang) + "".join(f"\n## {name.replace('-', ' ').title()}\n\n" + "\n".join(lines) + "\n" for name, lines in groups)
    out = SITE / LANGS[lang]
    out.mkdir(parents=True, exist_ok=True)
    (out / "llms.txt").write_text(txt, encoding="utf-8")
    (out / "llms-full.txt").write_text(head + products(lang) + "\n---\n\n" + "\n---\n\n".join(full), encoding="utf-8")
    print(lang, sum(len(v) for v in entries.values()), "pages")
