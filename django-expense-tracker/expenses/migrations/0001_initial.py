from decimal import Decimal
import django.core.validators
import django.utils.timezone
from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name='Expense', fields=[
        ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
        ('title', models.CharField(max_length=120)),
        ('amount', models.DecimalField(decimal_places=2, max_digits=10, validators=[django.core.validators.MinValueValidator(Decimal('0.01'))])),
        ('category', models.CharField(choices=[(x,x) for x in ('Food','Travel','Shopping','Bills','Education','Other')], max_length=20)),
        ('date', models.DateField(default=django.utils.timezone.localdate))
    ], options={'ordering': ['-date','-id'], 'constraints': [models.CheckConstraint(condition=models.Q(amount__gt=0), name='expense_positive_amount')]})]
