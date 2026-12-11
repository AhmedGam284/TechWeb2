from django.urls import path
from . import views

urlpatterns = [
    #path(route, views.method, name)
    path('home/<str:classe>', views.home, name='accountapp_home'),
    path('doctors/', views.doctor_list, name='doctor_list'),
    path('doctorLV/', views.doctorListView.as_view(), name='accountapp_doctor'),
    path('doctor/<int:doctor_id>/', views.doctorDetails, name='accountapp_doctorDetails'),
    path('doctorCV/', views.createDoctorView.as_view(), name='accountapp_createDoctor'),
    path('doctorDV/<int:pk>/', views.doctorDetailsView.as_view(), name='accountapp_doctorDetailsView'),
]