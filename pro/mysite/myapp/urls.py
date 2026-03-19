from django.urls import path
from . import views

urlpatterns = [
    path('main',views.index),
    path('item/',views.item),
    path('<int:id>/',views.item_details),
] 