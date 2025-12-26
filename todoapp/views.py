from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from .models import Task 
from django.contrib.auth.decorators import login_required

# Create your views here.

@login_required
def home(request):
    if request.method=='POST':
        task_name=request.POST.get('task_name')
        user=request.user
        get_all_tasks_by_task_name=Task.objects.filter(task_name=task_name)
        if get_all_tasks_by_task_name:
            messages.error(request,"Task already exists")
            return redirect('home-page')
        
        newtask=Task(user=user,task_name=task_name)
        newtask.save()
        messages.success(request,'Task added Successfully!')
    
    user_tasks=Task.objects.filter(user=request.user)   
    context={
        'user_tasks':user_tasks,
    }
    return render(request,'todo/todo.html',context)
    # context={}
    # return HttpResponse('<h1>Hello,World!</h1>')
    
def registerpage(request):
    if request.user.is_authenticated:
        return redirect('home-page')
    if request.method=='POST':
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')

        if len(password)<3:
            # print('Password must be atleast 3 characters')
            messages.error(request,'Password must be atleast 3 characters')
            return redirect('register-page')
        
        get_all_users_by_username=User.objects.filter(username=username)
        if get_all_users_by_username:
            messages.error(request,'username already exits')
            return redirect('register-page')
            
        # print(username)
        
        newuser=User.objects.create_user(username=username,email=email,password=password)
        newuser.save()
        messages.success(request,'Registration Success')
        return redirect('login-page')
    return render(request,'todo/register.html')
    # return HttpResponse('<h3>Hello,World!</h3>')

def loginpage(request):
    if request.user.is_authenticated:
        return redirect('home-page')
    if request.method=='POST':
        username=request.POST.get('uname')
        password=request.POST.get('pass')
        
        validate_user=authenticate(username=username,password=password)
        if validate_user is not None:
            login(request,validate_user)
            return redirect('home-page')
        else:
            messages.error(request,'Invalid login credentials')
            return redirect('login-page')
    
    
    return render(request,'todo/login.html')
    # return HttpResponse('<h1>Hello,World!</h1>')

def logout_view(request):
    logout(request)
    return redirect('login-page')

@login_required
def delete_task(request,name):
    
    req_task=Task.objects.get(user=request.user,task_name=name)
    req_task.delete()
    return redirect('home-page')
    
@login_required
def update(request,name):
    
    req_task=Task.objects.get(user=request.user,task_name=name)
    req_task.status=True
    req_task.save()
    return redirect('home-page')
      