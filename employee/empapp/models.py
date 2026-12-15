from django.db import models

# Create your models here.
class EmpInfo(models.Model):
    empid=models.IntegerField(primary_key=True)
    empname=models.CharField(max_length=200)
    departmentname=models.CharField(max_length=200)
    salary=models.IntegerField()
    email=models.EmailField()

    class Meta:
        db_table='empinfo'