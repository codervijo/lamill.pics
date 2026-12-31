"""v1.L — image-visibility audit of the built site (dist/).

Run after a build:  uv run scripts/audit_images.py [--json out.json]

For every gallery page (category / language page) and picture page in gallery.json it checks
the raw HTML (no JavaScript) for what Google Images needs, and prints one line per check with
pass / fail counts. Exit code 1 if any check fails.
"""
import json
import pathlib
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
SITE = "https://lamill.pics"
NS = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "i": "http://www.google.com/schemas/sitemap-image/1.1"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.imgs, self.links, self.canonical, self.robots, self.jsonld = [], [], None, "", []
        self.bg_urls, self._ld = [], None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "img":
            self.imgs.append(a)
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        elif tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href")
        elif tag == "meta" and a.get("name") == "robots":
            self.robots = a.get("content", "")
        elif tag == "script" and a.get("type") == "application/ld+json":
            self._ld = ""
        style = a.get("style") or ""
        self.bg_urls += re.findall(r"url\(['\"]?(/images/[^'\")]+)", style)

    def handle_data(self, data):
        if self._ld is not None:
            self._ld += data

    def handle_endtag(self, tag):
        if tag == "script" and self._ld is not None:
            try:
                self.jsonld.append(json.loads(self._ld))
            except json.JSONDecodeError:
                self.jsonld.append({"_invalid": True})
            self._ld = None


def parse(url_path: str) -> Page | None:
    f = DIST / url_path.strip("/") / "index.html" if url_path.strip("/") else DIST / "index.html"
    if not f.exists():
        return None
    p = Page()
    p.feed(f.read_text())
    return p


def walk_ld(node):
    if isinstance(node, dict):
        yield node
        for v in node.values():
            yield from walk_ld(v)
    elif isinstance(node, list):
        for v in node:
            yield from walk_ld(v)


def main() -> int:
    g = json.load(open(ROOT / "src/data/gallery.json"))
    pics = [p for p in g["pictures"] if p.get("slug")]
    # Pages that exist in the build: categories, their language pages, picture pages.
    galleries = sorted({str(f.parent.relative_to(DIST)) for f in DIST.rglob("index.html")} - {"."} - {f"{p['category']}/{p['slug']}" for p in pics})
    galleries = [x for x in galleries if not x.startswith("render")]
    picture_pages = sorted({f"{p['category']}/{p['slug']}" for p in pics if p.get("id") == p.get("slug") or True})
    picture_pages = [x for x in picture_pages if (DIST / x / "index.html").exists()]

    sm = ET.parse(DIST / "sitemap-0.xml").getroot()
    sm_locs, sm_images = set(), defaultdict(set)
    for u in sm.findall("s:url", NS):
        loc = u.find("s:loc", NS).text
        sm_locs.add(loc)
        for im in u.findall("i:image/i:loc", NS):
            sm_images[loc].add(im.text)
    all_sm_images = set().union(*sm_images.values()) if sm_images else set()

    fails = defaultdict(list)
    counts = Counter()
    alt_seen = defaultdict(set)   # alt text → image srcs it describes
    shown = defaultdict(set)      # gallery image src → pages that show it
    inbound = Counter()
    pages = {x: parse("/" + x + "/") for x in galleries + picture_pages}
    pages[""] = parse("/")

    for path, pg in pages.items():
        if pg is None:
            continue
        url = f"{SITE}/{path}/" if path else f"{SITE}/"
        for h in pg.links:
            h = h.split("#")[0]
            if h.startswith("/") and "?" not in h:
                inbound[h.strip("/")] += 1
        if "noindex" in pg.robots:
            fails["noindex"].append(path)
        counts["pages"] += 1
        # English language pages canonicalise to their category by design (catalog.ts ownCanonical,
        # operator decision 2026-11-07) and stay out of the sitemap.
        english = path.endswith("/english")
        expected = f"{SITE}/{path.removesuffix('/english')}/" if english else url
        if pg.canonical != expected:
            fails["self-canonical"].append(f"{path} → {pg.canonical}")
        if english and url in sm_locs:
            fails["self-canonical"].append(f"{path} is canonicalised but listed in the sitemap")
        for u in pg.bg_urls:
            fails["css-background gallery image"].append(f"{path}: {u}")
        for im in pg.imgs:
            src = im.get("src") or ""
            if "/images/" not in src:
                continue
            counts["gallery <img>"] += 1
            shown[src.split("?")[0]].add(path)
            alt = (im.get("alt") or "").strip()
            if not alt:
                fails["alt missing"].append(f"{path}: {src}")
            elif len(alt) < 15:
                fails["alt too short (<15 chars)"].append(f"{path}: {alt!r}")
            else:
                alt_seen[alt].add(src.rsplit("/", 1)[-1].rsplit(".", 1)[0].removesuffix("-thumb"))
            if not (im.get("width") and im.get("height")):
                fails["width/height missing"].append(f"{path}: {src}")
            name = src.rsplit("/", 1)[-1]
            if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+){2,}(\.thumb)?\.(webp|jpg)", name.replace("-thumb.", ".thumb.")):
                fails["non-descriptive file name"].append(f"{path}: {name}")
        if path in picture_pages:
            ld = [n for n in walk_ld(pg.jsonld) if n.get("@type") == "ImageObject"]
            if not ld:
                fails["ImageObject JSON-LD missing"].append(path)
            else:
                for k in ("license", "creditText", "acquireLicensePage", "contentUrl"):
                    if not any(n.get(k) for n in ld):
                        fails[f"ImageObject.{k} missing"].append(path)
            if url not in sm_locs:
                fails["picture page not in sitemap"].append(path)

    for alt, slugs in alt_seen.items():
        if len(slugs) > 1:
            fails["alt shared by different pictures"].append(f"{alt!r}: {sorted(slugs)}")

    for path in picture_pages:
        gallery = path.rsplit("/", 1)[0]
        gp = pages.get(gallery)
        if gp is None or not any(h.split("?")[0].split("#")[0].strip("/") == path for h in gp.links):
            fails["picture page not linked from its gallery"].append(path)

    abs_shown = {f"{SITE}{s}" if s.startswith("/") else s for s in shown}
    for s in sorted(abs_shown - all_sm_images):
        if "-thumb" in s or "/thumbs/" in s:
            continue
        fails["shown image not in image sitemap"].append(s)
    for s in sorted(all_sm_images - abs_shown):
        fails["sitemap image not shown on any page"].append(s)

    # ?lang= : any crawlable link with ?lang= competes with the main page
    lang_links = Counter()
    for path, pg in pages.items():
        if pg:
            for h in pg.links:
                if "lang=" in h:
                    lang_links[h] += 1
    for h, n in lang_links.items():
        fails["crawlable ?lang= link"].append(f"{h} ×{n}")

    # robots.txt + headers
    robots = (DIST / "robots.txt").read_text()
    if re.search(r"(?im)^disallow:\s*/(images|_astro)?", robots) and not re.search(r"(?im)^disallow:\s*$", robots):
        fails["robots.txt blocks images"].append(robots.strip())
    headers = (DIST / "_headers").read_text()
    if re.search(r"(?i)x-robots-tag", headers):
        fails["X-Robots-Tag header"].append("dist/_headers")

    total_checks = [
        "noindex", "self-canonical", "css-background gallery image", "alt missing", "alt too short (<15 chars)",
        "alt shared by different pictures", "width/height missing", "non-descriptive file name",
        "ImageObject JSON-LD missing", "ImageObject.license missing", "ImageObject.creditText missing",
        "ImageObject.acquireLicensePage missing", "ImageObject.contentUrl missing", "picture page not in sitemap",
        "picture page not linked from its gallery", "shown image not in image sitemap",
        "sitemap image not shown on any page", "crawlable ?lang= link", "robots.txt blocks images", "X-Robots-Tag header",
    ]
    print(f"pages: {len(galleries)} gallery + {len(picture_pages)} picture + home · gallery <img> tags: {counts['gallery <img>']} · "
          f"sitemap: {len(sm_locs)} URLs, {len(all_sm_images)} images", flush=True)
    for k in total_checks:
        n = len(fails.get(k, []))
        print(f"{'✓' if n == 0 else '✗'} {k}: {n}", flush=True)
        for line in fails.get(k, [])[:5]:
            print(f"    {line}")
    if "--json" in sys.argv:
        out = sys.argv[sys.argv.index("--json") + 1]
        json.dump({k: v for k, v in fails.items()}, open(out, "w"), indent=1, ensure_ascii=False)
    return 1 if any(fails.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
