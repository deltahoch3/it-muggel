# Zwei-Faktor-Schutz :material-cellphone-key:

## Was ist das?

Stell dir vor, deine Haustür hat **zwei Schlösser**. Das Passwort ist der erste Schlüssel.
Der zweite ist etwas, das **nur du hast**, meistens dein Handy.

Selbst wenn ein Betrüger dein Passwort kennt, kommt er ohne dein Handy **nicht hinein**.

Andere Namen dafür: *Zwei-Faktor-Authentifizierung (2FA)*, *Bestätigung in zwei Schritten*,
*Anmeldung in zwei Schritten*, *Mehr-Faktor-Authentifizierung (MFA)*.

## Welche Konten zuerst?

1. **E-Mail** (Gmail, GMX, Web.de, Outlook, iCloud …). Das ist das wichtigste Konto,
   denn darüber lassen sich alle anderen Passwörter zurücksetzen.
2. **Apple-ID bzw. Google-Konto**
3. **PayPal, Amazon, Online-Banking** (beim Banking ist es meist schon Pflicht)
4. **WhatsApp, Facebook, Instagram**

## Welche Art ist am besten?

| Methode | Wie funktioniert's? | Sicherheit |
|---|---|---|
| **Passkey** | Anmelden mit Fingerabdruck/Gesicht | :star::star::star: Am besten |
| **Bestätigung in der App** | Handy fragt „Bist du das?“ | :star::star::star: Sehr gut, aber **nur bestätigen, wenn du dich gerade selbst anmeldest!** |
| **Authenticator-App** | App zeigt einen 6-stelligen Code, der sich alle 30 Sek. ändert | :star::star::star: Sehr gut |
| **SMS-Code** | Code kommt per SMS | :star::star: Besser als nichts |

**Authenticator-Apps**, zum Beispiel: Google Authenticator, Microsoft Authenticator, 2FAS.
Wer Bitwarden nutzt, kann die kostenlose App **Bitwarden Authenticator** nehmen (mit Bitwarden Premium gehen die Codes auch direkt im Passwort-Tresor).

## Einrichten: So ungefähr geht es überall

1. In den Einstellungen des Kontos nach **„Sicherheit“** suchen.
2. **„Zwei-Faktor“** oder **„Bestätigung in zwei Schritten“** einschalten.
3. Den Anweisungen folgen (oft: QR-Code mit der Authenticator-App abfotografieren).
4. **Wiederherstellungscodes** (Backup-Codes) **ausdrucken oder aufschreiben** und sicher aufbewahren.

!!! warning "Die Wiederherstellungscodes sind wichtig!"
    Wenn dein Handy kaputt geht oder verloren ist, kommst du nur mit diesen Codes wieder
    in dein Konto. Leg sie zu deinen wichtigen Unterlagen.

!!! danger "Niemals einen Code weitergeben"
    Kein echter Mitarbeiter, weder von Bank noch Polizei, WhatsApp oder Microsoft, fragt dich
    **jemals** nach einem Bestätigungscode. Wer danach fragt, ist ein Betrüger. **Immer.**

    Das Gleiche gilt für Bestätigungs-Anfragen auf dem Handy: Wenn du dich **nicht gerade selbst
    anmeldest**, tippe auf **„Nein / Ablehnen“**. Und ändere dann dein Passwort, denn jemand
    kennt es offenbar.

## Checkliste

- [ ] E-Mail-Konto: Zwei-Faktor an
- [ ] Apple-ID / Google-Konto: Zwei-Faktor an
- [ ] PayPal / Amazon: Zwei-Faktor an
- [ ] WhatsApp: Einstellungen → Konto → Bestätigung in zwei Schritten
- [ ] Wiederherstellungscodes sicher aufbewahrt
