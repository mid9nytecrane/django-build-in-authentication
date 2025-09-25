from django.shortcuts import render, HttpResponse, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import LoginForm, SignUpForm
# Create your views here.

def index(request):

    return render(request, 'myapp/index.html')


def signup_func(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data['username']
            password = form.clean_password['password2']
            user  = authenticate(request, username=username, password=password)
            login(request, user)
            return redirect('index')
        else:
            return HttpResponse("Form is valid, content not saved!!!")
    else:
        form = SignUpForm()

        return render(request, 'myapp/signup.html', {
            'form':form,
        })

    return render(request, 'myapp/signup.html', context={
        'form':form,
    })  
  

def login_func(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)

            return redirect('index')
        else:
            return HttpResponse("incorrect username or password")
        
    return render(request, 'myapp/login.html', {'loginform': LoginForm()})

        
        

def logout_func(request):
    logout(request)
    return redirect('index')
