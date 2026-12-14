from django.urls import path
from . import views

urlpatterns = [
    path('add-department/', views.department_create, name='department_create'),
    path('add/', views.employee_create, name='employee_create'),
    path('', views.EmployeeListView.as_view(), name='employee_list'),
    path('<int:pk>/', views.EmployeeDetailView.as_view(), name='employee_detail'),
]