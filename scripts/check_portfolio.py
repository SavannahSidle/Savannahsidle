"""Check the generated professional portfolio pages and their local resources."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else "_site")
routes = [
    "/", "/projects/", "/projects/archive/", "/research/", "/cv/", "/contact/",
    "/meet/", "/work/adaptive-trust/", "/work/privacy-language/", "/work/ez-tv/",
    "/work/bci-framework/", "/work/embodied-framework/", "/work/mica-digital/",
]

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.h1 = 0
        self.main = 0
        self.refs = []
        self.errors = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "h1":
            self.h1 += 1
        if tag == "main":
            self.main += 1
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "img" and "alt" not in a:
            self.errors.append("Image missing alt attribute")
        key = "href" if tag in ("a", "link") else "src" if tag == "img" else None
        if key and a.get(key):
            self.refs.append(a[key])

errors = []
for route in routes:
    path = root / route.lstrip("/") / "index.html"
    if not path.is_file():
        errors.append(f"{route}: missing page")
        continue
    page = Page()
    page.feed(path.read_text())
    if page.h1 != 1 or page.main != 1:
        errors.append(f"{route}: expected one h1 and one main, got {page.h1} and {page.main}")
    errors.extend(f"{route}: {e}" for e in page.errors)
    for ref in page.refs:
        url = urlsplit(ref)
        if url.scheme or url.netloc:
            continue
        if not url.path:
            if url.fragment and unquote(url.fragment) not in page.ids:
                errors.append(f"{route}: missing fragment {ref}")
            continue
        target = root / unquote(url.path.lstrip("/"))
        if target.is_dir():
            target = target / "index.html"
        if not target.is_file():
            errors.append(f"{route}: missing {ref}")
if errors:
    print("\n".join(errors))
    raise SystemExit(1)
print(f"Validated {len(routes)} portfolio routes and local resources.")
