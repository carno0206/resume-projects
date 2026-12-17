from decimal import Decimal
from django.core.validators import MinValueValidator
from django.db import models
from django.conf import settings
from django.utils import timezone

class Expense(models.Model):
    CATEGORIES = [(x, x) for x in ('Food', 'Travel', 'Shopping', 'Bills', 'Education', 'Other')]
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)
    title = models.CharField(max_length=120)
    amount = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    category = models.CharField(max_length=20, choices=CATEGORIES)
    date = models.DateField(default=timezone.localdate)

    class Meta:
        ordering = ['-date', '-id']
        constraints = [models.CheckConstraint(condition=models.Q(amount__gt=0), name='expense_positive_amount')]

    def __str__(self):
        return self.title
