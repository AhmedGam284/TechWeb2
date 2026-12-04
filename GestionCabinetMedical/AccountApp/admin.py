from django.contrib import admin

from AppointmentApp.models import Appointment
from .models import Doctor, Patient, Specialty, User


class Appointmentstacked(admin.StackedInline):
    model = Appointment
    extra = 1

class DoctorAdmin(admin.ModelAdmin):
    inlines = [Appointmentstacked]



# Register your models here.
admin.site.register(User)
admin.site.register(Doctor , DoctorAdmin)
admin.site.register(Patient)
admin.site.register(Specialty)
