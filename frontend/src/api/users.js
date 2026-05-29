/**
 * 用户管理 API - CRUD 操作
 * Django 后端 URL 需要尾部斜杠
 */
import request from './request'

// 获取用户列表（分页）
export function getUsers(params = {}) {
  return request.get('/users/', { params })
}

// 获取单个用户
export function getUser(id) {
  return request.get(`/users/${id}/`)
}

// 创建用户（管理员）
export function createUser(data) {
  return request.post('/users/', data)
}

// 更新用户
export function updateUser(id, data) {
  return request.put(`/users/${id}/`, data)
}

// 删除用户
export function deleteUser(id) {
  return request.delete(`/users/${id}/`)
}