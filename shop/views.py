from django.shortcuts import render
from . models import *

def home(request):
    return render(request, 'shop/index.html')

def register(request):
    return render(request, 'shop/register.html')

def collections(request):
    #catagory = catagory.objects.filter(status=0)

    catagory = catagory.objects.filter(status=0)
    # Trying to use `catagory` outside the condition where it may not be defined
    print(catagory)
    return render(request, 'shop/collections.html',{"catagory":catagory})