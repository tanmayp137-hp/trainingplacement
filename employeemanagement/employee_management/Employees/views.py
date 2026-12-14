from django.shortcuts import render, redirect
from .models import Employee, Department
from .forms import EmployeeForm, DepartmentForm

# for class based view
from django.views.generic import ListView, DetailView

# function based view - Add Department (optional helper so you can add departments via UI)
def department_create(request):
    if request.method == "POST":
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('employee_create')
    else:
        form = DepartmentForm()
    return render(request, 'department_form.html', {'form': form})

# function based view - Add Employee
def employee_create(request):
    if request.method == "POST":
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()

    return render(
        request,
        'employee_form.html',
        {'form': form}
    )

# class based view - Display List
class EmployeeListView(ListView):
    model = Employee
    template_name = 'employee_list.html'
    context_object_name = 'employees'

# class based view - Detailed Record
class EmployeeDetailView(DetailView):
    model = Employee
    template_name = 'employee_detail.html'

# Create your views here.
