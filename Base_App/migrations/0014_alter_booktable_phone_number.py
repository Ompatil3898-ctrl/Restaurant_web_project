from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("Base_App", "0013_alter_items_image"),
    ]

    operations = [
        migrations.AlterField(
            model_name="booktable",
            name="Phone_number",
            field=models.CharField(max_length=10),
        ),
    ]
