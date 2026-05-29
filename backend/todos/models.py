from django.db import models
from django.contrib.auth import get_user_model

# 获取自定义用户模型
User = get_user_model()


class Todo(models.Model):
    """Todo 模型 - 对应原来的 Todo 表"""
    title = models.CharField(max_length=200, verbose_name="标题")
    description = models.TextField(blank=True, null=True, verbose_name="描述")
    completed = models.BooleanField(default=False, verbose_name="是否完成")
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='todos', verbose_name="所有者")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        verbose_name = "待办事项"
        verbose_name_plural = "待办事项"
        ordering = ['-created_at']

    def __str__(self):
        return self.title