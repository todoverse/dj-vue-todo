# Django + DRF Todo 项目

这是一个基于 **Django + Django REST Framework** 的全栈 Todo 应用，是对原有 Vue + FastAPI 项目的改造版本。

## 🎯 项目特点

- **权限分离**: 普通用户只能管理自己的 Todo，管理员额外拥有用户管理权限
- **RESTful API**: 使用 Django REST Framework 构建标准化 API
- **JWT 认证**: 使用 SimpleJWT 进行身份验证
- **跨域支持**: 支持前端 Vue 应用跨域访问

## 🏗️ 技术栈

### 后端 (Django + DRF)
- Django 6.0.5
- Django REST Framework 3.17.1
- django-cors-headers 4.9.0
- djangorestframework-simplejwt 5.5.1
- SQLite 数据库

### 前端 (保持不变)
- Vue 3.4.21
- Vite 5.1.6
- Ant Design Vue 4.1.2
- Pinia 状态管理

## 📁 项目结构

```
django-todo-admin/
├── backend/                 # Django 后端
│   ├── core/               # 项目配置 (settings, urls, wsgi)
│   ├── todos/              # Todo 应用
│   │   ├── models.py        # Todo 模型
│   │   ├── serializers.py  # DRF 序列化器
│   │   ├── views.py         # DRF 视图集
│   │   ├── urls.py          # 应用路由
│   │   └── admin.py         # Django Admin 配置
│   ├── users/              # 用户管理应用
│   │   ├── models.py        # CustomUser 模型 (扩展 is_admin 字段)
│   │   └── ...
│   ├── manage.py           # Django 管理脚本
│   ├── db.sqlite3          # SQLite 数据库
│   └── .venv/              # UV 虚拟环境
├── frontend/               # Vue 前端 (与原项目相同)
│   ├── src/
│   │   ├── views/Todos.vue # Todo 页面
│   │   ├── views/Users.vue # 用户管理页面 (仅管理员可见)
│   │   └── stores/user.js   # 用户状态管理
│   └── package.json
└── README.md               # 本文档
```

## 🚀 快速启动

### 后端启动
```bash
cd backend
# 激活虚拟环境
source .venv/bin/activate
# 启动开发服务器
python manage.py runserver 0.0.0.0:8000
```

### 前端启动
```bash
cd frontend
# 安装依赖 (首次)
yarn install
# 启动开发服务器
yarn dev
```

## 👤 账号信息

### 管理员账号
- **用户名**: `admin`
- **密码**: `admin123`
- **权限**: 可访问用户管理和 Todo 功能

### 普通用户
- 通过前端注册功能创建
- **权限**: 仅可访问 Todo 功能

## 🔌 API 接口

### 认证相关
- `POST /api/auth/login` - 用户登录
- `POST /api/auth/register` - 用户注册
- `GET /api/auth/me` - 获取当前用户信息

### Todo 相关
- `GET /api/todos/` - 获取当前用户的 Todo 列表
- `POST /api/todos/` - 创建新 Todo
- `PUT /api/todos/{id}` - 更新 Todo
- `DELETE /api/todos/{id}` - 删除 Todo
- `PATCH /api/todos/{id}/toggle_complete` - 切换完成状态

### 用户管理 (仅管理员)
- `GET /api/users/` - 获取所有用户列表
- `GET /api/users/{id}` - 获取指定用户信息

## 🔧 开发说明

### 权限控制
- 普通用户访问 `/users` 会被重定向到首页
- 管理员可以看到和操作所有功能
- Todo 数据按用户隔离，用户只能操作自己的数据

### 数据库
- 使用 SQLite，数据存储在 `db.sqlite3`
- 模型变更时执行：`python manage.py makemigrations && python manage.py migrate`

### 前端适配
- API 路径与原 FastAPI 项目保持一致 (`/api/todos/`, `/api/users/`)
- 前端无需修改即可兼容

## 📝 开发日志

- 2026-05-20: 项目创建，基于 UV + Django + DRF 重构
- 实现了完整的权限分离逻辑
- 保持了与原前端项目的兼容性
- 使用 JWT 认证替代原 Token 认证

## 🆘 常见问题

**Q: 前端访问 API 报 CORS 错误？**
A: 确保后端服务器已启动，并检查 `CORS_ALLOWED_ORIGINS` 配置

**Q: 如何创建新用户？**
A: 通过前端注册页面，或使用 Django Admin (`/admin/`)

**Q: 数据库文件在哪里？**
A: SQLite 数据库为 `backend/db.sqlite3`

---

**项目状态**: ✅ 完成  
**最后更新**: 2026-05-20