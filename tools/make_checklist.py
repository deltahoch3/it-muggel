#!/usr/bin/env python3
"""
Erzeugt die Checkliste zum Ausdrucken (A4, zum Abhaken) in DE/EN/ES.

    python3 tools/make_checklist.py

Ausgabe: docs/<sprache>/checklist.pdf
Benötigt: reportlab und die Schrift Noto Sans (Pfad unten anpassen, falls nötig).
"""
from pathlib import Path

from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (Flowable, KeepTogether, Paragraph, SimpleDocTemplate,
                                Spacer, Table, TableStyle)

ROOT = Path(__file__).resolve().parent.parent
FONT_DIR = Path("/usr/share/fonts/truetype/noto")
pdfmetrics.registerFont(TTFont("Noto", str(FONT_DIR / "NotoSans-Regular.ttf")))
pdfmetrics.registerFont(TTFont("Noto-Bold", str(FONT_DIR / "NotoSans-Bold.ttf")))
pdfmetrics.registerFont(TTFont("Noto-Italic", str(FONT_DIR / "NotoSans-Italic.ttf")))
pdfmetrics.registerFontFamily("Noto", normal="Noto", bold="Noto-Bold", italic="Noto-Italic")

TEAL = colors.HexColor("#00796b")
TEAL_LIGHT = colors.HexColor("#e0f2f1")
AMBER_LIGHT = colors.HexColor("#fff8e1")
RED_LIGHT = colors.HexColor("#ffebee")
GREY = colors.HexColor("#555555")
BASE_URL = "https://deltahoch3.github.io/sicher-im-netz/"

S_TITLE = ParagraphStyle("t", fontName="Noto-Bold", fontSize=19, leading=23, textColor=colors.white)
S_SUB = ParagraphStyle("s", fontName="Noto", fontSize=10, leading=13, textColor=colors.white)
S_H = ParagraphStyle("h", fontName="Noto-Bold", fontSize=12, leading=15, textColor=TEAL,
                     spaceBefore=7, spaceAfter=3)
S_ITEM = ParagraphStyle("i", fontName="Noto", fontSize=9.6, leading=12.2)
S_BOX = ParagraphStyle("b", fontName="Noto", fontSize=9.4, leading=12.4)
S_SMALL = ParagraphStyle("sm", fontName="Noto", fontSize=7.5, leading=9.5, textColor=GREY)


class CheckBox(Flowable):
    """Ein leeres Kästchen zum Abhaken."""

    def __init__(self, size=4.2 * mm):
        super().__init__()
        self.size = size
        self.width = self.height = size

    def draw(self):
        self.canv.setStrokeColor(TEAL)
        self.canv.setLineWidth(1.1)
        self.canv.roundRect(0, 0, self.size, self.size, 0.8, stroke=1, fill=0)


def qr(url, size=24 * mm):
    w = QrCodeWidget(url)
    x1, y1, x2, y2 = w.getBounds()
    d = Drawing(size, size, transform=[size / (x2 - x1), 0, 0, size / (y2 - y1), 0, 0])
    d.add(w)
    return d


def item(text, hint=None):
    p = f"<b>{text}</b>"
    if hint:
        p += f"<br/><font color='#555555' size='8.3'>{hint}</font>"
    return [CheckBox(), Paragraph(p, S_ITEM)]


def section(title, items):
    rows = [item(*i) if isinstance(i, tuple) else item(i) for i in items]
    t = Table(rows, colWidths=[8 * mm, None])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 2.6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.6),
        ("LEFTPADDING", (0, 0), (0, -1), 1),
        ("LINEBELOW", (0, 0), (-1, -2), 0.3, colors.HexColor("#dddddd")),
    ]))
    return KeepTogether([Paragraph(title, S_H), t])


def box(html, bg):
    t = Table([[Paragraph(html, S_BOX)]], colWidths=[None])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("BOX", (0, 0), (-1, -1), 0.6, TEAL),
        ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    return t


def notes(c):
    """Notfallblock zum Ausfüllen (ausdrücklich OHNE Passwörter)."""
    n = c["notes"]
    rows = [[Paragraph(f"<b>{n['title']}</b>", S_H), ""]]
    rows += [[Paragraph(label, S_ITEM), Paragraph(value, S_ITEM)] for label, value in n["rows"]]
    rows += [[Paragraph(f"<font color='#b71c1c'><b>{n['warning']}</b></font>", S_ITEM), ""]]
    t = Table(rows, colWidths=[62 * mm, None], rowHeights=[None] + [9 * mm] * len(n["rows"]) + [None])
    t.setStyle(TableStyle([
        ("SPAN", (0, 0), (-1, 0)), ("SPAN", (0, -1), (-1, -1)),
        ("BACKGROUND", (0, 0), (-1, -1), RED_LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.6, TEAL),
        ("VALIGN", (0, 1), (-1, -2), "BOTTOM"),
        ("LINEBELOW", (1, 1), (1, -2), 0.6, GREY),
        ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return KeepTogether([t])


# ---------------------------------------------------------------- Inhalte ---

CONTENT = {
    "de": {
        "notes": {
            "title": "Im Notfall: Wichtige Nummern",
            "rows": [
                ("Karten & Online-Banking sperren", "<b>116 116</b> (rund um die Uhr)"),
                ("Polizei", "<b>110</b>"),
                ("Meine Bank (Hotline)", ""),
                ("Mein Mobilfunkanbieter", ""),
                ("Meine Ansprechperson", ""),
                ("Wiederherstellungscodes liegen …", ""),
                ("Zuletzt alles durchgesehen am", ""),
            ],
            "warning": "Hier bitte KEINE Passwörter, PINs oder Codes aufschreiben!",
        },
        "url": BASE_URL,
        "title": "Sicher im Netz – Checkliste zum Abhaken",
        "sub": "Die wichtigsten Schritte für IT-Muggel. Einfach von oben nach unten durchgehen.",
        "qr": "Alle Anleitungen:",
        "sections": [
            ("1 · Heute erledigen: das Wichtigste", [
                ("E-Mail-Passwort geändert", "auf eines, das ich nirgendwo sonst benutze"),
                ("Zwei-Faktor-Schutz für mein E-Mail-Konto eingeschaltet", "E-Mail ist der Generalschlüssel zu allen anderen Konten"),
                ("Geprüft, ob meine E-Mail-Adresse in einem Datenleck steckt", "ilc.hpi.de oder haveibeenpwned.com · nur die E-Mail-Adresse eingeben, nie ein Passwort"),
            ]),
            ("2 · Passwörter", [
                ("Passwort-Manager eingerichtet", "z. B. Bitwarden (alle Geräte) oder Apple Passwörter (nur Apple)"),
                ("Hauptpasswort ausgedacht: lang, 4–5 zufällige Wörter", "auf Papier notiert und sicher zu Hause aufbewahrt"),
                ("Bank, PayPal und Amazon haben je ein eigenes Passwort", None),
                ("Niemals ein Passwort zweimal: alte Passwörter nach und nach ersetzt", "der Passwort-Manager erstellt neue Passwörter auf Knopfdruck"),
            ]),
            ("3 · Zwei-Faktor-Schutz", [
                ("Apple-ID bzw. Google-Konto", None),
                ("PayPal, Amazon, Online-Banking", None),
                ("WhatsApp: Bestätigung in zwei Schritten", "Einstellungen › Konto › Bestätigung in zwei Schritten"),
                ("Wiederherstellungscodes ausgedruckt", "bei den wichtigen Unterlagen ablegen"),
            ]),
            ("4 · Handy, Computer & Router", [
                ("Automatische Updates an: Handy, Computer und Apps", None),
                ("Kein Gerät mehr ohne Sicherheitsupdates", "z. B. Windows 10 bekommt keine mehr"),
                ("Handy: sichere PIN + Fingerabdruck oder Gesicht", "nicht 123456, nicht das Geburtsdatum"),
                ("„Wo ist?“ bzw. „Mein Gerät finden“ eingeschaltet", None),
                ("Drittanbietersperre beim Mobilfunkanbieter eingerichtet", "schützt vor Abofallen über die Handyrechnung"),
                ("Router: automatische Updates an, WLAN mit WPA2/WPA3", None),
            ]),
            ("5 · Datensicherung", [
                ("Fotos werden automatisch gesichert", "iCloud bzw. Google Fotos"),
                ("Computer-Sicherung auf externer Festplatte, einmal getestet", "danach Festplatte wieder abziehen"),
            ]),
            ("6 · Familie & Alltag", [
                ("Familien-Codewort vereinbart", "nur merken, nicht aufschreiben! Schützt vor Schockanrufen und KI-Stimmen"),
                ("Benachrichtigung bei jeder Abbuchung in der Banking-App an", None),
                ("Social-Media-Profile auf „privat“ gestellt", None),
            ]),
        ],
        "rules": "<b>Die drei eisernen Regeln</b><br/>"
                 "• <b>Niemals</b> Codes, PIN, TAN oder Passwörter weitergeben, an niemanden, auch nicht an „Bank“ oder „Polizei“.<br/>"
                 "• Wer <b>Druck macht</b>, will betrügen: auflegen und <b>selbst</b> unter der bekannten Nummer zurückrufen.<br/>"
                 "• Links in Mails und SMS <b>nicht anklicken</b>. App öffnen oder Adresse selbst eintippen.",
        "emergency": "<b>Im Notfall</b><br/>"
                     "Karten & Online-Banking sperren: <b>116 116</b>  ·  Polizei: <b>110</b><br/>"
                     "Meine Ansprechperson: _______________________________",
        "footer": "Sicher im Netz – Tipps für IT-Muggel · Stand: Dezember 2026 · privat & nicht-kommerziell · alle Angaben ohne Gewähr",
    },
    "en": {
        "notes": {
            "title": "In an emergency: important numbers",
            "rows": [
                ("Block cards & online banking", ""),
                ("Police / emergency", ""),
                ("My bank (hotline)", ""),
                ("My mobile carrier", ""),
                ("My contact person", ""),
                ("Recovery codes are kept …", ""),
                ("Last reviewed on", ""),
            ],
            "warning": "Do NOT write any passwords, PINs or codes here!",
        },
        "url": BASE_URL + "en/",
        "title": "Safe Online – Checklist",
        "sub": "The most important steps for IT Muggles. Just work through it from top to bottom.",
        "qr": "All guides:",
        "sections": [
            ("1 · Do today: the essentials", [
                ("Changed my e-mail password", "to one I use nowhere else"),
                ("Turned on two-factor protection for my e-mail account", "e-mail is the master key to all your other accounts"),
                ("Checked whether my e-mail address is in a data leak", "haveibeenpwned.com or ilc.hpi.de · only enter your e-mail address, never a password"),
            ]),
            ("2 · Passwords", [
                ("Set up a password manager", "e.g. Bitwarden (all devices) or Apple Passwords (Apple only)"),
                ("Created a master password: long, 4–5 random words", "written on paper and kept safe at home"),
                ("Bank, PayPal and Amazon each have their own password", None),
                ("Never a password twice: gradually replaced old passwords", "the password manager creates new ones at the press of a button"),
            ]),
            ("3 · Two-factor protection", [
                ("Apple ID or Google account", None),
                ("PayPal, Amazon, online banking", None),
                ("WhatsApp: two-step verification", "Settings › Account › Two-step verification"),
                ("Printed the recovery codes", "keep them with your important documents"),
            ]),
            ("4 · Phone, computer & router", [
                ("Automatic updates on: phone, computer and apps", None),
                ("No device without security updates anymore", "e.g. Windows 10 no longer gets them"),
                ("Phone: secure PIN + fingerprint or face", "not 123456, not your birthday"),
                ("\"Find My\" or \"Find My Device\" turned on", None),
                ("Third-party billing blocked at my mobile carrier", "protects against sneaky subscriptions on your phone bill"),
                ("Router: automatic updates on, Wi-Fi with WPA2/WPA3", None),
            ]),
            ("5 · Backups", [
                ("Photos are backed up automatically", "iCloud or Google Photos"),
                ("Computer backed up to an external drive, tested once", "unplug the drive afterwards"),
            ]),
            ("6 · Family & everyday life", [
                ("Agreed on a family code word", "remember it, don't write it down! Protects against shock calls and AI voices"),
                ("Notifications for every payment in my banking app", None),
                ("Social media profiles set to \"private\"", None),
            ]),
        ],
        "rules": "<b>The three iron rules</b><br/>"
                 "• <b>Never</b> share codes, PINs or passwords, with anyone, not even your \"bank\" or the \"police\".<br/>"
                 "• Anyone who <b>pressures</b> you is trying to cheat you: hang up and call back <b>yourself</b> on the number you know.<br/>"
                 "• <b>Don't click</b> links in e-mails and texts. Open the app or type the address yourself.",
        "emergency": "<b>In an emergency</b><br/>"
                     "Block cards & online banking: _______________  ·  Police: _______________<br/>"
                     "My contact person: _______________________________",
        "footer": "Safe Online – Tips for IT Muggles · Updated: December 2026 · private & non-commercial · no guarantee",
    },
    "es": {
        "notes": {
            "title": "En caso de emergencia: números importantes",
            "rows": [
                ("Emergencias", "<b>112</b>"),
                ("Ayuda en ciberseguridad (España)", "<b>017</b>"),
                ("Bloquear tarjetas (mi banco)", ""),
                ("Mi operador de móvil", ""),
                ("Mi persona de contacto", ""),
                ("Los códigos de recuperación están …", ""),
                ("Última revisión", ""),
            ],
            "warning": "¡NO apuntes aquí contraseñas, PIN ni códigos!",
        },
        "url": BASE_URL + "es/",
        "title": "Seguro en Internet – Lista para marcar",
        "sub": "Los pasos más importantes para muggles de la informática. Ve de arriba abajo.",
        "qr": "Todas las guías:",
        "sections": [
            ("1 · Hazlo hoy: lo más importante", [
                ("He cambiado la contraseña de mi correo", "por una que no uso en ningún otro sitio"),
                ("He activado la verificación en dos pasos en mi correo", "el correo es la llave maestra de todas tus cuentas"),
                ("He comprobado si mi correo aparece en una filtración", "haveibeenpwned.com o ilc.hpi.de · escribe solo tu correo, nunca una contraseña"),
            ]),
            ("2 · Contraseñas", [
                ("He instalado un gestor de contraseñas", "p. ej. Bitwarden (todos los dispositivos) o Contraseñas de Apple (solo Apple)"),
                ("Contraseña maestra: larga, 4–5 palabras al azar", "apuntada en papel y guardada en casa en lugar seguro"),
                ("Banco, PayPal y Amazon tienen cada uno su contraseña", None),
                ("Nunca una contraseña dos veces: he ido cambiando las antiguas", "el gestor crea contraseñas nuevas con un solo clic"),
            ]),
            ("3 · Verificación en dos pasos", [
                ("ID de Apple o cuenta de Google", None),
                ("PayPal, Amazon, banca online", None),
                ("WhatsApp: verificación en dos pasos", "Ajustes › Cuenta › Verificación en dos pasos"),
                ("He impreso los códigos de recuperación", "guárdalos con tus documentos importantes"),
            ]),
            ("4 · Móvil, ordenador y router", [
                ("Actualizaciones automáticas: móvil, ordenador y apps", None),
                ("Ningún dispositivo sin actualizaciones de seguridad", "p. ej. Windows 10 ya no las recibe"),
                ("Móvil: PIN seguro + huella o cara", "ni 123456 ni tu cumpleaños"),
                ("„Buscar“ / „Encontrar mi dispositivo“ activado", None),
                ("Servicios de terceros bloqueados en mi operador", "evita suscripciones trampa en la factura del móvil"),
                ("Router: actualizaciones automáticas, Wi-Fi con WPA2/WPA3", None),
            ]),
            ("5 · Copias de seguridad", [
                ("Las fotos se guardan automáticamente", "iCloud o Google Fotos"),
                ("Copia del ordenador en disco externo, probada una vez", "desconecta el disco después"),
            ]),
            ("6 · Familia y día a día", [
                ("Palabra clave familiar acordada", "¡apréndetela, no la apuntes! Protege de llamadas de susto y voces de IA"),
                ("Avisos de cada cargo en la app del banco", None),
                ("Perfiles de redes sociales en „privado“", None),
            ]),
        ],
        "rules": "<b>Las tres reglas de hierro</b><br/>"
                 "• <b>Nunca</b> compartas códigos, PIN ni contraseñas, con nadie, tampoco con el „banco“ o la „policía“.<br/>"
                 "• Quien te <b>mete prisa</b> quiere engañarte: cuelga y llama <b>tú</b> al número que ya conoces.<br/>"
                 "• <b>No pulses</b> enlaces de correos y SMS. Abre la app o escribe tú la dirección.",
        "emergency": "<b>En caso de emergencia</b><br/>"
                     "Emergencias: <b>112</b>  ·  Ayuda en ciberseguridad (España): <b>017</b><br/>"
                     "Bloquear tarjetas (mi banco): ______________  ·  Mi persona de contacto: ______________",
        "footer": "Seguro en Internet · Actualizado: diciembre de 2026 · privado y sin fines comerciales · sin garantía",
    },
}


def build(lang, c):
    out = ROOT / "docs" / lang / "checklist.pdf"

    def on_page(canv, doc):
        canv.saveState()
        canv.setFont("Noto", 7.5)
        canv.setFillColor(GREY)
        canv.drawString(15 * mm, 10.5 * mm, c["footer"])
        canv.drawString(15 * mm, 7 * mm, c["url"])
        canv.drawRightString(A4[0] - 15 * mm, 7 * mm, str(doc.page))
        canv.restoreState()

    doc = SimpleDocTemplate(str(out), pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm,
                            topMargin=12 * mm, bottomMargin=16 * mm,
                            title=c["title"], author="deltahoch3", subject=c["sub"], lang=lang)
    head = Table([[[Paragraph(c["title"], S_TITLE), Spacer(1, 3), Paragraph(c["sub"], S_SUB)],
                   [Paragraph(f"<font color='white' size='7'>{c['qr']}</font>", S_SMALL), qr(c["url"], 20 * mm)]]],
                 colWidths=[None, 24 * mm])
    head.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), TEAL),
        ("BACKGROUND", (1, 0), (1, 0), TEAL),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    # QR-Code auf weißem Grund, damit Handys ihn sicher lesen
    qr_cell = Table([[Paragraph(f"<font size='6.5'>{c['qr']}</font>", S_SMALL)], [qr(c["url"], 20 * mm)]],
                    colWidths=[22 * mm])
    qr_cell.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.white),
                                 ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                                 ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
                                 ("LEFTPADDING", (0, 0), (-1, -1), 1), ("RIGHTPADDING", (0, 0), (-1, -1), 1)]))
    head._cellvalues[0][1] = qr_cell

    story = [head, Spacer(1, 4)]
    for title, items in c["sections"]:
        story.append(section(title, items))
    story += [Spacer(1, 8), box(c["rules"], AMBER_LIGHT), Spacer(1, 8), notes(c)]
    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
    return out


if __name__ == "__main__":
    for lang, c in CONTENT.items():
        print("erstellt:", build(lang, c).relative_to(ROOT))
