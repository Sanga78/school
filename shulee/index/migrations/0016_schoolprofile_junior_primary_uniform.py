from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('index', '0015_settings_leave_notifications'),
    ]

    operations = [
        migrations.AddField(
            model_name='schoolprofile',
            name='junior_primary_uniform',
            field=models.TextField(blank=True, default='Sky-blue sweater and maroon dress or shorts.'),
        ),
    ]
