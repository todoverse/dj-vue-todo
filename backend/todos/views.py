from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from .models import Todo
from .serializers import TodoSerializer, TodoCreateSerializer, UserSerializer

User = get_user_model()


class IsOwner(permissions.BasePermission):
    """只允许 owner 操作自己的 Todo"""
    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user


class IsAdminUser(permissions.BasePermission):
    """只允许管理员访问"""
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_admin


class TodoViewSet(viewsets.ModelViewSet):
    """Todo ViewSet - 实现 Todo 的 CRUD API"""
    permission_classes = [permissions.IsAuthenticated, IsOwner]
    
    def get_queryset(self):
        """只返回当前用户的 Todo"""
        return Todo.objects.filter(owner=self.request.user).order_by('-created_at')
    
    def get_serializer_class(self):
        if self.action == 'create':
            return TodoCreateSerializer
        return TodoSerializer
    
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class UserViewSet(viewsets.ModelViewSet):
    """用户管理 ViewSet - 仅管理员可访问"""
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAdminUser]

    def create(self, request, *args, **kwargs):
        """管理员创建用户"""
        username = request.data.get('username')
        password = request.data.get('password')
        email = request.data.get('email', '')
        
        if not username or not password:
            return Response(
                {'detail': '用户名和密码不能为空'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if User.objects.filter(username=username).exists():
            return Response(
                {'detail': '用户名已被注册'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        user = User.objects.create_user(
            username=username,
            password=password,
            email=email,
            is_admin=request.data.get('is_admin', False),
        )
        
        serializer = self.get_serializer(user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)