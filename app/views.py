from django.shortcuts import redirect, render
from django.views.generic import ListView, View
from django.contrib.auth.models import User

from app.forms import RegistrationForm
from app.models import *


class ItemListView(ListView):
    model = Item
    context_object_name = 'items'
    template_name = 'items.html'


class OrderListView(ListView):
    model = Order
    context_object_name = 'orders'
    template_name = 'orders.html'


class RegistrationView(View):
    def get(self, request):
        return render(request, 'registration.html', {'form': RegistrationForm()})
    
    def post(self, request):
        form = RegistrationForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            last_name = form.cleaned_data['last_name']

            user = User.objects.create_user(username=username, 
                                            password=password, 
                                            last_name=last_name)
            
            redirect('items')

        return render(request, 'registration.html', {'form': form})