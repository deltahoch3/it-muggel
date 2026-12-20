# Sicher im Netz – Tipps für IT-Muggel

Ein dreisprachiges (DE/EN/ES) Sicherheits-Handbuch für Familie und Freunde – gebaut mit
[MkDocs Material](https://squidfunk.github.io/mkdocs-material/) und veröffentlicht über GitHub Pages.

## Inhalte bearbeiten

- Deutsche Seiten: `docs/de/*.md`
- Englische Seiten: `docs/en/*.md`, spanische Seiten: `docs/es/*.md` (gleiche Dateinamen wie auf Deutsch)
- Menü und Seitentitel: `mkdocs.yml` (`nav` + `nav_translations`)

Neue Seite: Datei in **allen drei** Ordnern anlegen, in `nav` eintragen und den Titel bei jeder Sprache in `nav_translations` übersetzen.

## Lokal ansehen

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/mkdocs serve
```

Dann http://127.0.0.1:8000 öffnen. Änderungen erscheinen sofort.

## Veröffentlichen

Jeder Push auf `main` baut die Seite automatisch (`.github/workflows/deploy.yml`).
Einmalig im Repo einstellen: **Settings → Pages → Source: GitHub Actions**.
