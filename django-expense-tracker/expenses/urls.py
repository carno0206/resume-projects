from django.urls import path
from . import views
urlpatterns = [path('export/', views.export_csv, name='export'), path('', views.dashboard, name='dashboard'), path('add/', views.expense_form, name='add'), path('<int:pk>/edit/', views.expense_form, name='edit'), path('<int:pk>/delete/', views.delete_expense, name='delete')]
