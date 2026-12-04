from django.http import HttpResponse
from django.shortcuts import render

from AccountApp.models import Doctor

# Create your views here.
#CRUD


#function base template
def home(request):
    return HttpResponse('<h1>Welcome to the Account App</h1>')

def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'Account/doctor_list.html', {'doctors': doctors})

