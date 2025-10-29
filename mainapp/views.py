from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Product
# Create your views here.
def home(request):
    return render(request, 'index.html')

def hours(request):
    return render(request, 'hours.html')

def contact(request):
    return render(request, 'contact.html')

class ProductListView(ListView):
    model = Product
    template_name = 'mainapp/product_list.html'

class ProductDetailView(DetailView):
    model = Product
    template_name = 'mainapp/product_detail.html'

class ProductCreateView(CreateView):
    model = Product
    fields = ['name', 'price', 'description']
    template_name = 'mainapp/product_form.html'
    success_url = reverse_lazy('product-list')

class ProductUpdateView(UpdateView):
    model = Product
    fields = ['name', 'price', 'description']
    template_name = 'mainapp/product_form.html'
    success_url = reverse_lazy('product-list')

class ProductDeleteView(DeleteView):
    model = Product
    template_name = 'mainapp/product_confirm_delete.html'
    success_url = reverse_lazy('product-list')
