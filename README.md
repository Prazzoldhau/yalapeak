# Yala Peak

Django project for the Yala Peak resistance-band storefront. The homepage design
(`shop/templates/shop/home.html`) was supplied as a ready-made Django template
(it already used `{% load static %}`, `{% url 'home' %}`, `{% for product in
products %}` and `{% csrf_token %}`) and is wired up here to a real `Product`
model instead of static placeholder markup.

## What's here

- `config/` - project settings, root URLconf.
- `shop/` - the single app so far: a `Product` model (name, tier, resistance,
  image, price, review count), the `home` view/template, and admin registration.
  Four starter products are seeded by a data migration (`shop/migrations/0002_seed_products.py`)
  so the homepage isn't empty on first run; replace/add to them via `/admin/`.
- `static/images/` - placeholder product SVGs for the seeded products.

## Running locally

```
python -m venv .venv
.venv/Scripts/activate      # or source .venv/bin/activate on macOS/Linux
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # to manage products at /admin/
python manage.py runserver
```

## Not built yet

The product grid, nav and cart icon render from real data, but there's no
cart/checkout flow - the "Quick Add" buttons and `Shop`/`Resistance Guide`/`Our
Story`/`Technology`/`Community` nav links are placeholders from the original
design, not wired to anything yet.
