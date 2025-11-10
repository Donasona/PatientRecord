from django.db import models

# Create your models here.
class Pateintmodel(models.Model):
    name =models.CharField(max_length=20)
    age =models.IntegerField()
    disease =models.CharField(max_length=50)
    doctor_name =models.CharField(max_length=20)
    admission_date =models.DateField()