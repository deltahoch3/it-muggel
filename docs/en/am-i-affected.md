# Am I affected? :material-account-search:

Almost every week, customer data is stolen from some company: e-mail addresses, passwords,
addresses, sometimes bank details. You can check in a few minutes whether **your** data is included.

!!! danger "Beware of fake \"leak checkers\""
    Scammers build fake checking sites to collect data. **Only use the sites linked here**,
    and only enter **your e-mail address**, **never a password**.

## Step 1: Check your e-mail address

| Site | How it works |
|---|---|
| [**Have I Been Pwned**](https://haveibeenpwned.com/) | Enter your e-mail address. The result appears right away: *"Good news"* = nothing found, *"Oh no – pwned!"* = found |
| [**HPI Identity Leak Checker**](https://ilc.hpi.de/) | Run by the Hasso Plattner Institute (University of Potsdam, Germany). Enter your e-mail address and click check |

Check **every** e-mail address you use, including old ones.

!!! info "No match doesn't mean \"safe\""
    These sites only know about leaks that have become public. The basic rules
    ([a unique password per account](passwords.md), [two-factor protection](two-factor.md)) still apply.

## Step 2: Let your password manager check too

Your password manager can check **which of your saved passwords** have already appeared in a leak:

=== "Bitwarden"

    In the **Bitwarden web app** under **Reports → Data breach report**. It's free for everyone.
    [Bitwarden's guide](https://bitwarden.com/help/reports/)

=== "Apple Passwords"

    Open the **Passwords** app → **Security**. It lists passwords that appeared in a data leak,
    are reused or are easy to guess.

=== "Google"

    Open Google's [**Password Checkup**](https://passwords.google.com/checkup/start) and sign in.
    It shows compromised, reused and weak passwords.

## Step 3: Get notified in the future

Have I Been Pwned can [**notify you for free**](https://haveibeenpwned.com/NotifyMe)
as soon as your address shows up in a **new** leak, so you don't have to remember to check.

## It found something! What now?

Don't panic. Work through this list:

- [ ] **Change the password** at the affected service (type the address yourself, don't use a link from an e-mail)
- [ ] **Change it everywhere else** you used the same password
- [ ] Turn on [**two-factor protection**](two-factor.md), especially for your e-mail account
- [ ] **Be extra suspicious** of e-mails, texts and calls in the coming weeks (see below)
- [ ] If **bank or card details** were affected: check your statements, call your bank if in doubt
- [ ] If **ID details** were affected: watch out for letters about contracts or orders you don't recognise

!!! warning "Phishing often follows a leak"
    Stolen data makes scam messages **much more believable**: they use your real name, your
    address or even a real order. They often even pose as **help after the data leak**
    ("Confirm your details now …"). All the more reason to [**not click, check for yourself**](scams.md).

Account already taken over? → [**Emergency – what now?**](emergency.md)

## Stay informed

- [Have I Been Pwned](https://haveibeenpwned.com/): list of recent breaches
- [Watchlist Internet](https://www.watchlist-internet.at/): warnings about scams and fake shops (Austrian, in German)
