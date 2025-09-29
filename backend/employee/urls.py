from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_employee, name="add_employee"),
    # path('employee-view/', views.employee_view, name="employee_view"),
    # path('employee-delete/<str:employee_id>/', views.employee_delete, name="employee_delete"),
    # path('employee-edit/<str:employee_id>/', views.employee_edit, name="employee_edit")
]
