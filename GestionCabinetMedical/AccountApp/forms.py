from django import forms
from AccountApp.models import Doctor

class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = ['first_name', 'last_name', 'email', 'license_number', 'phone', 'specialities']
        widgets = {
            'first_name': forms.TextInput(
                attrs={'placeholder': 'Enter first name', 'class': 'form-control'}
            ),
            'last_name': forms.TextInput(),
            'email': forms.EmailInput(),
            'license_number': forms.TextInput(),
            'phone': forms.TextInput(),
            'specialities': forms.CheckboxSelectMultiple(),
        }

    first_name = forms.CharField(max_length=30)
    last_name = forms.CharField(max_length=30)
    email = forms.EmailField()
    license_number = forms.CharField(max_length=6)
    phone = forms.CharField(max_length=8)
    specialities = forms.MultipleChoiceField(choices=[('cardiology', 'Cardiology'), ('dermatology', 'Dermatology'), ('neurology', 'Neurology')], widget=forms.CheckboxSelectMultiple)