from django.urls import path
from .views import Homeinput,Reginput,Logininput,Register,Login
app_name='RegandLoginapp'

urlpatterns=[
    path('',Homeinput.as_view(),name='home'),
    path('reginput/',Reginput.as_view(),name='reginput'),
    path('logininput/',Logininput.as_view(),name='logininput'),
    path('register/',Register.as_view(),name='register'),
    path('login/',Login.as_view(),name='login'),

]