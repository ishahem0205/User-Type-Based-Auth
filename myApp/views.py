from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login , logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import *
# Create your views here.
@login_required
def homePage(request):
    return render (request, 'home.html')

def signupPage(request):
    if request.method=="POST":
        fullname=request.POST.get('fullname')
        Username=request.POST.get('Username')
        Email=request.POST.get('Email')
        Password=request.POST.get('Password')
        Confirm_password=request.POST.get('Confirm_password')
       
        user_type=request.POST.get('user_type')

        user_exist=customUser.objects.filter(username=Username).exists()
        if user_exist:
            messages.warning(request, 'Username Already Exist')
            return redirect('signup')
        
        if Password==Confirm_password:
            customUser.objects.create_user(
                full_name=fullname,
                username=Username,
                email=Email,
                password=Confirm_password,
                user_types=user_type,
              
            )
            messages.success(request, 'Successfully account created')
            return redirect('login')
        else:
            messages.warning(request, 'Password did not match')
            return redirect('signup')

    return render (request, 'signup.html')

def loginPage(request):
    if request.method=="POST":
        Username=request.POST.get('Username')
        Password=request.POST.get('Password')

        user=authenticate(request, username=Username, password=Password)
        if user:
            login(request, user)
            messages.success(request, 'Successfully Login')
            return redirect ('home')
        else:
            messages.warning(request, 'Invalid Credential')
            return redirect('login')

    return render (request, 'login.html')

def logoutPage(request):
    logout(request)
    messages.success(request, 'Successfully Logout')
    return redirect('login')

def studentPage(request):
    cse_data=Student.objects.filter(dept_type='CSE')
    eee_data=Student.objects.filter(dept_type='EEE')
    civil_data=Student.objects.filter(dept_type='CIVIL')
    swe_data=Student.objects.filter(dept_type='SWE')

    get_data=request.GET.get('dept_type')
    if get_data:
        data=Student.objects.filter(dept_type=get_data)
    else:
        data=Student.objects.all()
    context={
        'cse_data':cse_data,
        'eee_data':eee_data,
        'civil_data':civil_data,
        'swe_data':swe_data,

        'filter':data,
        "selected":get_data

        
    }

    return render(request, 'student.html', context)

def teacherPage(request):
    return render(request, 'teacher.html')

def coursePage(request):
    return render(request, 'course.html')

def salaryteacherPage(request):
    return render(request, 'salaryteacher.html')