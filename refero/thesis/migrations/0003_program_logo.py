from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("thesis", "0002_populate_initial_data"),
    ]

    operations = [
        migrations.AddField(
            model_name="program",
            name="logo",
            field=models.CharField(
                max_length=255,
                blank=True,
                help_text="Relative path under static/ for the program logo",
            ),
        ),
    ]
