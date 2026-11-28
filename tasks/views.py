from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView

from .forms import TaskForm
from .models import Task


class TaskListView(ListView):
    model = Task
    template_name = 'tasks/task_list.html'
    context_object_name = 'tasks'
    paginate_by = 10


class TaskDetailView(DetailView):
    model = Task
    template_name = 'tasks/task_detail.html'
    context_object_name = 'task'


class TaskCreateView(CreateView):
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_form.html'

    def form_valid(self, form):
        if self.request.user.is_authenticated:
            form.instance.author = self.request.user
        messages.success(self.request, 'Завдання успішно створено!')
        return super().form_valid(form)
    # Редірект на detail береться з Task.get_absolute_url()
