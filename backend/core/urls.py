from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse
from todos.auth_views import login_view, register_view, me_view


def api_root(request):
    """API 根路径"""
    return JsonResponse({
        "message": "Django Todo API",
        "docs": "/admin/",
        "version": "1.0.0"
    })

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('todos.urls')),  # Todo API (Router 会处理尾部斜杠)
    path('api/auth/login/', login_view, name='login'),
    path('api/auth/register/', register_view, name='register'),
    path('api/auth/me/', me_view, name='me'),
    path('', api_root),  # 根路径
]