# Passwords :material-key-variant:

!!! danger "Never use a password twice!"
    This is **the most important rule** on this whole page. Every account gets its
    **own** password. Best of all, **let it be generated** for you, for example by Bitwarden.
    [Here's how](#let-passwords-be-generated)

## The real problem

The biggest risk isn't weak passwords. It's **one password for many accounts**.

Companies get hacked all the time, and passwords get stolen along with everything else. Criminals then
automatically try that e-mail + password combination **on hundreds of other sites**.
If you use the same password everywhere, you lose your e-mail, Amazon and Facebook in one go.

!!! example "How it really happens"
    Years ago, Tom signed up for a small online fishing forum with his e-mail address and
    his "usual password". The forum gets hacked and the data ends up online.

    The criminals' software automatically tries the combination at Gmail, Outlook, Amazon and PayPal.
    It works at his e-mail provider. Now the criminals can:

    - send scam e-mails to all of Tom's contacts in his name,
    - take over **any other account** linked to that e-mail address via "Forgot password",
    - quietly read all his e-mail.

    Tom didn't click anything wrong. He just **reused one password**.

!!! abstract "Rule of thumb"
    **One account, one password.** No password is ever used twice.
    And your **e-mail password** is the most important of all. It's the master key
    to every other account.

## What makes a good password?

- **Long beats complicated.** Four random words are stronger than `P@ssw0rd!`
  Example: `coffeecup-cloud-bicycle-tulip`
- **Nothing personal:** no names, birthdays, pets or favourite teams.
  People can often find these on Facebook.
- **Don't just add a number:** a computer guesses `Summer2025` → `Summer2026` in seconds.

## The password manager: never memorise passwords again

A password manager is a **digital safe**. It creates a strong password for every site,
stores it and fills it in automatically. You only need to remember **one** good master password.

Nice side effect: it protects you against fakes too. On `amaz0n-login.com` it will **not**
fill in your Amazon password.

| Program | Who is it for? | Cost |
|---|---|---|
| **Bitwarden** | All devices, also mixed (Windows + iPhone etc.) | free, cheap premium |
| **Apple "Passwords" app** | Apple-only households (iPhone, iPad, Mac) | free, built in |
| **Google Password Manager** | Android and Chrome users | free, built in |
| **KeePassXC** | Tech-savvy people, no cloud | free |

!!! tip "Recommendation"
    If all your devices are from one maker, use the **built-in** password manager.
    If you mix devices (e.g. Windows PC and iPhone), use **Bitwarden**.

    :material-arrow-right: [**Detailed comparison, tutorials and switching to Bitwarden**](password-managers.md)

## Let passwords be generated

**Don't make up passwords yourself.** Humans are bad at randomness, computers are good at it.

**Best: directly in Bitwarden.** The new password is saved right away, and you never have to type it:

=== "In the browser (extension)"

    1. Click the password field when signing up or logging in on a website.
    2. In Bitwarden's suggestion, choose **"Generate password"**.
    3. Bitwarden fills it in and asks whether to save it: **yes**.

=== "In the Bitwarden app"

    1. Tap **"Generator"** at the bottom.
    2. Choose **Password**, length at least **20**.
    3. **Copy** it and paste it as the password of the new entry.

Bitwarden also has a free generator on the web:
[bitwarden.com/password-generator](https://bitwarden.com/password-generator/)

### Password generator on this page

For quick needs, e.g. a new Wi-Fi password. The password is created **only in your browser**.
Nothing is sent or stored. (The code is public on GitHub.)

<div id="pwgen"><noscript>The generator needs JavaScript to be enabled.</noscript></div>

!!! warning "Save it in your password manager right away"
    A generated password is only useful if you save it in your password manager **immediately**.
    Not in a notes app, not in an e-mail to yourself.

### The master password

- Long: e.g. **4–5 random words**.
- **Never** use it anywhere else.
- It's fine to write it **on paper** and keep it safe at home (e.g. with your important
  documents). A note in a drawer is safer than the same password everywhere.

## Passkeys: signing in without a password

More and more sites (Google, Apple, Amazon, PayPal, …) offer **passkeys**.
You simply sign in with your **fingerprint, face or phone PIN**.

- There's no password that can be stolen or phished.
- Passkeys only work on the real site, never on fakes.

When a site asks "Create a passkey?", go ahead and say **yes**.

## Have I already been hacked?

Check whether your e-mail address appears in a known data breach:

- [Have I Been Pwned](https://haveibeenpwned.com)
- [HPI Identity Leak Checker](https://sec.hpi.de/ilc/?lang=en) (Hasso Plattner Institute)

A hit is no reason to panic. It just means: **change the password for that account**, and
everywhere else you used it.

## Checklist

- [ ] Password manager set up
- [ ] Strong master password created and safely written down
- [ ] E-mail account has its own strong password (the most important account!)
- [ ] Bank, PayPal and Amazon have their own passwords
- [ ] Gradually switched all other accounts
