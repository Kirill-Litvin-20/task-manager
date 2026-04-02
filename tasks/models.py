from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
class Task(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='Пользователь'
    )
    title = models.CharField(
        max_length=200,
        verbose_name='Название'
    )
    description = models.TextField(
        blank=True,
        verbose_name='Описание'
    )
    created_at = models.DateTimeField(
        default=timezone.now,
        verbose_name='Дата Создания'
    )
    completed = models.BooleanField(
        default=False,
        verbose_name='Статус выполнения'
    )
    priority = models.IntegerField(
        choices=[(1, 'Низкий'), (2, 'Средний'), (3, 'Высокий')],
        default=2,
        verbose_name='Приоритет'
    )
class Meta:
    verbose_name = 'Задача',
    verbose_name_plural = 'Задача',
    ordering = ['-created_at']

    def __str__(self):
        return self.title
    
    def get_priority_display_custom(self):
        colors = {
            1: '🔵 Низкий',
            2: '🟡 Средний',
            3: '🔴 Высокий'
        }
        return colors.get(self.priority, 'Неизвестно')