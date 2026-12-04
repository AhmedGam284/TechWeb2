from django.urls import path
from . import views

urlpatterns = [
    #path(route, views.method, name)
    path('home/', views.home, name='home'),
    path('doctors/', views.doctor_list, name='doctor_list'),
]