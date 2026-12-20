# Gestores de contraseñas: comparativa y cambio :material-safe:

## ¿Google también tiene un gestor de contraseñas?

**Sí.** El **Gestor de contraseñas de Google** viene incluido en el **navegador Chrome** y en los **móviles Android**.
También lo encuentras en [passwords.google.com](https://passwords.google.com).
Apple también tiene uno incluido: la app **Contraseñas** en iPhone, iPad y Mac.

Pero que venga incluido no significa que sea „el más seguro“. Aquí tienes la comparativa.

## Ranking: ¿cómo de seguros son?

Lo que importa:

- **Cifrado de extremo a extremo:** solo tú puedes leer tus contraseñas, ni siquiera el proveedor.
- **Revisado por terceros:** expertos independientes pueden comprobar el código.
- **Todos los dispositivos:** ¿funciona en el móvil **y** en el ordenador, sea cual sea la marca?

| Puesto | Programa | Puntos fuertes | Puntos débiles |
|:---:|---|---|---|
| :first_place: | **Bitwarden** | Cifrado de extremo a extremo, código público (código abierto) y auditado regularmente por empresas independientes, funciona en **todos** los dispositivos, gratis | Es un programa más que hay que configurar |
| :second_place: | **Contraseñas de Apple** | Cifrado de extremo a extremo (Apple no puede ver el contenido), ya incluido, muy fácil | **Solo para dispositivos Apple** (Windows solo con la app de iCloud, Android nada) |
| :third_place: | **KeePassXC** | Muy seguro, los datos se quedan solo contigo, valorado „sin reservas“ por el BSI alemán | No se sincroniza solo con el móvil, tú te encargas de las copias. Más para aficionados a la tecnología |
| 4 | **Firefox** (incluido) | Bien según el BSI, **si se ha puesto una contraseña principal** | La contraseña principal viene **desactivada** de fábrica. Solo sirve en Firefox |
| 5 | **Gestor de contraseñas de Google** | Ya incluido, cómodo, presente en Android y en Chrome | Según el BSI, **sin un ajuste adicional** Google podría en teoría acceder a las contraseñas. Los nombres de usuario no se cifran |
| :x: | App de notas, Excel, Word, pósit en la pantalla | – | Sin cifrar o a la vista de cualquiera |

!!! info "¿Qué dice el BSI?"
    La Oficina Federal de Seguridad de la Información de Alemania (BSI) analizó diez gestores de
    contraseñas en diciembre de 2025 junto con la asociación de consumidores de Renania del Norte-Westfalia
    ([resultados, en alemán](https://www.verbraucherzentrale.nrw/node/113439)).
    **Bitwarden y Apple no estaban incluidos.** Las valoraciones de KeePassXC, Firefox y Google
    vienen de ese análisis. Bitwarden y Apple están en el ranking porque ambos usan cifrado de
    extremo a extremo y lo documentan abiertamente.

!!! tip "¿Te quedas con Google? Entonces activa el cifrado en el dispositivo"
    Con el **cifrado en el dispositivo**, solo tu dispositivo puede descifrar las contraseñas.
    [Instrucciones de Google](https://support.google.com/accounts/answer/11350823?hl=es).
    **Atención:** No se puede deshacer. Si olvidas tu contraseña de Google, perderás las
    contraseñas guardadas. Antes, asegúrate de tener al día tu teléfono y correo de recuperación.

**Nuestra recomendación:** **Bitwarden** para quien tenga dispositivos de distintas marcas (p. ej. PC con Windows + iPhone,
o Android + Mac). Si **solo usas Apple**, **Contraseñas de Apple** también es una buena opción.

## Tutoriales paso a paso

Todas son guías oficiales de los fabricantes.

### Bitwarden

- :material-play-circle: [Primeros pasos con Bitwarden](https://bitwarden.com/es-la/help/courses/first-steps-with-bitwarden/), un **curso en vídeo**: crear la cuenta y configurar tus dispositivos
- :material-cellphone: [Configurar Bitwarden en el móvil](https://bitwarden.com/es-la/help/getting-started-mobile/) (iPhone y Android)
- :material-web: [Configurar la extensión del navegador](https://bitwarden.com/es-la/help/getting-started-browserext/) para que las contraseñas se rellenen solas en el ordenador
- :material-dice-multiple: [Generador de contraseñas de Bitwarden](https://bitwarden.com/password-generator/)

### Contraseñas de Apple

- :material-apple: [Usar la app Contraseñas](https://support.apple.com/es-es/120758), resumen para iPhone, iPad y Mac
- :material-book-open-variant: [Manual de uso de Contraseñas (Mac)](https://support.apple.com/es-es/guide/passwords/welcome/mac)

### Gestor de contraseñas de Google

- :material-google: [Guardar, gestionar y proteger tus contraseñas](https://support.google.com/accounts/answer/6208650?hl=es)
- :material-lock: [Configurar el cifrado en el dispositivo](https://support.google.com/accounts/answer/11350823?hl=es)

## Cambiarse a Bitwarden

¿Hasta ahora guardabas tus contraseñas en Google, Apple o Firefox? Puedes llevártelas
**todas de una vez** a Bitwarden. Cuenta con **media hora** más o menos, mejor en el ordenador.

!!! danger "Importante: ¡el archivo exportado no está cifrado!"
    Al cambiar, normalmente se crea un archivo (`.csv`) con **todas tus contraseñas en texto plano**.

    - Hazlo **solo en tu propio ordenador**, en casa.
    - **Nunca** envíes el archivo por correo, ni lo subas a la nube, ni lo copies en un USB.
    - **Bórralo justo después de importarlo** y **vacía la papelera**.

**Antes de empezar:** [crea una cuenta de Bitwarden](https://bitwarden.com/es-la/help/courses/first-steps-with-bitwarden/)
e instala la app o la extensión del navegador.

=== "Desde Google / Chrome"

    **En el ordenador:**

    1. En Chrome, escribe en la barra de direcciones: `chrome://password-manager/settings`
    2. En **„Exportar contraseñas“**, haz clic en **„Descargar archivo“**. Puede que el ordenador te
       pida tu contraseña de Windows o Mac.
    3. Guarda el archivo, p. ej. en el escritorio.
    4. Abre la **app web de Bitwarden** en el navegador, inicia sesión y elige **„Importar“**.
    5. Elige el formato **„Chrome (csv)“**, selecciona el archivo e **impórtalo**.
    6. **Borra el archivo y vacía la papelera.**

    !!! tip "Aún más fácil con la app de escritorio de Bitwarden"
        La app de Bitwarden para Windows y Mac (de [bitwarden.com/download](https://bitwarden.com/download/)) puede
        **traer las contraseñas directamente de Chrome**, sin ningún archivo. Al importar,
        elige „Importar directamente desde el navegador“.

    [Guía oficial de Bitwarden](https://bitwarden.com/es-la/help/import-from-chrome/)

=== "Desde Apple (iPhone)"

    **Desde iOS 26 se hace directamente, sin archivo:**

    1. Abre la app **Contraseñas**.
    2. Pulsa **⋯** (Opciones) arriba y luego **„Exportar datos a otra app“**.
    3. Elige qué contraseñas quieres pasar (normalmente: todas) y pulsa **„Continuar“**.
    4. Elige **Bitwarden** como destino y confirma.
    5. Se abre Bitwarden. **Confirma** allí la importación.

    iPhones más antiguos (antes de iOS 26): actualiza primero a iOS 26, o haz el cambio desde un Mac (siguiente pestaña).

    [Guía oficial de Bitwarden](https://bitwarden.com/es-la/help/import-from-safari/)

=== "Desde Apple (Mac)"

    1. Abre la app **Contraseñas** y desbloquéala.
    2. En la barra de menús: **Archivo → Exportar todas las contraseñas a un archivo …**
       ([guía de Apple](https://support.apple.com/es-es/guide/passwords/mchl35b12625/mac)).
    3. Confirma y guarda el archivo.
    4. Abre la **app web de Bitwarden** y elige **„Importar“**.
    5. Elige el formato **„Safari and macOS (csv)“**, selecciona el archivo e **impórtalo**.
    6. **Borra el archivo y vacía la papelera.**

    [Guía oficial de Bitwarden](https://bitwarden.com/es-la/help/import-from-safari/)

=== "Desde Firefox"

    1. En Firefox, escribe en la barra de direcciones: `about:logins`
    2. Haz clic en **⋯** arriba a la derecha y luego en **„Exportar contraseñas …“**.
    3. Guarda el archivo.
    4. Abre la **app web de Bitwarden** y elige **„Importar“**.
    5. Elige el formato **„Firefox (csv)“**, selecciona el archivo e **impórtalo**.
    6. **Borra el archivo y vacía la papelera.**

    [Guía oficial de Bitwarden](https://bitwarden.com/es-la/help/import-from-firefox/)

### Después del cambio

- [ ] **Pruébalo:** inicia sesión en 2–3 webs y comprueba que Bitwarden rellena las contraseñas.
- [ ] **Activa Bitwarden para el autorrelleno:**
    - iPhone: Ajustes → General → **Autorrelleno y contraseñas** → Bitwarden activado
    - Android: Ajustes → busca **„Autocompletar“** → elige Bitwarden
- [ ] **Desactiva el gestor antiguo** („Ofrecer guardar contraseñas“ desactivado).
  Si no, las contraseñas nuevas volverán a acabar en dos sitios.
- [ ] **Borra allí las contraseñas antiguas** cuando todo funcione.
- [ ] **Sustituye las contraseñas repetidas:** ahora ves todas tus contraseñas de un vistazo. ¿Hay
  alguna que uses varias veces? Empieza por las cuentas más importantes (correo, banco, PayPal,
  Amazon) y dale a cada una una [contraseña nueva generada](passwords.md#que-te-generen-las-contrasenas).
