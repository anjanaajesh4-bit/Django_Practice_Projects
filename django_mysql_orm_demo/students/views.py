from django.shortcuts import redirect, render, get_object_or_404
from . forms import Todoform
from .models import Task

def add(request):
    tasks = Task.objects.all()
    if request.method == "POST":
        form = Todoform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add')
    else:
        form = Todoform()
    return render(request, 'add.html', {'form': form, 'task1': tasks})

def detail(request, id):
    task = Task.objects.get(id=id)
    return render(request, 'detail.html', {'task': task})

def delete(request, taskid):
    task = get_object_or_404(Task, id=taskid)
    if request.method == 'POST':
        task.delete()
        return redirect('/')
    return render(request, 'delete.html', {'task': task})

def update(request,id):
    task=Task.objects.get(id=id)
    f=Todoform(request.POST or None,instance=task)
    if f.is_valid():
        f.save()
        return redirect("/")
    return render(request,"edit.html",{'f':f,'task':task})