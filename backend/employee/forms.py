from django import forms
from .models import Employee
class EmployeeForm(forms.ModelForm):
    class Meta:
        model=Employee
        fields=[f.name for f in Employee._meta.get_fields() if f.editable and not f.auto_created]
        # widgets = {
        #     field: forms.TextInput(attrs={'class': 'form-control'}) for field in [f.name for f in Employee._meta.get_fields() if f.editable and not f.auto_created]
        # }

class EmployeeEditForm(forms.ModelForm):
    class Meta:
        model=Employee
        fields = [f.name for f in Employee._meta.get_fields() if f.editable and not f.auto_created and f.name != 'employee_id']