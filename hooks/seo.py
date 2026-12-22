import os
import re

LANGS = ["en", "pl", "de"]
DEFAULT = "en"


def _base_src(src_path):
    return re.sub(r"\.(pl|de)\.md$", ".md", src_path)


def _variant(base, lang):
    return base if lang == DEFAULT else base[:-3] + f".{lang}.md"


def _strip_lang(url):
    parts = url.split("/", 1)
    if parts[0] in LANGS[1:]:
        return parts[1] if len(parts) > 1 else ""
    return url


def _description(markdown):
    text = re.sub(r"^---.*?---", "", markdown, flags=re.S)
    for block in re.split(r"\n\s*\n", text):
        block = block.strip()
        if not block or block.startswith(("#", "!!!", "???", "|", "```", "<", "![", "-", "*", "1.", ">")):
            continue
        plain = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", block)
        plain = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", plain)
        plain = re.sub(r"[`*_]", "", plain)
        plain = re.sub(r"\s+", " ", plain).strip()
        if len(plain) < 60:
            continue
        if len(plain) <= 155:
            return plain
        cut = plain[:155]
        end = max(cut.rfind(". "), cut.rfind("! "), cut.rfind("? "))
        return cut[: end + 1] if end > 80 else cut[: cut.rfind(" ")].rstrip(",;:") + "."
    return None


def on_page_markdown(markdown, page, config, files, **kwargs):
    if not page.meta.get("description"):
        generated = _description(markdown)
        if generated:
            page.meta["description"] = generated
    return markdown


def on_page_context(context, page, config, nav, **kwargs):
    docs_dir = config["docs_dir"]
    site_url = config["site_url"].rstrip("/") + "/"
    base = _base_src(page.file.src_path)
    path = _strip_lang(page.url)
    current = context.get("i18n_page_locale", DEFAULT)
    file_locale = context.get("i18n_file_locale", DEFAULT)
    page.meta["i18n_fallback"] = file_locale != current
    alternates = {}
    for lang in LANGS:
        if os.path.exists(os.path.join(docs_dir, _variant(base, lang))):
            alternates[lang] = site_url + ("" if lang == DEFAULT else f"{lang}/") + path
    page.meta["i18n_alternates"] = alternates if len(alternates) > 1 else {}
    return context
