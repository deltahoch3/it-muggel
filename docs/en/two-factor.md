# Two-factor protection :material-cellphone-key:

## What is it?

Imagine your front door has **two locks**. Your password is the first key.
The second is something **only you have**, usually your phone.

Even if a scammer knows your password, they **can't get in** without your phone.

Other names for it: *two-factor authentication (2FA)*, *two-step verification*,
*multi-factor authentication (MFA)*.

## Which accounts first?

1. **E-mail** (Gmail, Outlook, iCloud, …). This is the most important one, because it
   can be used to reset all your other passwords.
2. **Apple ID / Google account**
3. **PayPal, Amazon, online banking** (usually already mandatory for banking)
4. **WhatsApp, Facebook, Instagram**

## Which kind is best?

| Method | How it works | Security |
|---|---|---|
| **Passkey** | Sign in with fingerprint/face | :star::star::star: Best |
| **Confirm in the app** | Your phone asks "Is this you?" | :star::star::star: Very good, but **only approve if you're signing in right now!** |
| **Authenticator app** | App shows a 6-digit code that changes every 30 sec. | :star::star::star: Very good |
| **SMS code** | Code arrives by text | :star::star: Better than nothing |

**Authenticator apps**, for example: Google Authenticator, Microsoft Authenticator, 2FAS.
If you use Bitwarden, the free **Bitwarden Authenticator** app works well (with Bitwarden Premium the codes also work right inside the password vault).

## Setting it up: roughly the same everywhere

1. Look for **"Security"** in the account settings.
2. Turn on **"Two-factor"** or **"Two-step verification"**.
3. Follow the instructions (often: scan a QR code with the authenticator app).
4. **Print or write down the recovery codes** (backup codes) and keep them safe.

!!! warning "The recovery codes matter!"
    If your phone breaks or gets lost, these codes are your only way back into your
    account. Keep them with your important documents.

!!! danger "Never share a code"
    No real employee, whether from a bank, the police, WhatsApp or Microsoft, will **ever** ask
    you for a verification code. Anyone who asks is a scammer. **Always.**

    The same goes for approval requests on your phone: if you're **not signing in yourself
    right now**, tap **"No / Deny"**. Then change your password, because someone clearly knows it.

## Checklist

- [ ] E-mail account: two-factor on
- [ ] Apple ID / Google account: two-factor on
- [ ] PayPal / Amazon: two-factor on
- [ ] WhatsApp: Settings → Account → Two-step verification
- [ ] Recovery codes stored safely
