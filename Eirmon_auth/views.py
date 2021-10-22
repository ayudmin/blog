from django.shortcuts import render, reverse, redirect
from django.contrib.auth.decorators import login_required
from .forms import UserSignUpForm, UserLoginForm
from django.http import HttpResponseRedirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import User
from django.db import IntegrityError


def UserSignUp(request):
    if request.POST:
        form = UserSignUpForm(request.POST)
        if form.is_valid():
            first_name = form.cleaned_data['first_name']
            last_name = form.cleaned_data['last_name']
            username = form.cleaned_data['username']
            password_1 = form.cleaned_data['password_1']
            password_2 = form.cleaned_data['password_2']
            email = form.cleaned_data['email']
            if password_1 == password_2:
                try:
                    new_user = User.objects.create_user(first_name=first_name, last_name=last_name,username=username, email=email, password=password_1)
                    new_user.is_active = True
                    new_user.save()
                    return HttpResponseRedirect(reverse('login'))
                except IntegrityError:
                    context = {
                        'form': UserSignUpForm,
                        'error': 'Username has already been taken Try another'
                    }
                    return render(request, 'Eirmon_auth/signup.html', context)
            else:
                context ={
                    'form': UserSignUpForm,
                    'error':'Passwords are not identical'

                }
                return render(request, 'Eirmon_auth/signup.html', context)
        else:
            context = {
                'form': form,
                'error': 'Form is incomplete '
            }
            return render(request, 'Eirmon_auth/signup.html', context)
    else:
        form = UserSignUpForm
        context = {
            'form': form
        }
        return render(request, 'Eirmon_auth/signup.html', context)

def UserLogin(request):
    user = request.user
    if user.is_authenticated:
        return HttpResponseRedirect(reverse('Eirmon_root:Eirmon_root_homepage'))
    else:
        if request.method == 'GET':
            form = UserLoginForm
            context = {
                'form': form,
            }
            return render(request, 'Eirmon_auth/login.html', context)
        else:
            user = authenticate(request, username=request.POST['username'], password=request.POST['password'])
            if user is None:
                context = {
                    'form': UserLoginForm,
                    'error': 'Username and password did not match'
                }
                return render(request, 'Eirmon_auth/login.html', context)
            else:
                login(request, user)
                return HttpResponseRedirect(reverse('Eirmon_root:Eirmon_root_dashboardpage'))

@login_required
def UserLogout(request):
    if request.method == 'POST':
        logout(request)
        return HttpResponseRedirect(reverse('login'))
    else:
        return render(request, 'Eirmon_auth/logout.html')
