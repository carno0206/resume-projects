from decimal import Decimal
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST, require_http_methods
from .forms import ExpenseForm
from .models import Expense

@require_http_methods(['GET'])
def dashboard(request):
    expenses = Expense.objects.all()
    category = request.GET.get('category', '')
    if category in dict(Expense.CATEGORIES):
        expenses = expenses.filter(category=category)
    else:
        category = ''
    total = expenses.aggregate(total=Sum('amount'))['total'] or Decimal('0.00')
    breakdown = expenses.order_by().values('category').annotate(total=Sum('amount')).order_by('-total')
    return render(request, 'expenses/dashboard.html', {'expenses': expenses, 'total': total, 'breakdown': breakdown, 'category': category, 'categories': Expense.CATEGORIES})

@require_http_methods(['GET', 'POST'])
def expense_form(request, pk=None):
    expense = get_object_or_404(Expense, pk=pk) if pk is not None else None
    form = ExpenseForm(request.POST if request.method == 'POST' else None, instance=expense)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('dashboard')
    return render(request, 'expenses/form.html', {'form': form, 'expense': expense})

@require_POST
def delete_expense(request, pk):
    get_object_or_404(Expense, pk=pk).delete()
    return redirect('dashboard')
