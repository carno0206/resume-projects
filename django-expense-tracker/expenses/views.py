import csv
from decimal import Decimal
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST, require_http_methods
from .forms import ExpenseForm
from .models import Expense

@login_required
@require_http_methods(['GET'])
def dashboard(request):
    expenses = Expense.objects.filter(owner=request.user)
    category = request.GET.get('category', '')
    if category in dict(Expense.CATEGORIES):
        expenses = expenses.filter(category=category)
    else:
        category = ''
    total = expenses.aggregate(total=Sum('amount'))['total'] or Decimal('0.00')
    breakdown = expenses.order_by().values('category').annotate(total=Sum('amount')).order_by('-total')
    breakdown = [{**item, 'percent': float(item['total'] / total * 100) if total else 0} for item in breakdown]
    return render(request, 'expenses/dashboard.html', {'expenses': expenses, 'total': total, 'breakdown': breakdown, 'category': category, 'categories': Expense.CATEGORIES})

@login_required
@require_http_methods(['GET', 'POST'])
def expense_form(request, pk=None):
    expense = get_object_or_404(Expense, pk=pk, owner=request.user) if pk is not None else None
    form = ExpenseForm(request.POST if request.method == 'POST' else None, instance=expense)
    if request.method == 'POST' and form.is_valid():
        record = form.save(commit=False)
        record.owner = request.user
        record.save()
        return redirect('dashboard')
    return render(request, 'expenses/form.html', {'form': form, 'expense': expense})

@login_required
@require_POST
def delete_expense(request, pk):
    get_object_or_404(Expense, pk=pk, owner=request.user).delete()
    return redirect('dashboard')

@require_http_methods(['GET', 'POST'])
def register(request):
    form = UserCreationForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('dashboard')
    return render(request, 'registration/register.html', {'form': form})

@login_required
@require_http_methods(['GET'])
def export_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="expenses.csv"'
    writer = csv.writer(response)
    writer.writerow(['Title', 'Category', 'Date', 'Amount'])
    for expense in Expense.objects.filter(owner=request.user):
        title = expense.title
        if title.lstrip().startswith(('=', '+', '-', '@')) or title.startswith(('\t', '\r', '\n')):
            title = "'" + title
        writer.writerow([title, expense.category, expense.date, expense.amount])
    return response
