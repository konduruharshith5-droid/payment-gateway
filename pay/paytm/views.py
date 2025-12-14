from django.shortcuts import render
from django.http import HttpResponse
from .models import product

# Create your views here.

def index(request):
    param = product.objects.all()
    return render(request, 'index.html',{'param':param})

def checkout(request):
    return render(request, 'checkout.html')