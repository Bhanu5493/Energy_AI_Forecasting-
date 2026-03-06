from django.shortcuts import render

import os
from django.shortcuts import render
from django.contrib import messages
from users.models import UserRegistrationModel

from django.shortcuts import render
from django.contrib import messages

def adminLoginCheck(request):
    if request.method == 'POST':
        usrid = request.POST.get('loginid')
        pswd = request.POST.get('password')  # should match input name in HTML
        print("User ID is = ", usrid)
        print('Password = ', pswd)

        if usrid == 'admin' and pswd == 'admin':
            return render(request, 'admins/AdminHome.html')  # Ensure this template exists

        else:
            messages.error(request, 'Invalid login ID or password')
            return render(request, 'AdminLogin.html')  # This should match the actual template path

    return render(request, 'AdminLogin.html')  # fallback if not POST

def adminHome(request):
    return render(request, 'admins/AdminHome.html')

def RegisterUsersView(request):
    data = UserRegistrationModel.objects.all()
    return render(request,'admins/viewregisters.html',{'data':data})


from django.shortcuts import get_object_or_404
from users.models import UserRegistrationModel


# ACTIVATE USER
def ActivaUsers(request):
    if 'admin' not in request.session:
        return redirect('AdminLoginCheck')

    uid = request.GET.get('uid')
    user = get_object_or_404(UserRegistrationModel, id=uid)
    user.status = 'activated'
    user.save()

    return redirect('RegisterUsersView')


# DEACTIVATE USER
def deactivate_user(request):
    if 'admin' not in request.session:
        return redirect('AdminLoginCheck')

    uid = request.GET.get('uid')
    user = get_object_or_404(UserRegistrationModel, id=uid)
    user.status = 'deactivated'
    user.save()

    return redirect('RegisterUsersView')


# DELETE USER
def delete_user(request):
    if 'admin' not in request.session:
        return redirect('AdminLoginCheck')

    uid = request.GET.get('uid')
    user = get_object_or_404(UserRegistrationModel, id=uid)
    user.delete()

    return redirect('RegisterUsersView')
    
    

from django.shortcuts import render, redirect
from django.contrib import messages


# ---------- ADMIN LOGIN ----------
def admin_login(request):

    if request.method == 'POST':

        loginid = request.POST.get('loginid')
        password = request.POST.get('password')

        if loginid == 'admin' and password == 'admin':
            request.session['admin'] = loginid
            return redirect('adminhome')
        else:
            messages.error(request, "Invalid Admin Credentials")

    return render(request, 'AdminLogin.html')

# ---------- ADMIN DASHBOARD ----------
def admin_home(request):
    return render(request, 'admins/Adminhome.html')


# ---------- VIEW REGISTERED USERS ----------
from users.models import UserRegistrationModel
from users.models import UserRegistrationModel

def view_registers(request):

    if 'admin' not in request.session:
        return redirect('AdminLoginCheck')

    data = UserRegistrationModel.objects.all()

    return render(request, 'admins/viewregisters.html', {'data': data})