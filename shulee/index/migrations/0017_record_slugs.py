from uuid import uuid4

from django.db import migrations, models
import index.models


MODEL_NAMES = (
    'subject', 'staff', 'bursar', 'staffsubjectassignment', 'student',
    'studentapplication', 'studentclass', 'resultpublication', 'attendance',
    'leaverequest', 'feedback', 'notification', 'schoolevent', 'feepayment',
    'cashpaymentapproval', 'expense', 'uniformitem', 'foodcontribution', 'payslip',
)


def populate_slugs(apps, schema_editor):
    for model_name in MODEL_NAMES:
        model = apps.get_model('index', model_name)
        records = model.objects.using(schema_editor.connection.alias)
        for pk in records.filter(slug__isnull=True).values_list('pk', flat=True).iterator():
            records.filter(pk=pk).update(slug=f's{uuid4().hex}')


class Migration(migrations.Migration):

    dependencies = [
        ('index', '0016_schoolprofile_junior_primary_uniform'),
    ]

    operations = [
        migrations.AddField(
            model_name=model_name,
            name='slug',
            field=models.SlugField(max_length=33, null=True, editable=False),
        )
        for model_name in MODEL_NAMES
    ] + [
        migrations.RunPython(populate_slugs, migrations.RunPython.noop),
    ] + [
        migrations.AlterField(
            model_name=model_name,
            name='slug',
            field=models.SlugField(
                max_length=33, unique=True, default=index.models.new_url_slug, editable=False,
            ),
        )
        for model_name in MODEL_NAMES
    ]
