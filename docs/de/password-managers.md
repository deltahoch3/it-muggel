# Passwort-Manager: Vergleich & Umzug :material-safe:

## Hat Google auch einen Passwort-Manager?

**Ja.** Der **Google Passwortmanager** ist im **Chrome-Browser** und in **Android-Handys** schon eingebaut.
Du findest ihn auch unter [passwords.google.com](https://passwords.google.com).
Apple hat ebenfalls einen eingebauten: die App **„Passwörter“** auf iPhone, iPad und Mac.

Eingebaut heißt aber nicht automatisch „am sichersten“. Hier der Vergleich.

## Ranking: Wie sicher sind sie?

Worauf es ankommt:

- **Ende-zu-Ende-Verschlüsselung:** Nur du kannst deine Passwörter lesen, auch der Anbieter nicht.
- **Unabhängig geprüft:** Experten von außen können den Code kontrollieren.
- **Alle Geräte:** Funktioniert er auf Handy **und** Computer, egal welche Marke?

| Platz | Programm | Stärken | Schwächen |
|:---:|---|---|---|
| :first_place: | **Bitwarden** | Ende-zu-Ende-verschlüsselt, Code öffentlich (Open Source) und regelmäßig von unabhängigen Firmen geprüft, läuft auf **allen** Geräten, kostenlos | Ein Programm mehr, das man einrichten muss |
| :second_place: | **Apple „Passwörter“** | Ende-zu-Ende-verschlüsselt (Apple kann nicht hineinsehen), schon eingebaut, sehr einfach | **Nur für Apple-Geräte** (Windows nur über die iCloud-App, Android gar nicht) |
| :third_place: | **KeePassXC** | Sehr sicher, Daten bleiben nur bei dir, vom BSI ohne Bedenken bewertet | Keine automatische Übertragung aufs Handy, du musst dich selbst um Sicherungen kümmern. Eher für Technik-Fans |
| 4 | **Firefox** (eingebaut) | Laut BSI gut, **wenn ein Hauptpasswort gesetzt ist** | Das Hauptpasswort ist ab Werk **aus**. Nur in Firefox nutzbar |
| 5 | **Google Passwortmanager** | Schon eingebaut, bequem, auf Android und in Chrome überall dabei | Laut BSI kann Google **ohne zusätzliche Einstellung** theoretisch auf die Passwörter zugreifen. Benutzernamen werden nicht verschlüsselt |
| :x: | Notizen-App, Excel, Word, Zettel am Bildschirm | – | Unverschlüsselt bzw. für jeden sichtbar |

!!! info "Was sagt das BSI?"
    Das Bundesamt für Sicherheit in der Informationstechnik (BSI) hat im Dezember 2025
    zusammen mit der Verbraucherzentrale NRW zehn Passwort-Manager geprüft
    ([Ergebnisse bei der Verbraucherzentrale](https://www.verbraucherzentrale.nrw/node/113439)).
    **Bitwarden und Apple waren nicht dabei.** Die Bewertung von KeePassXC, Firefox und Google
    stammt aus diesem Test. Die Einordnung von Bitwarden und Apple beruht darauf, dass beide
    Ende-zu-Ende verschlüsseln und das auch offen dokumentieren.

!!! tip "Du willst bei Google bleiben? Dann schalte die Geräteverschlüsselung ein"
    Mit der **Geräteverschlüsselung** (On-Device-Verschlüsselung) kann nur noch dein Gerät die
    Passwörter entschlüsseln. [Anleitung von Google](https://support.google.com/accounts/answer/11350823?hl=de).
    **Achtung:** Das lässt sich nicht rückgängig machen. Wenn du dein Google-Passwort vergisst,
    sind die gespeicherten Passwörter weg. Hinterlege vorher unbedingt eine aktuelle
    Telefonnummer und E-Mail-Adresse zur Wiederherstellung.

**Unsere Empfehlung:** **Bitwarden** für alle, die Geräte verschiedener Marken haben (z. B. Windows-PC + iPhone
oder Android + Mac). Wer **nur Apple** benutzt, ist auch mit **Apple Passwörter** gut aufgehoben.

## Tutorials: So geht's Schritt für Schritt

Alles offizielle Anleitungen der Hersteller, auf Deutsch.

### Bitwarden

- :material-play-circle: [Erste Schritte mit Bitwarden](https://bitwarden.com/de-de/help/courses/first-steps-with-bitwarden/), ein **Videokurs**: Konto anlegen, Geräte einrichten
- :material-cellphone: [Bitwarden auf dem Handy einrichten](https://bitwarden.com/de-de/help/getting-started-mobile/) (iPhone & Android)
- :material-web: [Browser-Erweiterung einrichten](https://bitwarden.com/de-de/help/getting-started-browserext/), damit Passwörter am Computer automatisch ausgefüllt werden
- :material-dice-multiple: [Passwort-Generator von Bitwarden](https://bitwarden.com/password-generator/)

### Apple Passwörter

- :material-apple: [Die Passwörter-App verwenden](https://support.apple.com/de-de/120758), die Übersicht für iPhone, iPad und Mac
- :material-book-open-variant: [Benutzerhandbuch „Passwörter“ (Mac)](https://support.apple.com/de-de/guide/passwords/welcome/mac)

### Google Passwortmanager

- :material-google: [Passwörter speichern, verwalten und schützen](https://support.google.com/accounts/answer/6208650?hl=de)
- :material-lock: [Geräteverschlüsselung einrichten](https://support.google.com/accounts/answer/11350823?hl=de)

## Umzug zu Bitwarden

Du hast deine Passwörter bisher bei Google, Apple oder Firefox gespeichert? Du kannst sie
**alle auf einmal** zu Bitwarden mitnehmen. Plane dafür etwa **eine halbe Stunde** ein, am besten am Computer.

!!! danger "Wichtig: Die Export-Datei ist nicht verschlüsselt!"
    Beim Umzug entsteht meistens eine Datei (`.csv`), in der **alle deine Passwörter im Klartext** stehen.

    - Mach den Umzug **nur am eigenen Computer** zu Hause.
    - Die Datei **niemals** per Mail verschicken, in eine Cloud laden oder auf einen USB-Stick kopieren.
    - **Direkt nach dem Import löschen** und den **Papierkorb leeren**.

**Vorher:** [Bitwarden-Konto anlegen](https://bitwarden.com/de-de/help/courses/first-steps-with-bitwarden/)
und die App bzw. Browser-Erweiterung installieren.

=== "Von Google / Chrome"

    **Am Computer:**

    1. In Chrome oben in die Adresszeile eintippen: `chrome://password-manager/settings`
    2. Bei **„Passwörter exportieren“** auf **„Datei herunterladen“** klicken. Eventuell fragt der
       Computer nach deinem Windows- bzw. Mac-Passwort.
    3. Die Datei speichern, z. B. auf dem Schreibtisch.
    4. Die **Bitwarden Web-App** im Browser öffnen und anmelden, dort **„Importieren“** wählen.
    5. Als Dateiformat **„Chrome (csv)“** auswählen, die Datei auswählen und **importieren**.
    6. **Die Datei löschen und den Papierkorb leeren.**

    !!! tip "Noch einfacher mit der Bitwarden-Desktop-App"
        Die Bitwarden-App für Windows und Mac (von [bitwarden.com/download](https://bitwarden.com/download/)) kann
        die Passwörter **direkt aus Chrome holen**, ganz ohne Datei. Beim Importieren einfach
        „Direkt aus dem Browser importieren“ wählen.

    [Offizielle Anleitung von Bitwarden](https://bitwarden.com/de-de/help/import-from-chrome/)

=== "Von Apple (iPhone)"

    **Ab iOS 26 geht es direkt, ohne Datei:**

    1. Die App **Passwörter** öffnen.
    2. Oben auf **⋯** (Optionen) tippen, dann auf **„Daten in andere App exportieren“**.
    3. Auswählen, welche Passwörter mitkommen sollen (meist: alle), dann **„Fortfahren“**.
    4. Als Ziel **Bitwarden** wählen und bestätigen.
    5. Bitwarden öffnet sich. Dort den Import noch einmal **bestätigen**.

    Ältere iPhones (vor iOS 26): Erst auf iOS 26 aktualisieren, oder den Umzug über einen Mac machen (nächster Reiter).

    [Offizielle Anleitung von Bitwarden](https://bitwarden.com/de-de/help/import-from-safari/)

=== "Von Apple (Mac)"

    1. Die App **Passwörter** öffnen und entsperren.
    2. Oben im Menü **Ablage → Alle Passwörter in Datei exportieren …**
       ([Anleitung von Apple](https://support.apple.com/de-de/guide/passwords/mchl35b12625/mac)).
    3. Bestätigen und die Datei speichern.
    4. Die **Bitwarden Web-App** öffnen und dort **„Importieren“** wählen.
    5. Dateiformat **„Safari and macOS (csv)“** wählen, die Datei auswählen und **importieren**.
    6. **Die Datei löschen und den Papierkorb leeren.**

    [Offizielle Anleitung von Bitwarden](https://bitwarden.com/de-de/help/import-from-safari/)

=== "Von Firefox"

    1. In Firefox oben in die Adresszeile eintippen: `about:logins`
    2. Oben rechts auf **⋯** klicken, dann **„Passwörter exportieren …“**.
    3. Die Datei speichern.
    4. Die **Bitwarden Web-App** öffnen und dort **„Importieren“** wählen.
    5. Dateiformat **„Firefox (csv)“** wählen, die Datei auswählen und **importieren**.
    6. **Die Datei löschen und den Papierkorb leeren.**

    [Offizielle Anleitung von Bitwarden](https://bitwarden.com/de-de/help/import-from-firefox/)

### Nach dem Umzug

- [ ] **Ausprobieren:** Melde dich bei 2–3 Seiten an und prüfe, ob Bitwarden die Passwörter ausfüllt.
- [ ] **Bitwarden zum Ausfüllen einschalten:**
    - iPhone: Einstellungen → Allgemein → **Automatisch ausfüllen & Passwörter** → Bitwarden an
    - Android: Einstellungen → nach **„Autofill“** bzw. **„Automatisches Ausfüllen“** suchen → Bitwarden wählen
- [ ] **Den alten Passwort-Manager ausschalten** („Speichern von Passwörtern anbieten“ aus).
  Sonst landen neue Passwörter wieder an zwei Orten.
- [ ] **Die alten Passwörter dort löschen**, sobald alles klappt.
- [ ] **Doppelte Passwörter ersetzen:** Jetzt siehst du alle Passwörter auf einen Blick. Gibt es
  welche, die du mehrfach benutzt? Dann fang mit den wichtigsten Konten an (E-Mail, Bank, PayPal,
  Amazon) und gib jedem ein [neues, erzeugtes Passwort](passwords.md#passworter-erstellen-lassen).
