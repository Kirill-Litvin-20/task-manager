from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from django.contrib.auth import login
from django.contrib.auth.models import User

def task_list(request):
    tasks = Task.objects.filter(user = request.user)
    total_tasks = tasks.count()
    completed_tasks = tasks.filter(completed=True).count()
    active_tasks = tasks.filter(completed=False).count()
    
    return render(request, 'tasks/task_list.html', {
        'tasks': tasks,
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'active_tasks': active_tasks
        })
def task_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        priority = request.POST.get('priority')
        
        Task.objects.create(
            user=request.user,
            title=title,
            description=description,
            priority=priority
        )
        return redirect('task_list')
    return redirect('task_list')

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        return redirect('task_list')
    else:
        return render(request, 'tasks/register.html')
    
def task_toggle(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.completed = not task.completed
    task.save()
    return redirect('task_list')

def task_delete(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.delete()
    return redirect('task_list')