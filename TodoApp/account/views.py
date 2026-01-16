from django.shortcuts import render,redirect
from django.views import View
from django.contrib.auth.models import User
from account.forms import UserRegForm,LoginForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages


# Create your views here.

class IndexView(View):
    def get(self,request,*args,**kwargs):
        return render(request,'index.html')
    

class UserRegView(View):
    def get(self,request):
        form=UserRegForm()
        return render(request,'reg.html',{'form':form})
    def post(self,request):
        data_form=UserRegForm(data=request.POST)
        print(data_form)
        if data_form.is_valid():
            data_form.save()
            return redirect('login')
        return render(request,'reg.html',{'form':data_form})
    
class LogView(View):
    def get(self,request):
        forms=LoginForm()
        return render(request,'login.html',{'form':forms})
    def post(self,request):
        data_form=LoginForm(data=request.POST)
        if data_form.is_valid():
            username=data_form.cleaned_data.get('username')
            password=data_form.cleaned_data.get('password')
            print(username,password)
            user=authenticate(request,username=username,password=password)
            if user:
                login(request,user)
                messages.success(request,'Login Success')
                
                return redirect('userhome')
            # data.save()
            else:
                messages.warning(request,'Invalid Username or Password')
                return redirect('login')
        messages.error(request,'invalid imput recieved')
        return render(request,'login.html',{'form':data_form})
    
class LogOutView(View):
    def get(self,request):

        logout(request)
        messages.success(request,'User Loged Out!')
        return redirect('login')


    

        



