from decimal import Decimal
from django.test import TestCase
from django.urls import reverse
from .models import Expense

class ExpenseTests(TestCase):
    def setUp(self):
        self.data = {'title': 'Lunch', 'amount': '120.50', 'category': 'Food', 'date': '2026-12-01'}

    def test_create_and_dashboard(self):
        self.assertRedirects(self.client.post(reverse('add'), self.data), reverse('dashboard'))
        self.assertEqual(Expense.objects.get().amount, Decimal('120.50'))
        self.assertContains(self.client.get(reverse('dashboard')), 'Lunch')

    def test_edit_and_delete(self):
        e = Expense.objects.create(**self.data)
        self.assertRedirects(self.client.post(reverse('edit', args=[e.pk]), {**self.data, 'amount': '90.00'}), reverse('dashboard'))
        e.refresh_from_db()
        self.assertEqual(e.amount, Decimal('90.00'))
        self.assertEqual(self.client.get(reverse('delete', args=[e.pk])).status_code, 405)
        self.assertRedirects(self.client.post(reverse('delete', args=[e.pk])), reverse('dashboard'))
        self.assertFalse(Expense.objects.exists())

    def test_invalid_amount(self):
        response = self.client.post(reverse('add'), {**self.data, 'amount': '-1'})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Expense.objects.exists())

    def test_category_filter(self):
        Expense.objects.create(**self.data)
        Expense.objects.create(**{**self.data, 'title': 'Bus fare', 'category': 'Travel', 'amount': '40.00'})
        response = self.client.get(reverse('dashboard'), {'category': 'Travel'})
        self.assertContains(response, 'Bus fare')
        self.assertNotContains(response, 'Lunch')
        self.assertEqual(response.context['total'], Decimal('40.00'))
