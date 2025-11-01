from django.shortcuts import render,redirect
from django.http  import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.models import auth



def main_page(request):
    return render(request,'index.html')

def about_page(request):
    return render(request,'about.html')

def register_page(request):
    if request.method=='POST':
        first_name=request.POST['firstname']
        last_name=request.POST['lastname']
        email=request.POST['email']
        username=request.POST['username']
        password=request.POST['password']
        data=User.objects.create_user(first_name=first_name,last_name=last_name,email=email,username=username,password=password)
        data.save()
        return redirect('main')
    else:   
        return render(request,'register.html')

def login_page(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        user=authenticate(request,username=username,password=password)
        if user is not None  and user.is_superuser==False:
            login(request,user)
            return redirect('userhome')
        else:
           return render(request,'login.html',{'error':'invalid username or password'})
    else:
        return render(request,'login.html')

def user_home(request):
    if request.user.is_authenticated:
        user = request.user
        return render(request, 'userhome.html', {'data': user})
    else:
        return redirect('login')

def profile_page(request):
    if request.user.is_authenticated:
        u = request.user
        return render(request, 'profile.html', {'data': u})
    else:
        return redirect('login')

        
def log_out(request):
    auth.logout(request)
    return redirect('main')


