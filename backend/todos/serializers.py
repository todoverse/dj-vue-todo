from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Todo

User = get_user_model()


class TodoSerializer(serializers.ModelSerializer):
    """Todo 序列化器"""
    owner_id = serializers.IntegerField(read_only=True)

    class Meta:
        model = Todo
        fields = ['id', 'title', 'description', 'completed', 'owner_id', 'created_at', 'updated_at']
        read_only_fields = ['id', 'owner_id', 'created_at', 'updated_at']


class TodoCreateSerializer(serializers.ModelSerializer):
    """创建 Todo 的序列化器"""

    class Meta:
        model = Todo
        fields = ['id', 'title', 'description', 'completed', 'created_at']
        read_only_fields = ['id', 'completed', 'created_at']


class UserSerializer(serializers.ModelSerializer):
    """用户序列化器 - 对应原来的 UserRead"""

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'full_name', 'is_active', 'is_admin', 'date_joined']
        read_only_fields = ['id', 'date_joined']