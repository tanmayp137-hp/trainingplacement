from django import forms
from .models import Employee, Department

class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['dept_name']

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['emp_name', 'emp_salary', 'emp_experience', 'department']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not Department.objects.exists():
            for name in ['IT', 'HR', 'Sales', 'Finance']:
                Department.objects.create(dept_name=name)