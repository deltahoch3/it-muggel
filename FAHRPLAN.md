# Fahrplan & Übergabe

Stand: **20. Dezember 2026**. Dieses Dokument macht die Arbeit unabhängig von einer einzelnen
Claude-Sitzung. Alles, was man zum Weitermachen braucht, steht hier, in `CLAUDE.md` und in der Git-Historie.

## Weiterarbeiten (neue Sitzung oder anderer Agent)

```bash
cd /projects/ai/internet_security_for_IT-Muggel
claude
```

Claude Code liest `CLAUDE.md` automatisch. Ein guter erster Satz an den Agenten:

> Lies FAHRPLAN.md und CLAUDE.md, prüfe mit `git log --oneline -15` den letzten Stand und schlag mir
> die nächsten Schritte aus „Offene Aufgaben“ vor.

Auf einem **anderen Rechner**: `git clone https://github.com/deltahoch3/it-muggel.git`, dann die
Umgebung wie in `CLAUDE.md` → „Befehle“ einrichten. Für Pushes muss `gh auth login` erledigt sein, und
für anonyme Commits einmalig:

```bash
git config user.name "deltahoch3"
git config user.email "110137184+deltahoch3@users.noreply.github.com"
```

## Aktueller Stand (fertig und live)

- **Seite** https://deltahoch3.github.io/it-muggel/ in **DE / EN / ES**, gebaut mit **Zensical 0.1.7**,
  automatisch veröffentlicht per GitHub Actions bei jedem Push auf `main`.
- **Seiten:** Start (Banner, Credits, „Aktuell“-Box zur Leak-Welle, 7 goldene Regeln, Muggel-Erklärung,
  Haftungshinweis) · Notfall – Was tun? · Bin ich betroffen? · Passwörter (mit eingebautem
  Passwort-Generator) · Passwort-Manager – Vergleich & Umzug · Zwei-Faktor-Schutz · Betrug erkennen
  (inkl. E-Mail-Anhänge) · Updates · Datensicherung · Einkaufen & Banking (inkl. „Überweisung ist wie
  Bargeld“, Empfängerüberprüfung) · Smartphone (inkl. alte Geräte sicher löschen) · WLAN & Router ·
  Privatsphäre · Spickzettel.
- **Auf jeder Seite:** „Stand“-Datum aus Git, Hilfe-Box „Nicht weitergekommen? Frag Freunde/Kinder/Bekannte“,
  Fußzeile mit Haftungs- und „nicht verbunden“-Hinweis, „Fork me on GitHub“ unten.
- **PDF-Checkliste** zum Abhaken (2 Seiten A4, QR-Code, Notfallnummern zum Ausfüllen) je Sprache:
  `/checklist.pdf`, `/en/checklist.pdf`, `/es/checklist.pdf`.
- **Credits:** deltahoch3 (Inhalte), Randalix (Begriff „IT-Muggel“), Google Gemini (Banner),
  Claude/Anthropic (Texte & Technik), Zensical, BSI & Verbraucherzentrale NRW (Quellen).

## Entscheidungen (mit Begründung)

| Entscheidung | Warum |
|---|---|
| Zensical statt Material for MkDocs | Material ist ab Mai 2027 ohne Wartung; Zensical ist der Nachfolger |
| Je Sprache ein eigener Build | Zensical kann kein i18n-Plugin; Umschalter per `extra.alternate` + JS |
| Bitwarden als Hauptempfehlung, 1Password nicht erwähnt | Wunsch des Besitzers. Hinweis: Im BSI-Test (Dez. 2025) war 1Password die einzige uneingeschränkte Empfehlung; Bitwarden und Apple wurden dort nicht getestet |
| Name „IT-Muggel – Sicher im Netz“, Repo `it-muggel` | Verwechslungsgefahr mit „Deutschland sicher im Netz e.V.“ (sicher-im-netz.de). Alte URL `/sicher-im-netz/` liefert 404 |
| Hinweis „privat, nicht-kommerziell, ohne Gewähr, nicht verbunden mit DsiN/Behörden“ | Rechtliche Absicherung, Transparenz |
| Kein Impressum | Private, nicht-kommerzielle Seite für Familie/Freunde. Graubereich § 18 MStV – neu bewerten, wenn die Seite breiter beworben wird oder Werbung/Spenden dazukommen |
| Banner mit „KI-generiert mit Google Gemini“ | Transparenz; Motiv ist ein allgemeiner Zauberer ohne geschützte Figuren |
| KI-Grafik „40 größte Portal-Hacks“ **abgelehnt** | Erfundene/unbelegte Behauptungen über echte Firmen (u. a. eine Partei) → Risiko falscher Tatsachenbehauptungen |
| Commits mit noreply-Adresse | Private E-Mail bleibt aus der öffentlichen Historie |

## Offene Aufgaben

**Wichtig (bald)**

- [ ] **Platzhalter ersetzen:** `DEIN-NAME` (docs/de/emergency.md), `YOUR-NAME` (docs/en/emergency.md),
      `TU-NOMBRE` (docs/es/emergency.md) – nur Vorname/Spitzname, **keine Telefonnummer** (öffentlich!).
- [ ] **Spanische Texte** von einer Muttersprachlerin / einem Muttersprachler gegenlesen lassen.
- [ ] **Auf dem Handy ansehen** (Banner, Hilfe-Box, Fork-Knopf, Tabellen) – hier gab es keinen Browser für Screenshots.
- [ ] **2FA für das GitHub-Konto** prüfen (über das Konto wird der Passwort-Generator ausgeliefert).

**Inhalt erweitern (Lücken aus dem Abgleich mit BSI / Verbraucherzentrale / DsiN)**

- [ ] Spickzettel + PDF ergänzen: „Keine unerwarteten Anhänge öffnen“, „Bank warnt: Name passt nicht zur IBAN → abbrechen“
- [ ] Liebesbetrug („Love Scam“) als eigener Reiter in „Betrug erkennen“
- [ ] Kinder & Jugendliche (Cybermobbing, Sextortion; Verweise auf klicksafe.de)
- [ ] Digitaler Nachlass (Konten-Liste, Vorsorge; Verbraucherzentrale-Vorlage)
- [ ] Optional: geprüfte Liste aktueller Datenlecks – **nur mit seriöser Quelle je Eintrag**

**Prüfen / pflegen**

- [ ] Menübezeichnungen beim iPhone-Export zu Bitwarden (iOS 26, „Daten in andere App exportieren“) auf
      einem echten Gerät in DE/ES bestätigen
- [ ] Zensical-Updates: `requirements.txt` ist auf 0.1.7 gepinnt. Bei Update lokal `./build.sh` testen,
      dann Version erhöhen
- [ ] Halbjährlich Links prüfen (z. B. Schleife mit `curl -s -o /dev/null -w '%{http_code}'` über alle URLs in `docs/`)
- [ ] „Stand: Dezember 2026“ in `tools/make_checklist.py` bei PDF-Änderungen anpassen
- [ ] Optional: Weiterleitung von der alten URL `/sicher-im-netz/` (kleines Repo mit Redirect-Seite) – bisher bewusst nicht gemacht

## Quellen, auf die sich Inhalte stützen

- BSI/Verbraucherzentrale NRW, Test von 10 Passwort-Managern (Dez. 2025): https://www.verbraucherzentrale.nrw/node/113439
- Bitwarden-Hilfe (Import, Berichte): https://bitwarden.com/help/
- Apple Passwörter: https://support.apple.com/de-de/120758 · Google Passwortmanager: https://support.google.com/accounts/answer/6208650
- Leak-Checker: https://ilc.hpi.de/ · https://haveibeenpwned.com/
- Verbraucherzentrale „Sicher im Internet“: https://www.verbraucherzentrale.de/sicher-im-internet
- BSI Verbrauchertipps: https://www.bsi.bund.de/DE/Themen/Verbraucherinnen-und-Verbraucher/Informationen-und-Empfehlungen/Cyber-Sicherheitsempfehlungen/cyber-sicherheitsempfehlungen_node.html
- Zensical-Doku: https://zensical.org/docs/
