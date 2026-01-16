from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm




class UserRegForm(UserCreationForm):
    class Meta:
        model=User
        fields=["first_name","last_name","email","username"]
        widgets={
            "first_name":forms.TextInput(attrs={'placeholder':'Enter First Name','class':'form-control bg-transparent' }),
            "last_name":forms.TextInput(attrs={'placeholder':'Enter Last Name','class':'form-control'}),
            "email":forms.EmailInput(attrs={'placeholder':'Enter Email ID','class':'form-control'}),
            "username":forms.TextInput(attrs={'placeholder':'Enter Username','class':'form-control'})
        }

class LoginForm(forms.Form):
    username=forms.CharField(max_length=100,widget=forms.TextInput(attrs={'placeholder':'Enter Username','class':'form-control'})) 
    password=forms.CharField(max_length=100,widget=forms.PasswordInput(attrs={'placeholder':'Enter Password','class':'form-control'})) 
 