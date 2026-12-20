# Password managers: comparison & switching :material-safe:

## Does Google have a password manager too?

**Yes.** **Google Password Manager** is built into the **Chrome browser** and **Android phones**.
You can also find it at [passwords.google.com](https://passwords.google.com).
Apple has one built in as well: the **Passwords** app on iPhone, iPad and Mac.

But built in doesn't automatically mean "most secure". Here's the comparison.

## Ranking: how secure are they?

What matters:

- **End-to-end encryption:** only you can read your passwords, not even the provider.
- **Independently checked:** outside experts can inspect the code.
- **All devices:** does it work on your phone **and** computer, whatever the brand?

| Rank | Program | Strengths | Weaknesses |
|:---:|---|---|---|
| :first_place: | **Bitwarden** | End-to-end encrypted, code is public (open source) and regularly audited by independent firms, works on **all** devices, free | One more program to set up |
| :second_place: | **Apple Passwords** | End-to-end encrypted (Apple can't look inside), built in, very easy | **Apple devices only** (Windows only via the iCloud app, no Android) |
| :third_place: | **KeePassXC** | Very secure, data stays with you only, rated "no concerns" by Germany's BSI | No automatic sync to your phone, you handle backups yourself. More for tech fans |
| 4 | **Firefox** (built in) | Good according to the BSI, **if a primary password is set** | The primary password is **off** by default. Only usable in Firefox |
| 5 | **Google Password Manager** | Built in, convenient, everywhere on Android and in Chrome | According to the BSI, **without an extra setting** Google could theoretically access the passwords. Usernames are not encrypted |
| :x: | Notes app, Excel, Word, sticky note on the screen | – | Unencrypted or visible to anyone |

!!! info "What does the BSI say?"
    Germany's Federal Office for Information Security (BSI) tested ten password managers in
    December 2025 together with the consumer advice centre of North Rhine-Westphalia
    ([results, in German](https://www.verbraucherzentrale.nrw/node/113439)).
    **Bitwarden and Apple were not included.** The ratings for KeePassXC, Firefox and Google come
    from that test. Bitwarden and Apple are ranked here because both use end-to-end encryption
    and document it openly.

!!! tip "Staying with Google? Then turn on on-device encryption"
    With **on-device encryption**, only your device can decrypt your passwords.
    [Google's instructions](https://support.google.com/accounts/answer/11350823?hl=en).
    **Warning:** This can't be undone. If you forget your Google password, your saved passwords
    are gone. Make sure your recovery phone number and e-mail address are up to date first.

**Our recommendation:** **Bitwarden** for anyone with devices from different makers (e.g. Windows PC + iPhone
or Android + Mac). If you **only use Apple**, **Apple Passwords** is a good choice too.

## Tutorials: step by step

All official guides from the makers.

### Bitwarden

- :material-play-circle: [First steps with Bitwarden](https://bitwarden.com/help/courses/first-steps-with-bitwarden/), a **video course**: create an account, set up your devices
- :material-cellphone: [Set up Bitwarden on your phone](https://bitwarden.com/help/getting-started-mobile/) (iPhone & Android)
- :material-web: [Set up the browser extension](https://bitwarden.com/help/getting-started-browserext/) so passwords fill in automatically on your computer
- :material-dice-multiple: [Bitwarden's password generator](https://bitwarden.com/password-generator/)

### Apple Passwords

- :material-apple: [Use the Passwords app](https://support.apple.com/en-us/120758), an overview for iPhone, iPad and Mac
- :material-book-open-variant: [Passwords User Guide (Mac)](https://support.apple.com/guide/passwords/welcome/mac)

### Google Password Manager

- :material-google: [Save, manage & protect your passwords](https://support.google.com/accounts/answer/6208650?hl=en)
- :material-lock: [Set up on-device encryption](https://support.google.com/accounts/answer/11350823?hl=en)

## Switching to Bitwarden

Have you been saving your passwords with Google, Apple or Firefox? You can take them
**all at once** to Bitwarden. Allow about **half an hour**, ideally on a computer.

!!! danger "Important: the export file is not encrypted!"
    Switching usually creates a file (`.csv`) containing **all your passwords in plain text**.

    - Only do this **on your own computer** at home.
    - **Never** e-mail the file, upload it to a cloud or copy it to a USB stick.
    - **Delete it right after importing** and **empty the trash**.

**Before you start:** [create a Bitwarden account](https://bitwarden.com/help/courses/first-steps-with-bitwarden/)
and install the app or browser extension.

=== "From Google / Chrome"

    **On a computer:**

    1. In Chrome, type into the address bar: `chrome://password-manager/settings`
    2. Next to **"Export passwords"**, click **"Download file"**. Your computer may ask for your
       Windows or Mac password.
    3. Save the file, e.g. on the desktop.
    4. Open the **Bitwarden web app** in your browser, sign in and choose **"Import"**.
    5. Choose **"Chrome (csv)"** as the file format, select the file and **import** it.
    6. **Delete the file and empty the trash.**

    !!! tip "Even easier with the Bitwarden desktop app"
        The Bitwarden app for Windows and Mac (from [bitwarden.com/download](https://bitwarden.com/download/)) can
        **pull the passwords straight from Chrome**, with no file at all. When importing,
        just choose "Import directly from browser".

    [Official Bitwarden guide](https://bitwarden.com/help/import-from-chrome/)

=== "From Apple (iPhone)"

    **From iOS 26 onwards it works directly, without a file:**

    1. Open the **Passwords** app.
    2. Tap **⋯** (Options) at the top, then **"Export Data to Another App"**.
    3. Choose which passwords to transfer (usually: all), then **"Continue"**.
    4. Pick **Bitwarden** as the destination and confirm.
    5. Bitwarden opens. **Confirm** the import there.

    Older iPhones (before iOS 26): update to iOS 26 first, or do the switch from a Mac (next tab).

    [Official Bitwarden guide](https://bitwarden.com/help/import-from-safari/)

=== "From Apple (Mac)"

    1. Open the **Passwords** app and unlock it.
    2. In the menu bar: **File → Export All Passwords to File …**
       ([Apple's guide](https://support.apple.com/guide/passwords/mchl35b12625/mac)).
    3. Confirm and save the file.
    4. Open the **Bitwarden web app** and choose **"Import"**.
    5. Choose the file format **"Safari and macOS (csv)"**, select the file and **import** it.
    6. **Delete the file and empty the trash.**

    [Official Bitwarden guide](https://bitwarden.com/help/import-from-safari/)

=== "From Firefox"

    1. In Firefox, type into the address bar: `about:logins`
    2. Click **⋯** at the top right, then **"Export Passwords …"**.
    3. Save the file.
    4. Open the **Bitwarden web app** and choose **"Import"**.
    5. Choose the file format **"Firefox (csv)"**, select the file and **import** it.
    6. **Delete the file and empty the trash.**

    [Official Bitwarden guide](https://bitwarden.com/help/import-from-firefox/)

### After switching

- [ ] **Try it out:** sign in to 2–3 sites and check that Bitwarden fills in the passwords.
- [ ] **Turn on Bitwarden for autofill:**
    - iPhone: Settings → General → **AutoFill & Passwords** → Bitwarden on
    - Android: Settings → search for **"Autofill"** → choose Bitwarden
- [ ] **Turn off the old password manager** ("Offer to save passwords" off).
  Otherwise new passwords end up in two places again.
- [ ] **Delete the old passwords there** once everything works.
- [ ] **Replace reused passwords:** you can now see all your passwords at a glance. Are any of them
  used more than once? Start with the most important accounts (e-mail, bank, PayPal, Amazon)
  and give each a [new, generated password](passwords.md#let-passwords-be-generated).
