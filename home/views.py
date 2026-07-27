from django.shortcuts import render,redirect
from .models import *

# Create your views here.
def home_page(request):
    return render(request,'index.html',context={"page":"Home Page"})

def todo(request):
    available_tasks = Tasks.objects.all()
    if request.method == "POST":
        data = request.POST
        new_task = data.get("task")
        Tasks.objects.create(task=new_task)
        return redirect("/todo/")
    return render(request,"todos.html",context={"page":"My Todos","tasks":available_tasks})

def goal(request):
    available_goals = Goal.objects.all()
    if request.method == "POST":
            data = request.POST
            new_goal = data.get("goal")
            Goal.objects.create(goal=new_goal)
            return redirect("/goal/")
    return render(request,"goal.html",context={"page":"My Goals", "goals":available_goals})


def delete_task(request,id):
     Tasks.objects.get(id=id).delete()
     return redirect("/todo/")

def delete_goal(request,id):
     Goal.objects.get(id=id).delete()
     return redirect("/goal/")
