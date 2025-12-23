from django.urls import reverse_lazy
from django.views.generic import DetailView, ListView, CreateView, UpdateView, DeleteView

from django.shortcuts import render
from django.http import HttpResponse

from .forms import TaskForm
from .models import Task

def home(request):
    return HttpResponse('<h1> Welcome to Task List </h1>')
def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'demoapp/task_list.html', {'tasks': tasks})
class TaskListView(ListView):
    model = Task
    template_name = 'demoapp/task_list.html'
    context_object_name = 'tasks'
class TaskDetailView(DetailView):
    model = Task
    template_name = 'demoapp/task_detail.html'
    context_object_name = 'task'
class TaskCreateView(CreateView):
    model = Task
    template_name = 'demoapp/task_form.html'
    fields = '__all__'
    #fields= ['title', ]
    success_url = reverse_lazy('tasklist')
class TaskUpdateView(UpdateView):
    model = Task
    template_name = 'demoapp/task_form.html'
    #fields = '__all__'
    form_class = TaskForm
    success_url = reverse_lazy('tasklist')
class TaskDeleteView(DeleteView):
    model = Task
    template_name = 'demoapp/task_delete.html'
    context_object_name = 'task'
    success_url = reverse_lazy('tasklist')

