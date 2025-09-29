from django.db import models

# Create your models here.
class Employee(models.Model):
    first_name=models.CharField(max_length=50)
    last_name=models.CharField(max_length=50)
    dob=models.DateField("Date of Birth")
    email=models.EmailField("Email")
    phone=models.CharField("Phone Number")
    employee_id=models.CharField(max_length=8,unique=True,blank=False)
    department=models.CharField(choices={'IT':'IT','HR':'HR','Finance':'Finance'})
    join_date=models.DateField()
    salary=models.FloatField()
    manager_id=models.CharField(max_length=8)
    status=models.CharField(choices={'Active':'Active','Non-Active':'Non-Active'})
    gender=models.CharField(choices={'Male':'Male','Female':'Female'})
    pan=models.CharField(max_length=10)
    aadhaar=models.CharField(max_length=12)
    

