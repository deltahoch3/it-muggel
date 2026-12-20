#!/usr/bin/env bash
# Baut alle drei Sprachen nach site/ (Deutsch zuerst, weil es site/ neu anlegt).
#   ./build.sh          -> nur bauen
#   ./build.sh serve    -> bauen und unter http://127.0.0.1:8000/sicher-im-netz/ anzeigen
set -euo pipefail
cd "$(dirname "$0")"
ZENSICAL="${ZENSICAL:-zensical}"

rm -rf site
for cfg in mkdocs.yml mkdocs.en.yml mkdocs.es.yml; do
  echo "==> $cfg"
  "$ZENSICAL" build --clean --strict -f "$cfg"
done

if [[ "${1:-}" == "serve" ]]; then
  # Die Links im Sprachumschalter zeigen auf /sicher-im-netz/…, daher dieser Pfad
  tmp="$(mktemp -d)"
  ln -s "$PWD/site" "$tmp/sicher-im-netz"
  echo "Vorschau: http://127.0.0.1:8000/sicher-im-netz/"
  python3 -m http.server 8000 --bind 127.0.0.1 --directory "$tmp"
fi
