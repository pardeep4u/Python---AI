from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def view_user(req):
    return HttpResponse("This is from USERS")

def register(req):
    return render(req,'register.html')