from django.urls import path
from django.contrib.auth import views

from app.views import *


urlpatterns = [
    path('login/', views.LoginView.as_view(), name='login'),
    path('logout/', views.LogoutView.as_view(), name='logout'), 
    path('items/', ItemListView.as_view(), name='items'), 
    path('registration/', RegistrationView.as_view(), name='registration'), 
    path('orders/', OrderListView.as_view(), name='orders')
]