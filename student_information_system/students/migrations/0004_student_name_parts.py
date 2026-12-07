from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("students", "0003_student_student_id_student_year_level_and_more"),
    ]

    operations = [
        migrations.RenameField(
            model_name="student",
            old_name="name",
            new_name="first_name",
        ),
        migrations.AddField(
            model_name="student",
            name="middle_name",
            field=models.CharField(blank=True, max_length=100, null=True),
        ),
        migrations.AddField(
            model_name="student",
            name="last_name",
            field=models.CharField(default="", max_length=100),
            preserve_default=False,
        ),
    ]
