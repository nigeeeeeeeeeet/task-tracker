from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'priority', 'due_date', 'author', 'assignee')
    # Статус і пріоритет можна змінювати прямо зі списку, без відкриття завдання
    list_editable = ('status', 'priority')
    list_filter = ('status', 'priority', 'due_date')
    search_fields = ('title', 'description')
    readonly_fields = ('created_at', 'updated_at')
    actions = ['mark_todo', 'mark_in_progress', 'mark_done']

    def save_model(self, request, obj, form, change):
        # Автор підставляється автоматично при створенні в адмінці
        if not change and not obj.author:
            obj.author = request.user
        super().save_model(request, obj, form, change)

    @admin.action(description='Позначити як «До виконання»')
    def mark_todo(self, request, queryset):
        queryset.update(status=Task.Status.TODO)

    @admin.action(description='Позначити як «У роботі»')
    def mark_in_progress(self, request, queryset):
        queryset.update(status=Task.Status.IN_PROGRESS)

    @admin.action(description='Позначити як «Виконано»')
    def mark_done(self, request, queryset):
        queryset.update(status=Task.Status.DONE)
