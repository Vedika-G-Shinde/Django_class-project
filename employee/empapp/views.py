from django.shortcuts import render,redirect
from.models import EmpInfo
# Create your views here.
def GetAddEmployeePage(request):
    return render(request,'addemployee.html')

def AddEmployee(request):
    eid=request.GET['eid']
    ename=request.GET['name']
    dept=request.GET['dept']
    salary=request.GET['salary']
    email=request.GET['email']
    
    
    EmpInfo.objects.create(
        empid=eid,
        empname=ename,
        departmentname=dept,
        salary=salary,
        email=email
    )

    return redirect('showallemp')

def GetEmployee(request):
    empdb=EmpInfo.objects.all()
    return render(request,'showallemp.html',{'empdb':empdb})

def GetSearchEmp(request):
    return render(request,'searchemp.html')

def SearchEmp(request):
    ename=request.GET['ename']
    empdb=EmpInfo.objects.filter(empname=ename)
    return render(request,'searchemp.html',{'empdb':empdb})