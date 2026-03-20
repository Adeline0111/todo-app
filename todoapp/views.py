# Create your views here.
from django.shortcuts import render, redirect
from .models import Task
from django.contrib.auth.decorators import login_required

@login_required
def home(request):
    tasks = Task.objects.filter(user=request.user)

    # count only incomplete tasks
    active_tasks = tasks.filter(completed=False)

    if request.method == "POST":
        if active_tasks.count() >= 3:
            return render(request, 'home.html', {
                'tasks': tasks,
                'error': "⚠️ Focus Mode: You can only have 3 active tasks!"
            })

        title = request.POST.get('title')
        Task.objects.create(user=request.user, title=title)
        return redirect('/')

    return render(request, 'home.html', {'tasks': tasks})

def delete_task(request, id):
    task = Task.objects.get(id=id)
    task.delete()
    return redirect('/')


def complete_task(request, id):
    task = Task.objects.get(id=id)
    task.completed = True
    task.save()
    return redirect('/')        

from django.contrib.auth.models import User
from django.contrib.auth import login

def signup(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            return render(request, 'signup.html', {'error': 'Username already exists'})

        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        return redirect('home')

    return render(request, 'signup.html')