from decimal import Decimal
from django.contrib.auth import get_user_model
from django.test import TransactionTestCase
from django.urls import reverse
from .models import Expense

class ExpenseTests(TransactionTestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username='alice', password='a-test-password')
        self.client.force_login(self.user)
        self.data = {'title': 'Lunch', 'amount': '120.50', 'category': 'Food', 'date': '2026-12-01'}

    def test_create_and_dashboard(self):
        self.assertRedirects(self.client.post(reverse('add'), self.data), reverse('dashboard'))
        self.assertEqual(Expense.objects.get().amount, Decimal('120.50'))
        self.assertContains(self.client.get(reverse('dashboard')), 'Lunch')

    def test_edit_and_delete(self):
        e = Expense.objects.create(owner=self.user, **self.data)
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
        Expense.objects.create(owner=self.user, **self.data)
        Expense.objects.create(owner=self.user, **{**self.data, 'title': 'Bus fare', 'category': 'Travel', 'amount': '40.00'})
        response = self.client.get(reverse('dashboard'), {'category': 'Travel'})
        self.assertContains(response, 'Bus fare')
        self.assertNotContains(response, 'Lunch')
        self.assertEqual(response.context['total'], Decimal('40.00'))

    def test_private_expenses(self):
        other = get_user_model().objects.create_user(username='bob')
        secret = Expense.objects.create(owner=other, **{**self.data, 'title': 'Private record'})
        self.assertNotContains(self.client.get(reverse('dashboard')), 'Private record')
        self.assertEqual(self.client.get(reverse('edit', args=[secret.pk])).status_code, 404)
        self.assertEqual(self.client.post(reverse('delete', args=[secret.pk])).status_code, 404)
        self.assertNotContains(self.client.get(reverse('export')), 'Private record')
        self.client.logout()
        self.assertEqual(self.client.get(reverse('dashboard')).status_code, 302)

    def test_export(self):
        Expense.objects.create(owner=self.user, **self.data)
        response = self.client.get(reverse('export'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Lunch')

    def test_invalid_object_id(self):
        self.assertEqual(self.client.get('/not-an-id/edit/').status_code, 404)

    def test_mongo_object_id(self):
        from bson import ObjectId
        expense = Expense.objects.create(owner=self.user, **self.data)
        self.assertIsInstance(expense.pk, ObjectId)
