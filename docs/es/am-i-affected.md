# ¿Me ha afectado? :material-account-search:

Casi cada semana se roban datos de clientes de alguna empresa: correos, contraseñas,
direcciones y a veces datos bancarios. En pocos minutos puedes comprobar si **tus** datos están entre ellos.

!!! danger "Cuidado con los „comprobadores de filtraciones“ falsos"
    Los estafadores crean webs de comprobación falsas para conseguir datos. Usa **solo las webs
    enlazadas aquí** y escribe **solo tu dirección de correo**, **nunca una contraseña**.

## Paso 1: Comprueba tu dirección de correo

| Web | Cómo funciona |
|---|---|
| [**Have I Been Pwned**](https://haveibeenpwned.com/) | En inglés. Escribe tu correo. El resultado aparece al momento: *„Good news“* = no se ha encontrado nada, *„Oh no – pwned!“* = hay coincidencias |
| [**HPI Identity Leak Checker**](https://ilc.hpi.de/) | Del Instituto Hasso Plattner (Universidad de Potsdam, Alemania). Escribe tu correo y pulsa comprobar |

Comprueba **todas** las direcciones de correo que usas, también las antiguas.

!!! info "Sin resultados no significa „seguro“"
    Estas webs solo conocen las filtraciones que se han hecho públicas. Las reglas básicas
    ([una contraseña distinta por cuenta](passwords.md), [verificación en dos pasos](two-factor.md)) siguen valiendo.

## Paso 2: Que tu gestor de contraseñas también lo compruebe

Tu gestor de contraseñas puede comprobar **cuáles de tus contraseñas guardadas** ya han aparecido en una filtración:

=== "Bitwarden"

    En la **app web de Bitwarden**, en **Informes → Informe de filtración de datos**. Es gratis para todos.
    [Guía de Bitwarden](https://bitwarden.com/es-la/help/reports/)

=== "Contraseñas de Apple"

    Abre la app **Contraseñas** → **Seguridad**. Ahí aparecen las contraseñas filtradas,
    repetidas o fáciles de adivinar.

=== "Google"

    Abre la [**Revisión de contraseñas** de Google](https://passwords.google.com/checkup/start) e inicia sesión.
    Muestra las contraseñas filtradas, repetidas y débiles.

## Paso 3: Recibe avisos en el futuro

Have I Been Pwned puede [**avisarte gratis**](https://haveibeenpwned.com/NotifyMe)
en cuanto tu dirección aparezca en una filtración **nueva**. Así no tienes que acordarte tú.

## ¡Hay resultados! ¿Y ahora qué?

Que no cunda el pánico. Sigue este orden:

- [ ] **Cambia la contraseña** del servicio afectado (escribe tú la dirección, no uses enlaces de correos)
- [ ] **Cámbiala también en todos los sitios** donde usabas la misma
- [ ] Activa la [**verificación en dos pasos**](two-factor.md), sobre todo en tu correo
- [ ] **Desconfía todavía más** de correos, SMS y llamadas durante las próximas semanas (mira abajo)
- [ ] Si hay **datos bancarios o de tarjeta** afectados: revisa tus movimientos y, si tienes dudas, llama a tu banco
- [ ] Si hay **datos de tu DNI** afectados: estate atento a cartas sobre contratos o pedidos que no reconozcas

!!! warning "Después de una filtración suele llegar el phishing"
    Con los datos robados, los mensajes de estafa resultan **mucho más creíbles**: usan tu nombre
    real, tu dirección o incluso un pedido real. A menudo se hacen pasar por **ayuda tras la filtración**
    („Confirme ahora sus datos …“). Razón de más para [**no pulsar y comprobarlo tú**](scams.md).

¿Ya te han robado la cuenta? → [**Emergencia – ¿qué hago?**](emergency.md)

## Mantente informado

- [INCIBE – Ciudadanía](https://www.incibe.es/ciudadania): avisos de seguridad y ayuda gratuita en España (teléfono **017**)
- [Have I Been Pwned](https://haveibeenpwned.com/): lista de filtraciones recientes
