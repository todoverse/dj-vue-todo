"""
自定义认证视图 - 处理登录和注册
"""
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django.contrib.auth import authenticate, get_user_model
from django.views.decorators.csrf import csrf_exempt

User = get_user_model()


@csrf_exempt
@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    """用户登录视图"""
    username = request.data.get('username')
    password = request.data.get('password')
    
    if not username or not password:
        return Response(
            {'detail': '用户名和密码不能为空'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    user = authenticate(username=username, password=password)
    
    if not user:
        return Response(
            {'detail': '用户名或密码错误'},
            status=status.HTTP_401_UNAUTHORIZED
        )
    
    # 生成 token
    from rest_framework_simplejwt.tokens import RefreshToken
    refresh = RefreshToken.for_user(user)
    
    return Response({
        'access_token': str(refresh.access_token),
        'token_type': 'bearer'
    })


@csrf_exempt
@api_view(['POST'])
@permission_classes([AllowAny])
def register_view(request):
    """用户注册视图"""
    username = request.data.get('username')
    password = request.data.get('password')
    email = request.data.get('email', '')
    
    if not username or not password:
        return Response(
            {'detail': '用户名和密码不能为空'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # 检查用户名是否已存在
    if User.objects.filter(username=username).exists():
        return Response(
            {'detail': '用户名已被注册'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # 创建用户
    user = User.objects.create_user(
        username=username,
        password=password,
        email=email,
        is_admin=False  # 普通用户
    )
    
    return Response({
        'id': user.id,
        'username': user.username,
        'email': user.email,
        'is_admin': user.is_admin
    }, status=status.HTTP_201_CREATED)


@api_view(['GET'])
def me_view(request):
    """获取当前用户信息"""
    if not request.user.is_authenticated:
        return Response(
            {'detail': 'Not authenticated'},
            status=status.HTTP_401_UNAUTHORIZED
        )
    
    return Response({
        'id': request.user.id,
        'username': request.user.username,
        'email': request.user.email,
        'full_name': request.user.full_name or '',
        'is_active': request.user.is_active,
        'is_admin': request.user.is_admin
    })
