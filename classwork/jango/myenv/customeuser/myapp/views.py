from django.shortcuts import render, redirect
from myapp.models import *
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

# Create your views here.

def index(request):
    if request.method == 'POST':
        data = request.POST
        phone = data.get('phone')
        password = data.get('password')

        user = authenticate(request, phone=phone, password=password)

        if user is not None:
            print(user.first_name)
            login(request, user)
            return redirect('home')
        else :
            return render(request, 'index.html', {'error': 'Invalid phone or password'})


    return render(request, 'index.html')

def reg(request):

    role = Role.objects.all()
    if request.method == 'POST':
        data = request.POST

        role = Role.objects.get(id=data.get('role'))

        fname = data.get('')



    return render(request, 'reg.html')

