/**
 * 认证相关 API
 * Django 后端使用 JSON 格式登录 + 尾部斜杠
 */
import request from './request'

// 用户登录
export function login(username, password) {
  return request.post('/auth/login/', {
    username,
    password,
  })
}

// 用户注册
export function register(data) {
  return request.post('/auth/register/', data)
}

// 获取当前用户信息
export function getMe() {
  return request.get('/auth/me/')
}