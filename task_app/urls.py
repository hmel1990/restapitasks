from django.urls import path, include
from . import views

urlpatterns = [
    path('tasks/', views.TaskListView.as_view(), name='tasks_list'),
    path('task/', views.TaskView.as_view(), name='task_add'),
    path('task/<uuid:id>', views.TaskView.as_view(), name='task_view'),
    path('taskedit/<uuid:id>', views.TaskEditView.as_view(), name='task_edit'),
]
