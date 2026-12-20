# Bin ich betroffen? :material-account-search:

Fast jede Woche werden bei irgendeiner Firma Kundendaten gestohlen: E-Mail-Adressen, Passwörter,
Adressen, manchmal Bankdaten. Ob **deine** Daten dabei sind, kannst du in wenigen Minuten prüfen.

!!! danger "Vorsicht vor falschen „Leak-Checkern“"
    Betrüger bauen gefälschte Prüfseiten, um an Daten zu kommen. Benutze **nur die Seiten, die hier
    verlinkt sind**, und gib dort **nur deine E-Mail-Adresse** ein, **niemals ein Passwort**.

## Schritt 1: E-Mail-Adresse prüfen

| Seite | Sprache | Wie es funktioniert |
|---|---|---|
| [**HPI Identity Leak Checker**](https://ilc.hpi.de/) | Deutsch | Vom Hasso-Plattner-Institut der Uni Potsdam. E-Mail-Adresse eingeben, „Überprüfen“ klicken |
| [**Have I Been Pwned**](https://haveibeenpwned.com/) | Englisch | E-Mail-Adresse eingeben. Das Ergebnis erscheint sofort: *„Good news“* = nichts gefunden, *„Oh no – pwned!“* = Treffer |

Prüfe **jede** E-Mail-Adresse, die du benutzt, auch alte.

!!! info "Kein Treffer heißt nicht „sicher“"
    Diese Seiten kennen nur die Lecks, die bekannt geworden sind. Die Grundregeln
    ([eigenes Passwort pro Konto](passwords.md), [Zwei-Faktor-Schutz](two-factor.md)) gelten trotzdem.

## Schritt 2: Den Passwort-Manager mitprüfen lassen

Dein Passwort-Manager kann gezielt prüfen, **welche deiner gespeicherten Passwörter** schon in einem Leck aufgetaucht sind:

=== "Bitwarden"

    In der **Bitwarden Web-App** unter **Berichte → Datenleck-Bericht**. Er ist für alle kostenlos.
    [Anleitung von Bitwarden](https://bitwarden.com/de-de/help/reports/)

=== "Apple Passwörter"

    App **Passwörter** öffnen → **Sicherheit**. Dort stehen Passwörter, die in einem Datenleck
    aufgetaucht sind, mehrfach benutzt werden oder leicht zu erraten sind.

=== "Google"

    [**Passwortcheck** von Google](https://passwords.google.com/checkup/start) öffnen und anmelden.
    Er zeigt gehackte, mehrfach verwendete und schwache Passwörter.

## Schritt 3: Für die Zukunft benachrichtigen lassen

Bei Have I Been Pwned kannst du dich [**kostenlos benachrichtigen lassen**](https://haveibeenpwned.com/NotifyMe),
sobald deine Adresse in einem **neuen** Leck auftaucht. Dann musst du nicht selbst daran denken.

## Treffer! Was jetzt?

Keine Panik. Gehe der Reihe nach vor:

- [ ] **Passwort ändern** bei dem betroffenen Dienst (selbst die Adresse eintippen, keinen Link aus einer Mail benutzen)
- [ ] **Überall sonst ändern**, wo du dasselbe Passwort benutzt hast
- [ ] [**Zwei-Faktor-Schutz**](two-factor.md) einschalten, vor allem für dein E-Mail-Konto
- [ ] **Besonders misstrauisch sein** bei Mails, SMS und Anrufen in den nächsten Wochen (siehe unten)
- [ ] Wenn **Bank- oder Kartendaten** betroffen sind: Kontoauszüge prüfen, im Zweifel die Bank anrufen
- [ ] Wenn **Ausweisdaten** betroffen sind: aufmerksam sein bei Post über Verträge oder Bestellungen, die du nicht kennst

!!! warning "Nach einem Leck kommt oft Phishing"
    Mit gestohlenen Daten werden Betrugsnachrichten **viel glaubwürdiger**: Sie nennen deinen
    richtigen Namen, deine Adresse oder sogar eine echte Bestellung. Oft geben sie sich sogar als
    **Hilfe nach dem Datenleck** aus („Bestätigen Sie jetzt Ihre Daten …“).
    Dann gilt erst recht: [**Nicht klicken, selbst nachprüfen**](scams.md).

Konto schon übernommen? → [**Notfall – Was tun?**](emergency.md)

## Auf dem Laufenden bleiben

- [heise Security](https://www.heise.de/security/): Nachrichten zu aktuellen Datenlecks und Sicherheitslücken
- [Phishing-Radar der Verbraucherzentrale](https://www.verbraucherzentrale.nrw/phishing-radar): aktuelle Betrugsmails mit Beispielen
- [Watchlist Internet](https://www.watchlist-internet.at/): Warnungen vor Betrugsmaschen und Fake-Shops (aus Österreich, gilt aber auch für uns)
