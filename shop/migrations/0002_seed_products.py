from django.db import migrations

PRODUCTS = [
    dict(name="Ascent Light Band", tier="LIGHT", resistance="15-35 LBS", image_url="/static/images/ascent-light.svg", price="28.00", reviews_count=4, sort_order=1),
    dict(name="Ridge Medium Band", tier="MEDIUM", resistance="35-65 LBS", image_url="/static/images/ridge-medium.svg", price="34.00", reviews_count=5, sort_order=2),
    dict(name="Summit Heavy Band", tier="HEAVY", resistance="50-125 LBS", image_url="/static/images/summit-heavy.svg", price="42.00", reviews_count=2, sort_order=3),
    dict(name="Yala Peak Monster Band", tier="ELITE", resistance="75-175 LBS", image_url="/static/images/monster-elite.svg", price="48.00", reviews_count=6, sort_order=4),
]


def seed(apps, schema_editor):
    Product = apps.get_model("shop", "Product")
    for data in PRODUCTS:
        Product.objects.get_or_create(name=data["name"], defaults=data)


def unseed(apps, schema_editor):
    Product = apps.get_model("shop", "Product")
    Product.objects.filter(name__in=[p["name"] for p in PRODUCTS]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("shop", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed, unseed),
    ]
