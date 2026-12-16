# AMG Property Management

Website (Greek/English) and the operations apps (owner console, cleaners, list your property).

Live at https://amgproperties.gr (GitHub Pages, custom domain set by the `CNAME` file).

The estimate form on the home page saves requests to Firestore (`leads`, project `amg-properties`); they appear in the owner console under "Properties to take on".

## Entry routes (for testing)

| Who | Address | Sign in | Register |
|---|---|---|---|
| Property owner | /owner | /owner/?login | /owner |
| Partner (cleaning, plumber, HVAC, electrician, plastering & repairs) | /partner | /partner/?login | /partner/?join |
| System administrator | /admin | Google account on the admin list | — |

The home page has an "Είσοδος στις εφαρμογές" section (#start) with all three, and sign-in buttons next to the owner texts.
