#!/usr/bin/env bash
# Baut alle drei Sprachen nach site/ (Deutsch zuerst, weil es site/ neu anlegt).
#   ./build.sh          -> nur bauen
#   ./build.sh serve    -> bauen und unter http://127.0.0.1:8000/it-muggel/ anzeigen
set -euo pipefail
cd "$(dirname "$0")"
# Zensical: zuerst die Projekt-Umgebung (.venv), sonst das global installierte
if [[ -z "${ZENSICAL:-}" ]]; then
  if [[ -x .venv/bin/zensical ]]; then ZENSICAL=.venv/bin/zensical; else ZENSICAL=zensical; fi
fi

rm -rf site
for cfg in mkdocs.yml mkdocs.en.yml mkdocs.es.yml; do
  echo "==> $cfg"
  "$ZENSICAL" build --clean --strict -f "$cfg"
done

if [[ "${1:-}" == "serve" ]]; then
  # Die Links im Sprachumschalter zeigen auf /it-muggel/…, daher dieser Pfad
  tmp="$(mktemp -d)"
  ln -s "$PWD/site" "$tmp/it-muggel"
  echo "Vorschau: http://127.0.0.1:8000/it-muggel/"
  python3 -m http.server 8000 --bind 127.0.0.1 --directory "$tmp"
fi
