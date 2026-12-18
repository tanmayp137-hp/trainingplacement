from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import MenuItem, Order
from .forms import MenuItemForm, OrderForm


# --- Menu Item Views ---
class MenuItemListView(ListView):
    model = MenuItem
    template_name = 'cafe/menu_list.html'
    context_object_name = 'items'


class MenuItemCreateView(CreateView):
    model = MenuItem
    form_class = MenuItemForm
    template_name = 'cafe/menu_form.html'
    success_url = reverse_lazy('menu_list')


class MenuItemUpdateView(UpdateView):
    model = MenuItem
    form_class = MenuItemForm
    template_name = 'cafe/menu_form.html'
    success_url = reverse_lazy('menu_list')


class MenuItemDeleteView(DeleteView):
    model = MenuItem
    template_name = 'cafe/confirm_delete.html'
    success_url = reverse_lazy('menu_list')


# --- Order Views ---
class OrderListView(ListView):
    model = Order
    template_name = 'cafe/order_list.html'
    context_object_name = 'orders'
    ordering = ['-created_at']


class OrderCreateView(CreateView):
    model = Order
    form_class = OrderForm
    template_name = 'cafe/order_form.html'
    success_url = reverse_lazy('order_list')


class OrderDeleteView(DeleteView):
    model = Order
    template_name = 'cafe/confirm_delete.html'
    success_url = reverse_lazy('order_list')
