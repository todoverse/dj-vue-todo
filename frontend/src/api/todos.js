/**
 * Todo API 请求封装
 * Django 后端 URL 需要尾部斜杠
 */

import request from './request'

export function getTodos(params) {
  return request.get(`/todos/`, { params })
}

export function getTodo(id) {
  return request.get(`/todos/${id}/`)
}

export function createTodo(data) {
  return request.post(`/todos/`, data)
}

export function updateTodo(id, data) {
  return request.put(`/todos/${id}/`, data)
}

export function deleteTodo(id) {
  return request.delete(`/todos/${id}/`)
}