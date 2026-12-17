from django.urls import path, register_converter
from bson import ObjectId
from bson.errors import InvalidId
from . import views
class ObjectIdConverter:
    regex = '[0-9a-fA-F]{24}'

    def to_python(self, value):
        try:
            return ObjectId(value)
        except InvalidId as exc:
            raise ValueError('Invalid ObjectId') from exc

    def to_url(self, value):
        return str(value)

register_converter(ObjectIdConverter, 'objectid')

urlpatterns = [path('export/', views.export_csv, name='export'), path('', views.dashboard, name='dashboard'), path('add/', views.expense_form, name='add'), path('<objectid:pk>/edit/', views.expense_form, name='edit'), path('<objectid:pk>/delete/', views.delete_expense, name='delete')]
