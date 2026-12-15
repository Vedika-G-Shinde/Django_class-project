from django.urls import path
from.import views
urlpatterns =[
    path('getaddemppage/',views.GetAddEmployeePage,name='getaddemppage'),
    path('addemp/',views.AddEmployee,name='addemp'),
    path('showallemp/',views.GetEmployee,name='showallemp'),
    path('getsearchemppage/',views.GetSearchEmp,name='getsearchemppage'),
    path('searchemp/',views.SearchEmp,name='searchemp')
]