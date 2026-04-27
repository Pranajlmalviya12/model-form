from django.shortcuts import render,redirect,get_object_or_404
from . forms import EmployeForm
from . models import Employe

# Create your views here.
def Create(request):
    if request.method =='POST':
      form=EmployeForm(request.POST)
      if form.is_valid():
        form.save()
        return render(request,'add.html',{"form":form})
    else:
      form=EmployeForm()
      return render(request,'create.html',{"form":form})
def Read(request):
  Employes=Employe.objects.all()
  return render(request,'read.html',{'Employes':Employes})
def detail(request,pk):
  detail=get_object_or_404(Employe,pk=pk)
  return render(request,'detail.html',{'detail':detail})

def edit(request,pk):
  detail=get_object_or_404(Employe,pk=pk)
  if request.method=='POST':
    form=EmployeForm(request.POST,instance=detail)
    if form.is_valid():
      form.save()
      return render(request,'Read.html')
      
  else:
      form=EmployeForm(instance=detail)
      return render(request,'create.html',{"form":form})
    
def delete(request,pk):
    detail=get_object_or_404(Employe,pk=pk)
    if request.method =='POST':
        detail.delete()
        return redirect ("student_list")
    return render(request,"delete.html",{"detail":detail})
    


