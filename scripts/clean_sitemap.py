import pathlib
import re
import sys

site = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "site")
sitemap = site / "sitemap.xml"
xml = sitemap.read_text(encoding="utf-8")
root = None
m = re.search(r"<loc>(https?://[^/]+/)", xml)
if m:
    root = m.group(1)


def local_path(url):
    rel = url[len(root):] if root and url.startswith(root) else url
    return site / rel / "index.html" if not rel.endswith(".html") else site / rel


def indexable(url):
    p = local_path(url)
    if not p.exists():
        return False
    return 'name="robots" content="noindex' not in p.read_text(encoding="utf-8", errors="ignore")


cache = {}


def ok(url):
    if url not in cache:
        cache[url] = indexable(url)
    return cache[url]


out = []
removed = 0
for block in re.findall(r"<url>.*?</url>", xml, flags=re.S):
    loc = re.search(r"<loc>(.*?)</loc>", block).group(1)
    if not ok(loc):
        removed += 1
        continue
    block = re.sub(r'\s*<xhtml:link rel="alternate" hreflang="[^"]+" href="([^"]+)"\s*/>', lambda a: a.group(0) if ok(a.group(1)) else "", block)
    out.append(block)

head = xml.split("<url>", 1)[0]
sitemap.write_text(head + "\n".join(out) + "\n</urlset>\n", encoding="utf-8")
gz = site / "sitemap.xml.gz"
if gz.exists():
    gz.unlink()
print(f"sitemap: kept {len(out)}, removed {removed}")
