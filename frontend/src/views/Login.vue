<template>
  <div class="min-h-screen flex items-center justify-center bg-gradient-to-br from-blue-50 to-indigo-100">
    <div class="w-full max-w-md p-8 bg-white rounded-2xl shadow-xl">
      <!-- 标题 -->
      <div class="text-center mb-8">
        <h1 class="text-3xl font-bold text-gray-800">👋 欢迎回来</h1>
        <p class="text-gray-500 mt-2">登录你的账号</p>
      </div>

      <!-- 登录表单 -->
      <a-form
        :model="formState"
        @finish="handleLogin"
        layout="vertical"
        size="large"
      >
        <!-- 用户名 -->
        <a-form-item
          name="username"
          :rules="[{ required: true, message: '请输入用户名' }]"
        >
          <a-input
            v-model:value="formState.username"
            placeholder="用户名"
            allow-clear
          >
            <template #prefix>
              <UserOutlined />
            </template>
          </a-input>
        </a-form-item>

        <!-- 密码 -->
        <a-form-item
          name="password"
          :rules="[{ required: true, message: '请输入密码' }]"
        >
          <a-input-password
            v-model:value="formState.password"
            placeholder="密码"
            allow-clear
          >
            <template #prefix>
              <LockOutlined />
            </template>
          </a-input-password>
        </a-form-item>

        <!-- 登录按钮 -->
        <a-form-item>
          <a-button
            type="primary"
            html-type="submit"
            block
            :loading="loading"
            class="!rounded-lg !h-11 !text-base"
          >
            登 录
          </a-button>
        </a-form-item>

        <!-- 注册链接 -->
        <div class="text-center text-gray-500">
          还没有账号？
          <router-link to="/register" class="text-blue-500 hover:underline">
            立即注册
          </router-link>
        </div>
      </a-form>
    </div>
  </div>
</template>

<script setup>
/**
 * 💡 学习要点：
 * - <template>：Vue 的模板语法，类似 HTML 但更强大
 * - ref() / reactive()：创建响应式数据
 * - v-model：双向数据绑定（表单输入 ↔ 数据）
 * - @事件：绑定事件处理器
 * - router-link：声明式导航
 * - :属性：动态绑定 props
 */

import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { message } from 'ant-design-vue'
import { UserOutlined, LockOutlined } from '@ant-design/icons-vue'
import { useUserStore } from '../stores/user'

const router = useRouter()
const userStore = useUserStore()

// 表单数据（reactive 适合对象）
const formState = reactive({
  username: '',
  password: '',
})

// 加载状态
const loading = ref(false)

// 处理登录
async function handleLogin() {
  loading.value = true
  try {
    await userStore.login(formState.username, formState.password)
    message.success('登录成功！')
    router.push('/')
  } catch (e) {
    // 错误已在拦截器中处理
  } finally {
    loading.value = false
  }
}
</script>
