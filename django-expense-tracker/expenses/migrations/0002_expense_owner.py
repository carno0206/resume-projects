from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    dependencies = [('expenses', '0001_initial'), migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [migrations.AddField(
        model_name='expense', name='owner',
        field=models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True,
                                on_delete=django.db.models.deletion.CASCADE),
    )]
