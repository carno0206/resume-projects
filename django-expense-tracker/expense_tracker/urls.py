from django.urls import include, path
from django.contrib.auth import views as auth_views
from expenses.views import register
urlpatterns = [
    path('accounts/login/', auth_views.LoginView.as_view(), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('accounts/register/', register, name='register'),
    path('', include('expenses.urls')),
]
