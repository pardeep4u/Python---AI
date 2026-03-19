from django.shortcuts import render
from django.http import HttpResponse
from .models import Items

# Create your views here.
def index(request):
    item_list = Items.objects.all()
    context = {
        "item_list": item_list
    }
    return render(request,'index.html',context)

def item_details(req,id):
    item = Items.objects.get(id=id)
    context = {
        "item": item
    }
    return render(req,"details.html",context)

def item(req):
    return HttpResponse('This is an item view')