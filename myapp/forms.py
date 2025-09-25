from django import forms 
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm,UserChangeForm
from django.contrib.auth.models import User



class LoginForm(AuthenticationForm):
    class Meta:
        model = User 
        fields = ['username', 'password']



class SignUpForm(UserCreationForm):
    class Meta:
        model = User 
        fields = ['first_name', 'last_name', 'username', 'email', 'password1', 'password2', ]

