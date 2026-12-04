from django.contrib import admin
from AppointmentApp.models import Appointment

# Register your models here.

@admin.action(description='Update selected appointement')
def update_appointment(modeladmin, request, queryset):
    queryset.update(status='confirmed')

@admin.register(Appointment)
class AppointmentAdminPersonaliser(admin.ModelAdmin):
    list_display = ('reason', 'status', 'appointment_date', 'duaration_minutes')
    list_filter = ('prescription','reason','status', 'appointment_date')
    list_per_page = 2
    list_editable = ('status','appointment_date','duaration_minutes')
    search_fields = ('reason','status', 'appointment_date')
    random_ordering = ('-appointment_date',)
    fieldsets = (
        #fieldset title       fileds list
        ('Doctor/patient', {'fields': ('doctor', 'patient')}),
        ('rdv description ', {'fields': ('reason', 'status')}),
        ('rdv dates', {'fields': ('appointment_date', 'duaration_minutes')}),
    )
    actions = [update_appointment]


