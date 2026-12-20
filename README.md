# IT-Muggel – Sicher im Netz

Ein dreisprachiges (DE/EN/ES) Sicherheits-Handbuch für Familie und Freunde – gebaut mit
[Zensical](https://zensical.org) (Nachfolger von Material for MkDocs) und veröffentlicht über GitHub Pages:
**https://deltahoch3.github.io/it-muggel/**

## Aufbau

| Was | Wo |
|---|---|
| Deutsche Seiten (Standard) | `docs/de/*.md`, Einstellungen in `mkdocs.yml` |
| Englische Seiten | `docs/en/*.md`, Einstellungen in `mkdocs.en.yml` |
| Spanische Seiten | `docs/es/*.md`, Einstellungen in `mkdocs.es.yml` |
| Gemeinsame CSS/JS (Passwort-Generator, Sprachumschalter) | `overrides/assets/custom/` |
| „Fork me on GitHub“-Band | `overrides/main.html` |

Jede Sprache ist ein eigener Build. `mkdocs.en.yml` und `mkdocs.es.yml` erben über `INHERIT`
alles aus `mkdocs.yml` und überschreiben nur Sprache, Titel, Ordner und Menü.

**Neue Seite:** Datei mit gleichem Namen in `docs/de`, `docs/en` und `docs/es` anlegen und in
allen drei Configs unter `nav` eintragen.

Das **„Stand“-Datum** unten auf jeder Seite kommt automatisch aus der Git-Historie.

## Lokal ansehen

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt -r requirements-tools.txt
./build.sh serve
```

Dann http://127.0.0.1:8000/it-muggel/ öffnen. Nach Änderungen `./build.sh serve` neu starten.

## Veröffentlichen

Jeder Push auf `main` baut die Seite automatisch (`.github/workflows/deploy.yml`).

## Für Mitwirkende und KI-Agenten

- [`CLAUDE.md`](CLAUDE.md): Arbeitsregeln, Aufbau, Befehle, Stolperfallen
- [`FAHRPLAN.md`](FAHRPLAN.md): aktueller Stand, Entscheidungen, offene Aufgaben
