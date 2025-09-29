from django.shortcuts import render
from .forms import EmployeeForm
from django.contrib import messages

def add_employee(request):
    if request.method=='POST':
        form=EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,'Employee has been successfully added')
            form = EmployeeForm()
        else:
            messages.error(request,'Error with the form saving check kar le')
    else:
        form=EmployeeForm()
    return render(request,'add_employee.html',{'form':form})