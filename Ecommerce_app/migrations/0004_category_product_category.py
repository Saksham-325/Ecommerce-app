from django.db import migrations, models
import django.db.models.deletion


def assign_uncategorized_category(apps, schema_editor):
    Category = apps.get_model("Ecommerce_app", "Category")
    Product = apps.get_model("Ecommerce_app", "Product")
    database = schema_editor.connection.alias

    category, _ = Category.objects.using(database).get_or_create(
        cname="Uncategorized"
    )
    Product.objects.using(database).filter(category__isnull=True).update(
        category_id=category.pk
    )


class Migration(migrations.Migration):

    dependencies = [
        ("Ecommerce_app", "0003_order_payment_status_reference"),
    ]

    operations = [
        migrations.CreateModel(
            name="Category",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("cname", models.CharField(max_length=200)),
            ],
        ),
        migrations.AddField(
            model_name="product",
            name="category",
            field=models.ForeignKey(
                null=True,
                on_delete=django.db.models.deletion.CASCADE,
                to="Ecommerce_app.category",
            ),
        ),
        migrations.RunPython(
            assign_uncategorized_category,
            migrations.RunPython.noop,
        ),
        migrations.AlterField(
            model_name="product",
            name="category",
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                to="Ecommerce_app.category",
            ),
        ),
    ]