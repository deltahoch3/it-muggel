# Verificación en dos pasos :material-cellphone-key:

## ¿Qué es?

Imagina que tu puerta tiene **dos cerraduras**. La contraseña es la primera llave.
La segunda es algo que **solo tienes tú**, normalmente tu móvil.

Aunque un estafador sepa tu contraseña, **no puede entrar** sin tu móvil.

Otros nombres: *autenticación de dos factores (2FA)*, *verificación en dos pasos*,
*autenticación multifactor (MFA)*.

## ¿Qué cuentas primero?

1. **Correo electrónico** (Gmail, Outlook, iCloud, …). Es la más importante, porque con
   ella se pueden restablecer todas las demás contraseñas.
2. **ID de Apple / cuenta de Google**
3. **PayPal, Amazon, banca online** (en la banca suele ser obligatoria)
4. **WhatsApp, Facebook, Instagram**

## ¿Qué tipo es mejor?

| Método | Cómo funciona | Seguridad |
|---|---|---|
| **Passkey** | Entrar con huella/cara | :star::star::star: El mejor |
| **Confirmar en la app** | El móvil pregunta „¿Eres tú?“ | :star::star::star: Muy bueno, pero **¡confirma solo si estás entrando tú ahora mismo!** |
| **App de autenticación** | La app muestra un código de 6 cifras que cambia cada 30 s | :star::star::star: Muy bueno |
| **Código por SMS** | El código llega por SMS | :star::star: Mejor que nada |

**Apps de autenticación**, por ejemplo: Google Authenticator, Microsoft Authenticator, 2FAS.
Si usas Bitwarden, la app gratuita **Bitwarden Authenticator** va muy bien (con Bitwarden Premium los códigos también funcionan dentro de la caja fuerte de contraseñas).

## Cómo activarla: más o menos igual en todas partes

1. Busca **„Seguridad“** en los ajustes de la cuenta.
2. Activa **„Verificación en dos pasos“** o **„Autenticación de dos factores“**.
3. Sigue las instrucciones (a menudo: escanear un código QR con la app de autenticación).
4. **Imprime o apunta los códigos de recuperación** y guárdalos en un lugar seguro.

!!! warning "¡Los códigos de recuperación son importantes!"
    Si se te rompe o pierdes el móvil, estos códigos son la única forma de volver a entrar
    en tu cuenta. Guárdalos con tus documentos importantes.

!!! danger "Nunca compartas un código"
    Ningún empleado de verdad, ni del banco, ni de la policía, ni de WhatsApp o Microsoft, te pedirá
    **jamás** un código de verificación. Quien lo pide es un estafador. **Siempre.**

    Lo mismo vale para las solicitudes de confirmación en el móvil: si **no estás entrando tú
    ahora mismo**, pulsa **„No / Rechazar“**. Después cambia tu contraseña, porque está claro que alguien la conoce.

## Lista de comprobación

- [ ] Correo: verificación en dos pasos activada
- [ ] ID de Apple / cuenta de Google: activada
- [ ] PayPal / Amazon: activada
- [ ] WhatsApp: Ajustes → Cuenta → Verificación en dos pasos
- [ ] Códigos de recuperación guardados en lugar seguro
