from django import forms
from .models import Expense

class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = ['title', 'amount', 'category', 'date']
        widgets = {'date': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'), 'amount': forms.NumberInput(attrs={'min': '0.01', 'step': '0.01'})}
