from django.shortcuts import render, get_object_or_404, redirect
from .models import Task

# Просмотр всех задач
def task_list(request):
    #tasks = Task.objects.all()  # Получаем все задачи
    tasks_active = Task.objects.filter(completed= False)  # Получаем все задачи
    tasks_done = Task.objects.filter( completed = True)  # Получаем все задачи
    return render(request, 'task_list.html', {'tasks_active': tasks_active, 'tasks_done': tasks_done})

# Добавление новой задачи
def task_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        Task.objects.create(title=title, description=description)
        return redirect('task_list')
    return render(request, 'task_form.html')

# Редактирование задачи
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.title = request.POST.get('title')
        task.description = request.POST.get('description')
        task.completed = request.POST.get('completed') == 'on'
        task.save()
        return redirect('task_list')
    return render(request, 'task_form.html', {'task': task})

# Удаление задачи
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return render(request, 'task_confirm_delete.html', {'task': task})
