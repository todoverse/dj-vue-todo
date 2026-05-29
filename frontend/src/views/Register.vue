<template>
  <div class="min-h-screen flex items-center justify-center bg-gradient-to-br from-green-50 to-emerald-100">
    <div class="w-full max-w-md p-8 bg-white rounded-2xl shadow-xl">
      <!-- 标题 -->
      <div class="text-center mb-8">
        <h1 class="text-3xl font-bold text-gray-800">📝 创建账号</h1>
        <p class="text-gray-500 mt-2">注册一个新用户</p>
      </div>

      <!-- 注册表单 -->
      <a-form
        :model="formState"
        @finish="handleRegister"
        layout="vertical"
        size="large"
      >
        <!-- 用户名 -->
        <a-form-item
          name="username"
          :rules="[
            { required: true, message: '请输入用户名' },
            { min: 3, message: '用户名至少3个字符' },
          ]"
        >
          <a-input
            v-model:value="formState.username"
            placeholder="用户名（至少3个字符）"
            allow-clear
          />
        </a-form-item>

        <!-- 邮箱 -->
        <a-form-item
          name="email"
          :rules="[
            { required: true, message: '请输入邮箱' },
            { type: 'email', message: '请输入有效的邮箱地址' },
          ]"
        >
          <a-input
            v-model:value="formState.email"
            placeholder="邮箱"
            allow-clear
          />
        </a-form-item>

        <!-- 全名 -->
        <a-form-item name="full_name">
          <a-input
            v-model:value="formState.full_name"
            placeholder="全名（可选）"
            allow-clear
          />
        </a-form-item>

        <!-- 密码 -->
        <a-form-item
          name="password"
          :rules="[
            { required: true, message: '请输入密码' },
            { min: 6, message: '密码至少6个字符' },
          ]"
        >
          <a-input-password
            v-model:value="formState.password"
            placeholder="密码（至少6个字符）"
            allow-clear
          />
        </a-form-item>

        <!-- 注册按钮 -->
        <a-form-item>
          <a-button
            type="primary"
            html-type="submit"
            block
            :loading="loading"
            class="!rounded-lg !h-11 !text-base !bg-green-600 hover:!bg-green-700"
          >
            注 册
          </a-button>
        </a-form-item>

        <!-- 登录链接 -->
        <div class="text-center text-gray-500">
          已有账号？
          <router-link to="/login" class="text-green-500 hover:underline">
            去登录
          </router-link>
        </div>
      </a-form>
    </div>
  </div>
</template>

<script setup>
/**
 * 💡 学习要点：
 * - 表单验证规则（rules）
 * - reactive() 用于表单对象
 * - async/await 处理异步请求
 */

import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { message } from 'ant-design-vue'
import { useUserStore } from '../stores/user'

const router = useRouter()
const userStore = useUserStore()

const formState = reactive({
  username: '',
  email: '',
  full_name: '',
  password: '',
})

const loading = ref(false)

async function handleRegister() {
  loading.value = true
  try {
    await userStore.register(formState)
    message.success('注册成功！请登录')
    router.push('/login')
  } catch (e) {
    // 错误已在拦截器中处理
  } finally {
    loading.value = false
  }
}
</script>
