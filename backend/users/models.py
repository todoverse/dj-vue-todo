from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    """自定义用户模型 - 添加 is_admin 字段"""
    is_admin = models.BooleanField(default=False, verbose_name="是否管理员")
    full_name = models.CharField(max_length=64, blank=True, null=True, verbose_name="全名")
    
    def __str__(self):
        return self.username
    
    class Meta:
        verbose_name = "用户"
        verbose_name_plural = "用户"