/**
 * Axios 请求封装
 * - 自动携带 Token
 * - 统一错误处理
 * - 响应拦截
 */

import axios from 'axios'
import { message } from 'ant-design-vue'
import router from '../router'

// 创建 axios 实例
const request = axios.create({
  baseURL: '/api',
  timeout: 10000,
})

// 🔑 请求拦截器：自动添加 Token 到 Header
request.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => Promise.reject(error)
)

// 🔑 响应拦截器：统一处理错误
request.interceptors.response.use(
  (response) => response.data,
  (error) => {
    if (error.response) {
      const { status, data } = error.response

      switch (status) {
        case 401:
          // Token 过期或无效 → 清除登录状态，跳转登录页
          localStorage.removeItem('token')
          message.error('登录已过期，请重新登录')
          router.push('/login')
          break
        case 403:
          message.error('没有权限执行此操作')
          break
        case 404:
          message.error('请求的资源不存在')
          break
        default:
          message.error(data?.detail || '请求失败')
      }
    } else {
      message.error('网络连接失败，请检查网络')
    }
    return Promise.reject(error)
  }
)

export default request
