from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from . import models
from . import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login , authenticate , logout

# @login_required
def task_list(request):
    status_filter = request.GET.get('status','all')
    category_filter = request.GET.get('category','all')
    tasks = models.Task.objects.filter(user=request.user)

    if status_filter != 'all':
        tasks = tasks.filter(is_completed=(status_filter=='completed'))
    if category_filter != 'all':
        tasks = tasks.filter(category=category_filter)

    completed_tasks = tasks.filter(is_completed=True)
    pending_tasks = tasks.filter(is_completed=False)

    #Countng task
    all_task = models.Task.objects.filter(user=request.user)
    total_tasks = all_task.count()
    completed_tasks_count = all_task.filter(is_completed=True).count()
    pending_tasks_count = all_task.filter(is_completed=False).count()

    categories = models.Task.CATEGORY
    statuses = models.Task.STATUS

    return render(request,'task_list.html',{
        'completed_tasks':completed_tasks,
        'pending_tasks':pending_tasks,
        'status_filter':status_filter,
        'category_filter':category_filter,
        'total_tasks':total_tasks,
        'completed_tasks_count':completed_tasks_count,
        'pending_tasks_count':pending_tasks_count,
        'categories':categories,
        'statuses':statuses
    })


#Creating task
# @login_required
def task_create(request):
    if request.method == 'POST':
        form = forms.TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('task_list')
    
    else:
        form = forms.TaskForm()
    
    return render(request , 'task_create.html',{'form':form,'button':'Create Task'})

#Task details
# @login_required
def task_detail(request , task_id):
    task = get_object_or_404(models.Task, id=task_id, user=request.user)
    return render(request , 'task_detail.html',{'task':task})


#Task Delete
# @login_required
def task_delete(request , task_id):
    task = get_object_or_404(models.Task, id=task_id, user = request.user)
    task.delete()
    return redirect('task_list')

#Mark task completed
# @login_required
def task_mark_completed(request , task_id):
    task = get_object_or_404(models.Task , id = task_id, user=request.user)
    task.is_completed = True
    task.save()
    return redirect('task_list')

def edit_task(request, task_id):
    task = get_object_or_404(
        models.Task,
        id=task_id,
        user=request.user
    )
    if request.method == 'POST':
        form = forms.TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = forms.TaskForm(instance=task)
    return render(request, 'task_create.html', {
        'form': form,
        'task': task,
        'button':'Save Changes'
    })


#Register form
def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
    else:
        form = UserCreationForm()

    for field in form.fields.values():
        field.help_text = None

    if request.method == "POST":
        print("Form valid:", form.is_valid())
        print("Form errors:", form.errors)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('task_list')

    return render(request, 'register.html', {'form': form})