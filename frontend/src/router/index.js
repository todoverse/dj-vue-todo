import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '../stores/user'

// 路由配置
const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/Login.vue'),
    meta: { requiresAuth: false },
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('../views/Register.vue'),
    meta: { requiresAuth: false },
  },
  {
    path: '/',
    name: 'Dashboard',
    component: () => import('../views/Dashboard.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/todos',
    name: 'Todos',
    component: () => import('../views/Todos.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/users',
    name: 'Users',
    component: () => import('../views/Users.vue'),
    meta: { requiresAuth: true, requiresAdmin: true },
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

// 🔑 路由守卫：检查登录状态和管理员权限
router.beforeEach((to, from, next) => {
  const userStore = useUserStore()

  if (to.meta.requiresAuth && !userStore.isLoggedIn) {
    // 需要登录但未登录 → 跳转登录页
    next({ name: 'Login' })
  } else if (to.meta.requiresAdmin && !userStore.isAdmin) {
    // 需要管理员权限但不是管理员 → 跳转首页
    next({ name: 'Dashboard' })
  } else if ((to.name === 'Login' || to.name === 'Register') && userStore.isLoggedIn) {
    // 已登录用户访问登录/注册页 → 跳转首页
    next({ name: 'Dashboard' })
  } else {
    next()
  }
})

export default router
