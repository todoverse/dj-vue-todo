/**
 * 用户状态管理 (Pinia Store)
 *
 * 💡 学习要点：
 * - Pinia 是 Vue3 官方推荐的状态管理库
 * - state: 响应式数据
 * - getters: 计算属性
 * - actions: 方法（支持 async/await）
 */

import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { login as apiLogin, register as apiRegister, getMe } from '../api/auth'

export const useUserStore = defineStore('user', () => {
  // ========== state（响应式数据） ==========
  const token = ref(localStorage.getItem('token') || '')
  const userInfo = ref(null)

  // ========== getters（计算属性） ==========
  const isLoggedIn = computed(() => !!token.value)
  const username = computed(() => userInfo.value?.username || '')
  const isAdmin = computed(() => !!userInfo.value?.is_admin)

  // ========== actions（方法） ==========

  /** 登录 */
  async function login(username, password) {
    const res = await apiLogin(username, password)
    token.value = res.access_token
    localStorage.setItem('token', res.access_token)
    // 登录成功后获取用户信息
    await fetchUserInfo()
    return res
  }

  /** 注册 */
  async function register(userData) {
    const res = await apiRegister(userData)
    return res
  }

  /** 获取当前用户信息 */
  async function fetchUserInfo() {
    try {
      userInfo.value = await getMe()
    } catch (e) {
      logout()
    }
  }

  /** 退出登录 */
  function logout() {
    token.value = ''
    userInfo.value = null
    localStorage.removeItem('token')
  }

  return {
    // state
    token,
    userInfo,
    // getters
    isLoggedIn,
    username,
    isAdmin,
    // actions
    login,
    register,
    fetchUserInfo,
    logout,
  }
})
