from django import forms
from user_app.models import Pateintmodel

class Patientform(forms.Form):
    name =forms.CharField(max_length=30)
    age =forms.IntegerField()
    disease =forms.CharField(max_length=50)
    doctor_name =forms.CharField(max_length=20)
    admission_date =forms.DateField()    