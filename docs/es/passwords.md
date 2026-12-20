# Contraseñas :material-key-variant:

!!! danger "¡Nunca uses una contraseña dos veces!"
    Es **la regla más importante** de toda esta página. Cada cuenta tiene su
    **propia** contraseña. Lo mejor es **que te la generen**, por ejemplo con Bitwarden.
    [Así se hace](#que-te-generen-las-contrasenas)

## El verdadero problema

El mayor riesgo no son las contraseñas débiles. Es **una misma contraseña para muchas cuentas**.

Continuamente hackean empresas y, entre otras cosas, roban contraseñas. Después los delincuentes
prueban automáticamente esa combinación de correo y contraseña **en cientos de webs distintas**.
Si usas la misma contraseña en todas partes, pierdes de golpe el correo, Amazon y Facebook.

!!! example "Así pasa en la realidad"
    Hace años, Tomás se registró en un pequeño foro de pesca con su correo y su
    „contraseña de siempre“. Hackean el foro y los datos acaban en Internet.

    El programa de los delincuentes prueba la combinación automáticamente en Gmail, Outlook, Amazon y PayPal.
    En su proveedor de correo funciona. Ahora los delincuentes pueden:

    - enviar correos de estafa a todos los contactos de Tomás en su nombre,
    - quedarse con **cualquier otra cuenta** vinculada a ese correo usando „¿Has olvidado tu contraseña?“,
    - leer en secreto todos sus correos.

    Tomás no pulsó nada raro. Solo **repitió una contraseña**.

!!! abstract "Regla de oro"
    **Una cuenta, una contraseña.** Ninguna contraseña se usa dos veces.
    Y la **contraseña del correo** es la más importante de todas. Es la llave maestra
    de todas las demás cuentas.

## ¿Qué es una buena contraseña?

- **Larga es mejor que complicada.** Cuatro palabras al azar son más fuertes que `C0ntr@seña!`
  Ejemplo: `tazadecafe-nube-bicicleta-tulipan`
- **Nada personal:** ni nombres, ni cumpleaños, ni mascotas, ni tu equipo favorito.
  Todo eso suele estar en Facebook.
- **No basta con añadir un número:** un ordenador adivina `Verano2025` → `Verano2026` en segundos.

## El gestor de contraseñas: no vuelvas a memorizar contraseñas

Un gestor de contraseñas es una **caja fuerte digital**. Crea una contraseña fuerte para cada web,
la guarda y la rellena automáticamente. Solo tienes que recordar **una** buena contraseña maestra.

Ventaja extra: también te protege de las webs falsas. En `amaz0n-login.com` **no**
rellenará tu contraseña de Amazon.

| Programa | ¿Para quién? | Precio |
|---|---|---|
| **Bitwarden** | Todos los dispositivos, también mezclados (Windows + iPhone, etc.) | gratis, Premium barato |
| **App „Contraseñas“ de Apple** | Quien solo tiene Apple (iPhone, iPad, Mac) | gratis, ya incluida |
| **Gestor de contraseñas de Google** | Quien usa Android y Chrome | gratis, ya incluido |
| **KeePassXC** | Personas con conocimientos técnicos, sin nube | gratis |

!!! tip "Recomendación"
    Si todos tus dispositivos son de la misma marca, usa el gestor **incluido**.
    Si mezclas dispositivos (p. ej. PC con Windows y iPhone), usa **Bitwarden**.

    :material-arrow-right: [**Comparativa detallada, tutoriales y cambio a Bitwarden**](password-managers.md)

## Que te generen las contraseñas

**No te inventes las contraseñas.** A las personas se nos da mal el azar, a los ordenadores muy bien.

**Lo mejor: directamente en Bitwarden.** La contraseña nueva se guarda al momento y nunca tienes que escribirla:

=== "En el navegador (extensión)"

    1. Al registrarte o iniciar sesión en una web, pulsa en el campo de contraseña.
    2. En la sugerencia de Bitwarden, elige **„Generar contraseña“**.
    3. Bitwarden la rellena y pregunta si quieres guardarla: **sí**.

=== "En la app de Bitwarden"

    1. Pulsa **„Generador“** abajo.
    2. Elige **Contraseña**, longitud de al menos **20**.
    3. **Cópiala** y pégala como contraseña de la nueva entrada.

Bitwarden también tiene un generador gratuito en la web:
[bitwarden.com/password-generator](https://bitwarden.com/password-generator/)

### Generador de contraseñas en esta página

Para momentos puntuales, p. ej. una nueva contraseña del Wi-Fi. La contraseña se crea **solo en tu navegador**.
No se envía ni se guarda nada. (El código es público en GitHub.)

<div id="pwgen"><noscript>El generador necesita JavaScript activado.</noscript></div>

!!! warning "Guárdala enseguida en tu gestor de contraseñas"
    Una contraseña generada solo sirve si la guardas **inmediatamente** en tu gestor de contraseñas.
    Ni en una app de notas, ni en un correo a ti mismo.

### La contraseña maestra

- Larga: p. ej. **4–5 palabras al azar**.
- **No** la uses en ningún otro sitio.
- Puedes **apuntarla en papel** y guardarla en un lugar seguro de casa (p. ej. con tus
  documentos importantes). Una nota en un cajón es más segura que la misma contraseña en todas partes.

## Passkeys (llaves de acceso): entrar sin contraseña

Cada vez más webs (Google, Apple, Amazon, PayPal, …) ofrecen **passkeys**.
Entras simplemente con tu **huella, tu cara o el PIN del móvil**.

- No hay ninguna contraseña que se pueda robar.
- Las passkeys solo funcionan en la web auténtica, nunca en las falsas.

Cuando una web pregunte „¿Crear una passkey?“, di que **sí** sin miedo.

## ¿Me han hackeado ya?

Comprueba si tu correo aparece en alguna filtración de datos conocida:

- [Have I Been Pwned](https://haveibeenpwned.com) (en inglés)

Que aparezca no es motivo de pánico. Solo significa: **cambia la contraseña de esa cuenta**,
y en todos los sitios donde la usabas.

## Lista de comprobación

- [ ] Gestor de contraseñas instalado
- [ ] Contraseña maestra fuerte creada y apuntada en lugar seguro
- [ ] El correo tiene su propia contraseña fuerte (¡la cuenta más importante!)
- [ ] Banco, PayPal y Amazon tienen contraseñas propias
- [ ] Poco a poco, cambiadas todas las demás cuentas
