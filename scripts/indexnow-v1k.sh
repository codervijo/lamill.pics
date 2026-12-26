#!/usr/bin/env bash
# v1.K — IndexNow ping for the 92 new and updated URLs. Run ONLY after the operator
# confirms the push is live (every URL returns 200 on https://lamill.pics).
set -euo pipefail
cd "$(dirname "$0")/.."
KEY=347d005f7a7c1a7f79f6da087c20346d
URLS=$(uv run --no-project python -I - <<'PY'
import json
g = json.load(open("src/data/gallery.json"))
new = {"dp/sad", "dp/alone", "sankranti-images", "pongal-images"}
batch = [p for p in g["pictures"] if p["id"] == p["slug"] and p.get("caption")]
urls = [f"https://lamill.pics/{c}/" for c in sorted(new)] + ["https://lamill.pics/sankranti-images/marathi/", "https://lamill.pics/good-night-images/", "https://lamill.pics/dp/attitude/"]
urls += [f"https://lamill.pics/{p['category']}/{p['slug']}/" for p in batch]
print(json.dumps(urls))
PY
)
n=$(echo "$URLS" | uv run --no-project python -I -c 'import json,sys; print(len(json.load(sys.stdin)))')
for u in https://lamill.pics/sankranti-images/ https://lamill.pics/pongal-images/; do
  code=$(curl -s -o /dev/null -w '%{http_code}' "$u"); [ "$code" = 200 ] || { echo "✗ $u returns $code — push not live yet"; exit 1; }
done
code=$(curl -s -o /dev/null -w '%{http_code}' -H 'Content-Type: application/json; charset=utf-8' \
  -d "{\"host\":\"lamill.pics\",\"key\":\"$KEY\",\"keyLocation\":\"https://lamill.pics/$KEY.txt\",\"urlList\":$URLS}" \
  https://api.indexnow.org/indexnow)
case "$code" in 200|202) echo "✓ IndexNow accepted $n URLs ($code)";; *) echo "✗ IndexNow returned $code"; exit 1;; esac
