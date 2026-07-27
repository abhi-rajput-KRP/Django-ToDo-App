from django.shortcuts import render,redirect
from .models import *
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

# Create your views here.
def home_page(request):            
    return render(request,'index.html',context={"page":"Home Page"})

def login_page(request):
     if request.method == "POST":
                 data = request.POST
                 username = data.get("username")
                 password = data.get("password")
                 user = authenticate(username=username, password=password)
                 if user is not None:
                     login(request,user)
                     return redirect('/todo/')  
     return render(request,'login.html')

def register_page(request):
     if request.method == "POST":
          data = request.POST
          username = data.get("username")
          password = data.get("password")
          user = User(username=username)
          user.set_password(password)
          user.save()
          login(request,user)
          return redirect('/todo/') 
     return render(request,'register.html')

@login_required(login_url='/login/')
def todo(request):
    available_tasks = Tasks.objects.all()
    if request.method == "POST":
        data = request.POST
        new_task = data.get("task")
        Tasks.objects.create(task=new_task)
        return redirect("/todo/")
    return render(request,"todos.html",context={"page":"My Todos","tasks":available_tasks})

@login_required(login_url='/login/')
def goal(request):
    available_goals = Goal.objects.all()
    if request.method == "POST":
            data = request.POST
            new_goal = data.get("goal")
            Goal.objects.create(goal=new_goal)
            return redirect("/goal/")
    return render(request,"goal.html",context={"page":"My Goals", "goals":available_goals})

@login_required(login_url='/login/')
def delete_task(request,id):
     Tasks.objects.get(id=id).delete()
     return redirect("/todo/")

@login_required(login_url='/login/')
def delete_goal(request,id):
     Goal.objects.get(id=id).delete()
     return redirect("/goal/")

@login_required(login_url='/login/')
def logout_func(request):
     logout(request)
     return redirect("/")