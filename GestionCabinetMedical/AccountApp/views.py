from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, render
from django.views.generic import CreateView, ListView, DetailView

from AccountApp.models import Doctor

# Create your views here.
#CRUD


#function base template
def home(request, classe):
    return HttpResponse(f'<h1>Welcome to the Account App {classe}</h1>')

def doctor_list(request):
    #doctors = Doctor.objects.all()
    #return render(request, 'Account/doctor_list.html', {'doctors': doctors})
    doctorList=Doctor.objects.all()
    context = {
        'doctors': doctorList
    }
    return render(request, 'Account/doctor_list.html', context)

class doctorListView(ListView):
    model=Doctor
    template_name='Account/doctor_list.html'
    context_object_name='doctors'

def doctorDetails(request,doctor_id):
    # try:
    #     doctor=Doctor.object.get(pk=doctor_id)
    # except doctor.DoesNotExist:
    #     raise Http404('doctor inexixtant')
    doctor=get_object_or_404(Doctor,pk=doctor_id)
    context={
        'doctor':doctor,
        'rdvs':doctor.Appointments.select_related('patient')
    }
    return render(request,'Account/doctor_details.html',context)

class doctorDetailsView(DetailView):
    model = Doctor
    template_name = 'Account/doctor_details.html'
    context_object_name = 'doctor'

class createDoctorView(CreateView):
    model = Doctor
    template_name = 'Account/doctor_form.html'
    fields = ['first_name', 'last_name', 'email', 'license_number', 'phone', 'specialities']

