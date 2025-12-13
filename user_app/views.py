from django.shortcuts import render
from django.views.generic import View
from user_app.models import Pateintmodel
from user_app.forms import Patientform
# Create your views here.

class Createview(View):
    def get(self,request):
        form = Patientform()
        return render(request,"create.html",{"form":form})
    
    def post(self,request):
        print(request.POST)
        Pateintmodel.objects.create(name = request.POST.get('name'),
                                    age =request.POST.get('age'),
                                    disease=request.POST.get('disease'),
                                    doctor_name=request.POST.get('doctor_name'),
                                    admission_date=request.POST.get('admission_date'))
        form =Patientform
        return render(request,"create.html",{"form":form})

class Readview(View):
    def get(self,request):
        data = Pateintmodel.objects.all()
        return render(request,"read.html",{'data':data})
    
class Updateview(View):
    def get(self,request,**kwargs):
        update_id = kwargs.get("pk")
        data = Pateintmodel.objects.get(id=update_id)
        return render(request,"update.html",{'data':data})
    
    def post(self,request,**kwargs):
        update_id = kwargs.get("pk")
        data = Pateintmodel.objects.get(id=update_id)
        print(request.POST)
        data.name = request.POST.get('name')
        data.age = request.POST.get('age')
        data.disease = request.POST.get('disease')
        data.doctor_name = request.POST.get('doctor_name')
        data.admission_date = request.POST.get('admission_date')
        data.save()
        return render(request,"update.html")
    
# class Deleteview(View):
#     def get(self,request,**kwargs):
#         delete_id = kwargs.get("pk")
#         data = Pateintmodel.objects.get(id=delete_id)
#         data.delete()
#         return render(request,"read.html")    
        

