# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow>=11"]
# ///
"""v1.K — compose imagemill backgrounds into gallery pictures, then a contact sheet.

Reads a phase CSV (one per vN.X) in imagemill's lamill.pics project, takes each row's textless
print PNG from imagemill's out/, typesets the words with compose_picture.py, and
runs check_art.py on the background. Writes a contact sheet (JPEG) of the
composed pictures, each also shown as a small circle (how a DP is seen).

  uv run scripts/compose_phase.py <csv> [--only slug,slug] [--sheet out.jpg]
"""
import argparse
import csv
import importlib.util
import sys
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent


def load(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)  # type: ignore[union-attr]
    return mod


def rows(csv_path: Path, only: set[str] | None):
    with csv_path.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            stem = r["filename"].removesuffix(".webp")
            if only is None or stem in only:
                yield stem, r


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--only")
    ap.add_argument("--sheet")
    a = ap.parse_args()
    csv_path = Path(a.csv)
    out_dir = csv_path.parent / "out"
    compose, check_art = load("compose_picture"), load("check_art")
    only = set(a.only.split(",")) if a.only else None
    done: list[Path] = []
    for stem, r in rows(csv_path, only):
        png = out_dir / f"{stem}.png"
        if not png.exists():
            print(f"↷ {stem}: no background yet", flush=True); continue
        category = r["page_url"].split("lamill.pics/", 1)[1].rstrip("/").rsplit("/", 1)[0]
        ok, why = check_art.check(png)
        print(f"{'✓' if ok else '✗'} art check {stem}: {why}", flush=True)
        compose.compose({"art_src": str(png), "art_key": stem, "category": category, "slug": stem,
                         "text": r["overlay_text"].replace(" / ", "\n"), "subtitle": r["subtitle"] or None,
                         "tone": r["tone"], "placement": r.get("placement") or None})
        done.append(ROOT / "public" / "images" / category / f"{stem}.webp")
    if a.sheet and done:
        tile, circle, pad = 540, 160, 16
        sheet = Image.new("RGB", (len(done) * (tile + pad) + pad, tile + circle + 3 * pad), "white")
        for i, p in enumerate(done):
            im = Image.open(p).convert("RGB")
            x = pad + i * (tile + pad)
            sheet.paste(im.resize((tile, tile), Image.LANCZOS), (x, pad))
            small = im.resize((circle, circle), Image.LANCZOS)
            mask = Image.new("L", (circle, circle), 0); ImageDraw.Draw(mask).ellipse((0, 0, circle, circle), fill=255)
            sheet.paste(small, (x + (tile - circle) // 2, tile + 2 * pad), mask)
        sheet.save(a.sheet, quality=88)
        print(f"✓ sheet {a.sheet}", flush=True)


if __name__ == "__main__":
    sys.exit(main())
