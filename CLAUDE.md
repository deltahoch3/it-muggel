# CLAUDE.md – Anleitung für Agenten

Dieses Repo ist **„IT-Muggel – Sicher im Netz“**: ein privates, nicht-kommerzielles Sicherheits-Handbuch
für Familie und Freunde ohne IT-Kenntnisse. Live: https://deltahoch3.github.io/it-muggel/
Repo: https://github.com/deltahoch3/it-muggel (öffentlich). Stand, Entscheidungen und offene Aufgaben: **`FAHRPLAN.md`**.

## Zusammenarbeit

- **Antworte auf Deutsch.** Der Besitzer schreibt Deutsch (manchmal Englisch).
- Zielgruppe sind **IT-Muggel**: kurze Sätze, Du-Form (ES: „tú“), kein Fachchinesisch, konkrete Menüwege.
- **Jede inhaltliche Änderung in allen drei Sprachen**: `docs/de`, `docs/en`, `docs/es` (gleiche Dateinamen).
  EN ist international, ES mit Spanien-Bezug (112, INCIBE 017, Bizum, DNI).
- **Pushen auf `main` = veröffentlichen.** Die Seite ist öffentlich. Vor dem Push bauen und prüfen (siehe unten).
  Commit/Push nur, wenn der Besitzer Änderungen beauftragt hat.
- Commits laufen mit der GitHub-noreply-Adresse (repo-lokal in `.git/config` gesetzt). **Keine privaten Daten**
  (echter Name, private E-Mail, Telefonnummern, Adressen) in Dateien, Commits oder auf der Seite.

## Inhaltliche Leitplanken (vom Besitzer entschieden)

- **Bitwarden** ist die Hauptempfehlung für Passwort-Manager. **1Password bewusst nicht erwähnen.**
- „Niemals ein Passwort zweimal verwenden“ ist die wichtigste Regel und soll prominent bleiben.
- Hinweis „privat, nicht-kommerziell, keine Werbung/Affiliate-Links, alle Angaben ohne Gewähr“ und
  „nicht verbunden mit Deutschland sicher im Netz e.V. oder Behörden“ beibehalten (Fußzeile + Startseite).
- **Keine unbelegten Behauptungen über echte Firmen** (z. B. „Firma X wurde gehackt“). Nur mit seriöser Quelle.
  Eine KI-generierte „Top-40-Hacks“-Grafik wurde deshalb bewusst **abgelehnt**.
- Bilder: nur eigene oder KI-generierte ohne geschützte Figuren/Logos, KI-Bilder kennzeichnen
  (Banner: „KI-generiert mit Google Gemini“). Harry-Potter-Bezug nur als Anspielung („Muggel“), keine Figuren/Logos.
- Fakten und Links vor dem Einbau prüfen (Links mit `curl` auf HTTP 200). Rechtliche Einschätzungen immer
  mit „keine Rechtsberatung“.

## Aufbau

| Was | Wo |
|---|---|
| Seiten | `docs/de/*.md` (Standard), `docs/en/*.md`, `docs/es/*.md` |
| Konfiguration | `mkdocs.yml` (DE + gemeinsame Basis), `mkdocs.en.yml`, `mkdocs.es.yml` (erben per `INHERIT`) |
| Menü | `nav` in **allen drei** Configs pflegen (Titel übersetzt) |
| Gemeinsame CSS/JS/Bilder | `overrides/assets/custom/` (extra.css, pwgen.js, lang-switch.js, banner.webp, favicon.svg) |
| Template-Overrides | `overrides/main.html` (Hilfe-Box „Nicht weitergekommen?“ je Sprache, „Fork me on GitHub“) |
| PDF-Checkliste | Quelle `tools/make_checklist.py` → `docs/<lang>/checklist.pdf` (generiert, eingecheckt) |
| Build/Deploy | `build.sh`, `.github/workflows/deploy.yml` (GitHub Actions → Pages) |

## Befehle

```bash
# Einmalig: Umgebung einrichten
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt -r requirements-tools.txt

./build.sh          # alle 3 Sprachen nach site/ bauen (strict, muss "No issues found" x3 melden)
./build.sh serve    # bauen + Vorschau: http://127.0.0.1:8000/it-muggel/
.venv/bin/python tools/make_checklist.py   # PDFs neu erzeugen (nach Inhaltsänderungen an der Checkliste)
rm -rf site         # vor dem Commit (site/ ist ohnehin in .gitignore)
```

Nach dem Push: `gh run list -L1` / `gh run watch <id>` und die Live-URL mit `curl` prüfen.

## Stolperfallen (Zensical 0.1.7)

- **Kein i18n-Plugin**: jede Sprache ist ein eigener Build; der Sprachumschalter ist `extra.alternate`
  + `lang-switch.js` (bleibt auf derselben Unterseite). Pfade sind fest auf `/it-muggel/` verdrahtet.
- `INHERIT` funktioniert; **Symlinks** in `docs/` und **`!ENV`** in `extra` funktionieren **nicht**.
  Gemeinsame Dateien deshalb über `theme.custom_dir` (`overrides/`).
- Emoji-Config: `zensical.extensions.emoji.*` (nicht `material.extensions…`).
- `git-revision-date-localized` liefert das „Stand“-Datum. **Neue Seiten erst committen, dann bauen**,
  sonst bricht der strict-Build ab („no eligible Git history“). CI braucht `fetch-depth: 0`.
- `build.sh` baut mit `--clean`, sonst meldet Zensical nach neuen Seiten falsche „page does not exist“.
- Templates sind MiniJinja: undefinierte Variablen brechen den Build ab.
- Links auf Dateien außerhalb von `docs/<lang>` (z. B. Bilder in `overrides/`) als **HTML** (`<img src=…>`)
  schreiben, nicht als Markdown-Link (strict-Warnung).
- Noto Sans (für das PDF) hat kein „→“ – im PDF „›“ verwenden.
