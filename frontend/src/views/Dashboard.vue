<template>
  <div class="min-h-screen bg-gray-50">
    <!-- 顶部导航栏 -->
    <a-layout-header class="!bg-white !px-6 flex items-center justify-between shadow-sm">
      <div class="flex items-center gap-2">
        <RocketOutlined class="text-2xl text-blue-500" />
        <span class="text-xl font-bold text-gray-800">Vue FastAPI App</span>
      </div>
      <div class="flex items-center gap-4">
        <span class="text-gray-600">👋 你好，{{ userStore.username || '访客' }}</span>
        <a-button type="primary" danger @click="handleLogout">
          <LogoutOutlined /> 退出
        </a-button>
      </div>
    </a-layout-header>

    <!-- 主内容区 -->
    <a-layout class="bg-gray-50">
      <a-layout-sider width="200" class="!bg-white shadow-sm">
        <!-- 侧边菜单 -->
        <a-menu mode="inline" :selected-keys="[$route.name]" class="!border-none">
          <a-menu-item key="Dashboard">
            <router-link to="/" class="flex items-center gap-2">
              <HomeOutlined />
              <span>首页</span>
            </router-link>
          </a-menu-item>
          <a-menu-item key="Todos">
            <router-link to="/todos" class="flex items-center gap-2">
              <CheckSquareOutlined />
              <span>我的待办</span>
            </router-link>
          </a-menu-item>
          <!-- 仅管理员可见：用户管理 -->
          <a-menu-item key="Users" v-if="userStore.isAdmin">
            <router-link to="/users" class="flex items-center gap-2">
              <TeamOutlined />
              <span>用户管理</span>
            </router-link>
          </a-menu-item>
        </a-menu>
      </a-layout-sider>

      <a-layout-content class="p-6">
        <!-- 欢迎卡片 -->
        <div class="mb-6">
          <a-typography-title :level="2">🎉 欢迎使用！</a-typography-title>
          <a-typography-text class="text-gray-500">
            这是一个完整的全栈学习项目，包含认证 + CRUD 功能
          </a-typography-text>
        </div>

        <!-- 功能卡片网格 -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-6">
          <!-- Todo 卡片 -->
          <a-card class="hover:shadow-lg transition-shadow cursor-pointer" @click="$router.push('/todos')">
            <div class="flex items-start gap-4">
              <div class="p-3 bg-orange-100 rounded-lg">
                <CheckSquareOutlined class="text-2xl text-orange-600" />
              </div>
              <div>
                <h3 class="text-lg font-semibold mb-1">我的待办</h3>
                <p class="text-gray-500 text-sm">
                  管理个人待办事项，支持完成/筛选
                </p>
              </div>
            </div>
          </a-card>

          <!-- 认证功能卡片 -->
          <a-card class="hover:shadow-lg transition-shadow">
            <div class="flex items-start gap-4">
              <div class="p-3 bg-green-100 rounded-lg">
                <SafetyOutlined class="text-2xl text-green-600" />
              </div>
              <div>
                <h3 class="text-lg font-semibold mb-1">JWT 认证</h3>
                <p class="text-gray-500 text-sm">
                  登录/注册、Token 持久化、路由守卫
                </p>
              </div>
            </div>
          </a-card>

          <!-- 用户管理卡片（仅管理员可见） -->
          <a-card
            v-if="userStore.isAdmin"
            class="hover:shadow-lg transition-shadow cursor-pointer"
            @click="$router.push('/users')"
          >
            <div class="flex items-start gap-4">
              <div class="p-3 bg-purple-100 rounded-lg">
                <TeamOutlined class="text-2xl text-purple-600" />
              </div>
              <div>
                <h3 class="text-lg font-semibold mb-1">用户管理</h3>
                <p class="text-gray-500 text-sm">
                  完整的增删改查、搜索、分页
                </p>
              </div>
            </div>
          </a-card>
        </div>

        <!-- 快速操作 -->
        <a-card title="快速操作">
          <div class="flex gap-4">
            <a-button type="primary" @click="$router.push('/todos')">
              <CheckSquareOutlined /> 我的待办
            </a-button>
            <!-- 仅管理员可见：管理用户 -->
            <a-button v-if="userStore.isAdmin" type="primary" @click="$router.push('/users')">
              <TeamOutlined /> 管理用户
            </a-button>
            <a-button @click="showUserInfo = true">
              <UserOutlined /> 查看我的信息
            </a-button>
          </div>
        </a-card>
      </a-layout-content>
    </a-layout>

    <!-- 用户信息弹窗 -->
    <a-modal v-model:open="showUserInfo" title="我的信息" :footer="null">
      <div v-if="userStore.userInfo" class="space-y-3">
        <p><strong>用户名：</strong>{{ userStore.userInfo.username }}</p>
        <p><strong>邮箱：</strong>{{ userStore.userInfo.email }}</p>
        <p><strong>全名：</strong>{{ userStore.userInfo.full_name || '-' }}</p>
        <p><strong>状态：</strong>
          <a-tag :color="userStore.userInfo.is_active ? 'green' : 'red'">
            {{ userStore.userInfo.is_active ? '已激活' : '已禁用' }}
          </a-tag>
        </p>
      </div>
    </a-modal>
  </div>
</template>

<script setup>
/**
 * 🏠 首页仪表盘
 * 
 * 💡 学习要点：
 * - Layout 布局组件（Header/Sider/Content）
 * - 动态菜单（根据路由高亮）
 * - Grid 响应式布局（grid-cols-1 md:grid-cols-3）
 * - Modal 弹窗控制（v-model:open）
 * - 从 Store 读取用户信息
 */

import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { message } from 'ant-design-vue'
import {
  HomeOutlined,
  TeamOutlined,
  LogoutOutlined,
  RocketOutlined,
  SafetyOutlined,
  CheckSquareOutlined,
  UserOutlined,
} from '@ant-design/icons-vue'
import { useUserStore } from '../stores/user'

const router = useRouter()
const userStore = useUserStore()

// 控制弹窗显示
const showUserInfo = ref(false)

// 页面加载时获取用户信息
onMounted(() => {
  if (!userStore.userInfo) {
    userStore.fetchUserInfo()
  }
})

// 退出登录
function handleLogout() {
  userStore.logout()
  message.success('已退出登录')
  router.push('/login')
}
</script>
