from django.shortcuts import render
from django.views import View
from django.http import HttpResponse
from .models import Srireg

class Homeinput(View):
    def get(self,request):
        return render(request, "home.html")

class Reginput(View):
    def get(self,request):
        return render(request, "reginput.html")

class Logininput(View):
    def get(self,request):
        return render(request, "logininput.html")

class Register(View):
    def post(self,request):
        fn=request.POST.get("t1")
        ln=request.POST.get("t2")
        un=request.POST.get("t3")
        passwd=request.POST.get("t4")
        r1=Srireg(fname=fn,lname=ln,uname=un,password=passwd)
        r1.save()
        return HttpResponse("registration sucess")

class Login(View):
    def post(self,request):
        un=request.POST.get('un')
        passwd=request.POST.get('passwd')
        res=Srireg.objects.filter(uname=un,password=passwd)
        if res:
            return HttpResponse("login sucess")
        else:
            return HttpResponse("login fail")



