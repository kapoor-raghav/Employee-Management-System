from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_employee, name="add_employee"),
    path('view-all-employees/', views.view_all_employees, name="view_all_employees"),
    path('search-employee/', views.search_employee, name="search_employee"),
    path('employee-delete/<str:employee_id>/', views.employee_delete, name="employee_delete"),
    path('employee-edit/<str:employee_id>/', views.employee_edit, name="employee_edit")
]
