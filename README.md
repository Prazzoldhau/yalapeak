# Yala Peak

Django project for the Yala Peak resistance-band storefront. The homepage design
(`shop/templates/shop/home.html`) was supplied as a ready-made Django template
(it already used `{% load static %}`, `{% url 'home' %}`, `{% for product in
products %}` and `{% csrf_token %}`) and is wired up here to a real `Product`
model instead of static placeholder markup.

## What's here

- `config/` - project settings, root URLconf.
- `shop/` - the app: `Product`, `Order` and `OrderItem` models, views/urls for the
  homepage, cart and checkout, admin registration, and the templates (a shared
  `base.html` holds the nav/CSS variables so `home.html`/`cart.html`/`checkout.html`/
  `order_confirmation.html` all match without copy-pasting the stylesheet).
- `static/images/` - placeholder product SVGs for the seeded products.

## What works right now

- **Catalogue**: the homepage lists active products from the database. Four
  starter products are seeded by a data migration (`shop/migrations/0002_seed_products.py`)
  so it isn't empty on first run; add/edit real ones at `/admin/`.
- **Cart**: session-based, no account needed. "Quick Add" on the homepage,
  `/cart/` to see line items, change quantity, or remove something.
- **Checkout**: `/checkout/` takes name, phone, delivery address and a payment
  method (Cash on Delivery or Bank Transfer), then creates an `Order` with
  `OrderItem` rows that snapshot each product's name and price at the time of
  purchase - so a later price change or deleted product never rewrites what was
  actually ordered. There's no payment gateway integration: every order lands as
  `Pending` in `/admin/` for the shop to confirm by phone and arrange payment/
  delivery manually. `/order/<order_number>/` is the confirmation page shown
  right after checkout.

## Not built yet

The `Shop`/`Resistance Guide`/`Our Story`/`Technology`/`Community` nav links and
the account icon are placeholders from the original design, not wired to
anything. No customer accounts or order-status emails/SMS either - order
follow-up is manual, by phone, which is what the Cash on Delivery / Bank
Transfer checkout was built for.

## Environment variables

None are required for local development - sensible defaults (sqlite, `DEBUG=True`)
apply if you set nothing. In production, set:

| Variable | Purpose | Example |
|---|---|---|
| `SECRET_KEY` | Django's cryptographic key | a long random string |
| `DEBUG` | Detailed error pages when `True` | `False` in production |
| `ALLOWED_HOSTS` | Comma-separated domains | `yalapeak.com` |
| `CSRF_TRUSTED_ORIGINS` | Comma-separated, with `https://` | `https://yalapeak.com` |
| `SECURE_SSL` | HTTPS-only cookies/redirect | `True` once the domain's SSL is confirmed working |
| `DB_ENGINE` | Set to `mysql` to switch off sqlite | `mysql` |
| `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` | MySQL connection (only read when `DB_ENGINE=mysql`) | `yalapeak` / `yalapeak` / ... / `localhost` / `3306` |

## Running locally

```
python -m venv .venv
.venv/Scripts/activate      # or source .venv/bin/activate on macOS/Linux
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # to manage products/orders at /admin/
python manage.py runserver
```

## Deploying to cPanel (shared hosting)

Same approach as soap-sajhya: cPanel's **Setup Python App** (Phusion Passenger). Needs
Python 3.10+.

1. **Create a MySQL database and user for this app** (cPanel -> MySQL(R) Databases) -
   separate from any database used by another app on the account. Note the real
   names cPanel gives them (it prefixes both with the account username).
2. **Clone the repo directly under the home directory**, not inside `repositories/`:
   - Git(TM) Version Control -> Create -> Clone URL `https://github.com/Prazzoldhau/yalapeak.git`
     -> Repository Path `yalapeak`.
3. **Fix the folder permission right away** - cloning can leave the top folder
   `700`, which breaks Passenger's app-type detection:
   ```
   chmod 755 /home2/<user>/yalapeak
   ```
4. **Setup Python App -> Create Application**: Application root `yalapeak`,
   Application URL `yalapeak.com` (or whatever domain/subdomain this gets),
   Startup file `passenger_wsgi.py`, Entry point `application`.
5. **Add the environment variables** from the table above (use the real MySQL
   name/user from step 1, `DB_ENGINE=mysql`, `ALLOWED_HOSTS=yalapeak.com`,
   `CSRF_TRUSTED_ORIGINS=https://yalapeak.com`, `DEBUG=False`).
6. **Install and migrate**, in that app's own "enter the virtualenv" terminal command:
   ```
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py collectstatic --noinput
   ```
7. **Restart the app**, then open the domain. If it only shows a bare directory
   listing, Passenger isn't routing at all (check the folder permission from
   step 3); if it's a 500, check that `pip install` actually ran in *this* app's
   own virtualenv and check `<app root>/stderr.log` for the traceback.
8. Once the domain's SSL certificate is confirmed working, set `SECURE_SSL=True`
   and restart again.
