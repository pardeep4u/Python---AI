from django.urls import path
from . import views

urlpatterns = [
    path('user/',views.view_user),
    path('register/',views.register),
] 