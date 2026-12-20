# Passwörter :material-key-variant:

!!! danger "Niemals ein Passwort zweimal verwenden!"
    Das ist **die wichtigste Regel** dieser ganzen Seite. Jedes Konto bekommt sein
    **eigenes** Passwort. Am besten **lässt du es dir erstellen**, zum Beispiel von Bitwarden.
    [So geht's](#passworter-erstellen-lassen)

## Das eigentliche Problem

Das größte Risiko sind nicht schwache Passwörter, sondern **ein Passwort für viele Konten**.

Immer wieder werden bei Firmen Daten gestohlen, auch Passwörter. Die Diebe probieren diese
Kombination aus E-Mail und Passwort dann automatisch **bei hunderten anderen Seiten** aus.
Wer überall dasselbe Passwort nutzt, verliert so mit einem Schlag E-Mail, Amazon und Facebook.

!!! example "So passiert es wirklich"
    Tom hat sich vor Jahren in einem kleinen Online-Forum über Angeln angemeldet, mit seiner
    E-Mail-Adresse und seinem „Standard-Passwort“. Das Forum wird gehackt, die Daten landen im Netz.

    Ein Programm der Täter probiert die Kombination automatisch bei GMX, Gmail, Amazon und PayPal aus.
    Bei GMX passt es. Jetzt können die Täter:

    - in Toms Namen Betrugs-Mails an alle seine Kontakte schicken,
    - über „Passwort vergessen“ **jedes andere Konto** übernehmen, das an diese E-Mail-Adresse geknüpft ist,
    - heimlich alle seine Mails mitlesen.

    Tom hat nichts falsch angeklickt. Er hat nur **ein Passwort mehrfach benutzt**.

!!! abstract "Merksatz"
    **Ein Konto, ein Passwort.** Kein Passwort wird zweimal benutzt.
    Und das **E-Mail-Passwort** ist das wichtigste von allen. Es ist der Generalschlüssel
    zu allen anderen Konten.

## Was ist ein gutes Passwort?

- **Lang schlägt kompliziert.** Vier zufällige Wörter sind stärker als `P@ssw0rt!`
  Beispiel: `Kaffeetasse-Wolke-Fahrrad-Tulpe`
- **Nichts Persönliches:** keine Namen, Geburtstage, Haustiere oder Lieblingsvereine.
  Das findet man oft auf Facebook.
- **Nicht nur eine Zahl anhängen:** `Sommer2025` → `Sommer2026` errät ein Computer in Sekunden.

## Der Passwort-Manager: Nie wieder Passwörter merken

Ein Passwort-Manager ist ein **digitaler Tresor**. Er denkt sich für jede Seite ein starkes
Passwort aus, speichert es und füllt es automatisch aus. Du musst dir nur noch **ein**
gutes Hauptpasswort merken.

Ein schöner Nebeneffekt: Er schützt auch vor Fälschungen. Auf `amaz0n-login.com`
füllt er dein Amazon-Passwort nämlich **nicht** aus.

| Programm | Für wen? | Kosten |
|---|---|---|
| **Bitwarden** | Alle Geräte, auch gemischt (Windows + iPhone usw.) | kostenlos, Premium günstig |
| **Apple „Passwörter“-App** | Wer nur Apple-Geräte hat (iPhone, iPad, Mac) | kostenlos, schon eingebaut |
| **Google Passwortmanager** | Wer Android und Chrome nutzt | kostenlos, schon eingebaut |
| **KeePassXC** | Technisch Interessierte, ohne Cloud | kostenlos |

!!! tip "Empfehlung"
    Wenn du nur Geräte eines Herstellers hast, nimm den **eingebauten** Passwort-Manager.
    Wenn du Geräte mischst (z. B. Windows-PC und iPhone), nimm **Bitwarden**.

    :material-arrow-right: [**Ausführlicher Vergleich, Tutorials und Umzug zu Bitwarden**](password-managers.md)

## Passwörter erstellen lassen

Denk dir Passwörter **nicht selbst aus**. Menschen sind schlecht im Zufall, Computer sind gut darin.

**Am besten direkt in Bitwarden.** Dann wird das neue Passwort gleich gespeichert, und du musst es nie abtippen:

=== "Im Browser (Erweiterung)"

    1. Bei der Anmeldung oder Registrierung auf einer Webseite ins Passwortfeld klicken.
    2. Im Bitwarden-Vorschlag **„Passwort generieren“** wählen.
    3. Bitwarden füllt das Passwort ein und fragt, ob es gespeichert werden soll: **Ja**.

=== "In der Bitwarden-App"

    1. Unten auf **„Generator“** tippen.
    2. **Passwort** wählen, Länge mindestens **20**.
    3. **Kopieren** und beim neuen Eintrag als Passwort einfügen.

Bitwarden hat auch einen frei zugänglichen Generator im Internet:
[bitwarden.com/password-generator](https://bitwarden.com/password-generator/)

### Passwort-Generator auf dieser Seite

Für zwischendurch, z. B. ein neues WLAN-Passwort. Das Passwort wird **nur in deinem Browser**
erzeugt. Es wird nichts verschickt oder gespeichert. (Der Code ist öffentlich auf GitHub einsehbar.)

<div id="pwgen"><noscript>Für den Generator muss JavaScript eingeschaltet sein.</noscript></div>

!!! warning "Danach gleich im Passwort-Manager speichern"
    Ein erzeugtes Passwort ist nur nützlich, wenn du es **sofort** im Passwort-Manager speicherst.
    Nicht in eine Notiz-App, nicht in eine Mail an dich selbst.

### Das Hauptpasswort

- Lang, z. B. **4–5 zufällige Wörter**.
- **Nirgendwo sonst** verwenden.
- Ruhig **auf Papier** aufschreiben und zu Hause sicher aufbewahren (z. B. bei den
  wichtigen Unterlagen). Ein Zettel im Schrank ist sicherer als dasselbe Passwort überall.

## Passkeys: Anmelden ganz ohne Passwort

Immer mehr Seiten (Google, Apple, Amazon, PayPal, …) bieten **Passkeys** an.
Dabei meldest du dich einfach mit **Fingerabdruck, Gesicht oder Handy-PIN** an.

- Es gibt kein Passwort, das man stehlen oder abfischen kann.
- Passkeys funktionieren nur auf der echten Seite, auf Fälschungen also gar nicht.

Wenn eine Seite fragt „Passkey erstellen?“, sag ruhig **Ja**.

## Wurde ich schon gehackt?

Auf diesen Seiten kannst du prüfen, ob deine E-Mail-Adresse in einem bekannten Datenleck vorkommt:

- [Have I Been Pwned](https://haveibeenpwned.com) (englisch)
- [HPI Identity Leak Checker](https://sec.hpi.de/ilc/) (deutsch, Hasso-Plattner-Institut)

Ein Treffer ist kein Grund zur Panik. Er heißt nur: **Das Passwort für dieses Konto ändern**,
und überall dort, wo du es auch verwendet hast.

## Checkliste

- [ ] Passwort-Manager eingerichtet
- [ ] Starkes Hauptpasswort ausgedacht und sicher notiert
- [ ] E-Mail-Konto hat ein eigenes, starkes Passwort (das wichtigste Konto!)
- [ ] Bank, PayPal, Amazon haben eigene Passwörter
- [ ] Nach und nach alle anderen Konten umgestellt
