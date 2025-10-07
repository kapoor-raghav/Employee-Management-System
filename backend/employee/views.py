from django.shortcuts import render, get_object_or_404, redirect
from .forms import EmployeeForm, EmployeeEditForm
from django.contrib import messages
from .models import Employee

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

def view_all_employees(request):
    all_employees = Employee.objects.all()
    return render(request,'employee_view.html', {'emps': all_employees})

def search_employee(request):
    if request.method == "POST":
        employee_id = request.POST.get('employee_id')
        record= get_object_or_404(Employee,employee_id=employee_id)
        return render(request, 'view_employee.html', {'emp':record})
    return render(request,'view_employee.html')    

def employee_delete(request, employee_id):
    emp=get_object_or_404(Employee, employee_id=employee_id)
    emp.delete()
    messages.success(request,'Employee has been successfully deleted')
    return redirect(view_all_employees)

def employee_edit(request, employee_id):
    if request.method=='POST':
        form=EmployeeForm(request.POST)
        if form.is_valid():
            emp = get_object_or_404(Employee, employee_id=employee_id)
            form = EmployeeEditForm(request.POST, instance=emp)
            if form.is_valid():
                form.save()
                messages.success(request, 'Employee has been successfully updated')
                return redirect(view_all_employees)+
        else:
            messages.error(request,'Error with the form saving check kar le')
    else:
        emp=get_object_or_404(Employee, employee_id=employee_id)
        form = EmployeeEditForm(instance=emp)
    return render(request,'edit_employee.html', {'form':form})