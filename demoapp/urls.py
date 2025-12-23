"""
URL configuration for FirstProjet project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from .views import home, task_list, TaskDetailView, TaskListView, TaskCreateView, TaskUpdateView, TaskDeleteView

urlpatterns = [
    path('home',home , name='home'),
    #path('',home , name='home'), elle peut être vide
    path('tasklist/', task_list , name='tasklist'),
    path('tasks/',TaskListView.as_view(), name='tasks'),
    path('tasks/<int:pk>/',TaskDetailView.as_view(), name='taskdetail'),
    path('addtask/',TaskCreateView.as_view(), name='addtask'),
    path('updatetask/<int:pk>/',TaskUpdateView.as_view(), name='taskupdate'),
    path('deletetask/<int:pk>/',TaskDeleteView.as_view(), name='taskdelete'),
]
