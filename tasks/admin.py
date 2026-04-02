from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'get_priority_display_custom',
        'completed',
        'created_at',
    )
    list_editable = ('completed',)
    search_fields = ('title', 'description')
    list_filter = ('completed', 'priority', 'created_at')
    sortable_by = ('title', 'created_at', 'priority')
    list_per_page = 20
    date_hierarchy = 'created_at'

    def get_priority_display_custom(self, obj):
        colors = {
            1: '🔵 Низкий',
            2: '🟡 Средний',
            3: '🔴 Высокий'
        }
        return colors.get(obj.priority, 'Неизвестно')
    get_priority_display_custom.short_description = 'Приоритет'
    get_priority_display_custom.admin_order_field = 'priority'
