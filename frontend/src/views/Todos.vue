<template>
  <div class="min-h-screen bg-gray-50">
    <!-- 顶部导航栏 -->
    <a-layout-header class="!bg-white !px-6 flex items-center justify-between shadow-sm">
      <div class="flex items-center gap-2">
        <RocketOutlined class="text-2xl text-blue-500" />
        <span class="text-xl font-bold text-gray-800">Vue FastAPI App</span>
      </div>
      <div class="flex items-center gap-4">
        <span class="text-gray-600">👋 你好，{{ userStore.username }}</span>
        <a-button type="primary" danger @click="handleLogout">
          <LogoutOutlined /> 退出
        </a-button>
      </div>
    </a-layout-header>

    <a-layout class="bg-gray-50">
      <a-layout-sider width="200" class="!bg-white shadow-sm">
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
        <!-- 页面标题 + 新建按钮 -->
        <div class="flex justify-between items-center mb-6">
          <a-typography-title :level="2" class="!mb-0">✅ 我的待办</a-typography-title>
          <a-button type="primary" @click="showModal">
            <PlusOutlined /> 新建待办
          </a-button>
        </div>

        <!-- 筛选栏 -->
        <a-card class="mb-4">
          <div class="flex items-center gap-4">
            <span class="text-gray-500">筛选：</span>
            <a-radio-group v-model:value="filterStatus" button-style="solid">
              <a-radio-button value="all">全部</a-radio-button>
              <a-radio-button value="active">未完成</a-radio-button>
              <a-radio-button value="completed">已完成</a-radio-button>
            </a-radio-group>
            <a-input-search
              v-model:value="searchText"
              placeholder="搜索待办标题"
              allow-clear
              style="width: 250px"
            />
          </div>
        </a-card>

        <!-- Todo 列表 -->
        <a-card v-if="loading">
          <a-skeleton active :paragraph="{ rows: 3 }" />
        </a-card>

        <div v-else>
          <a-empty v-if="filteredTodos.length === 0" description="暂无待办事项" />

          <div v-for="todo in filteredTodos" :key="todo.id" class="mb-3">
            <a-card
              :class="todo.completed ? 'opacity-60' : ''"
              class="hover:shadow-md transition-shadow"
              size="small"
            >
              <div class="flex items-center gap-3">
                <!-- 完成状态勾选 -->
                <a-checkbox
                  :checked="todo.completed"
                  @change="toggleComplete(todo)"
                />
                <!-- 内容区 -->
                <div class="flex-1 min-w-0">
                  <div
                    :class="todo.completed ? 'line-through text-gray-400' : 'text-gray-800'"
                    class="font-medium truncate"
                  >
                    {{ todo.title }}
                  </div>
                  <div v-if="todo.description" class="text-sm text-gray-500 truncate">
                    {{ todo.description }}
                  </div>
                </div>
                <!-- 操作按钮 -->
                <a-space>
                  <a-button type="link" size="small" @click="editTodo(todo)">
                    <EditOutlined />
                  </a-button>
                  <a-popconfirm
                    title="确定删除该待办吗？"
                    ok-text="确定"
                    cancel-text="取消"
                    @confirm="deleteTodo(todo.id)"
                  >
                    <a-button type="link" danger size="small">
                      <DeleteOutlined />
                    </a-button>
                  </a-popconfirm>
                </a-space>
              </div>
            </a-card>
          </div>
        </div>
      </a-layout-content>
    </a-layout>

    <!-- 新建/编辑弹窗 -->
    <a-modal
      v-model:open="modalVisible"
      :title="isEdit ? '编辑待办' : '新建待办'"
      :confirm-loading="modalLoading"
      @ok="handleSubmit"
      @cancel="handleCancel"
    >
      <a-form ref="formRef" :model="formState" :rules="rules" layout="vertical" class="pt-4">
        <a-form-item name="title" label="标题">
          <a-input v-model:value="formState.title" placeholder="输入待办标题" />
        </a-form-item>
        <a-form-item name="description" label="描述（可选）">
          <a-textarea
            v-model:value="formState.description"
            placeholder="输入描述..."
            :rows="3"
          />
        </a-form-item>
        <a-form-item name="completed" label="状态">
          <a-switch
            v-model:checked="formState.completed"
            checked-children="已完成"
            un-checked-children="未完成"
          />
        </a-form-item>
      </a-form>
    </a-modal>
  </div>
</template>

<script setup>
/**
 * ✅ 我的待办页面
 * 所有登录用户可用，只能操作自己的待办事项
 *
 * 功能：新建、编辑、删除、完成/取消完成、搜索、筛选
 */

import { ref, reactive, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { message } from 'ant-design-vue'
import {
  HomeOutlined,
  TeamOutlined,
  LogoutOutlined,
  RocketOutlined,
  PlusOutlined,
  EditOutlined,
  DeleteOutlined,
  CheckSquareOutlined,
} from '@ant-design/icons-vue'
import { useUserStore } from '../stores/user'
import { getTodos, createTodo, updateTodo, deleteTodo as apiDeleteTodo } from '../api/todos'

const router = useRouter()
const userStore = useUserStore()

// ========== 数据 ==========
const todos = ref([])
const loading = ref(false)
const filterStatus = ref('all')
const searchText = ref('')

// 筛选后的列表
const filteredTodos = computed(() => {
  let result = todos.value

  // 按完成状态筛选
  if (filterStatus.value === 'active') {
    result = result.filter((t) => !t.completed)
  } else if (filterStatus.value === 'completed') {
    result = result.filter((t) => t.completed)
  }

  // 按标题搜索
  if (searchText.value) {
    const kw = searchText.value.toLowerCase()
    result = result.filter((t) => t.title.toLowerCase().includes(kw))
  }

  return result
})

// ========== 弹窗 ==========
const modalVisible = ref(false)
const modalLoading = ref(false)
const isEdit = ref(false)
const editingId = ref(null)
const formRef = ref()

const formState = reactive({
  title: '',
  description: '',
  completed: false,
})

const rules = {
  title: [{ required: true, message: '请输入待办标题' }],
}

// ========== 方法 ==========

// 获取 Todo 列表
async function fetchTodos() {
  loading.value = true
  try {
    todos.value = await getTodos()
  } finally {
    loading.value = false
  }
}

// 切换完成状态
async function toggleComplete(todo) {
  await updateTodo(todo.id, { completed: !todo.completed })
  todo.completed = !todo.completed
}

// 删除 Todo
async function deleteTodo(id) {
  await apiDeleteTodo(id)
  message.success('已删除')
  fetchTodos()
}

// 显示新建弹窗
function showModal() {
  isEdit.value = false
  editingId.value = null
  formState.title = ''
  formState.description = ''
  formState.completed = false
  modalVisible.value = true
}

// 显示编辑弹窗
function editTodo(todo) {
  isEdit.value = true
  editingId.value = todo.id
  formState.title = todo.title
  formState.description = todo.description || ''
  formState.completed = todo.completed
  modalVisible.value = true
}

// 提交表单
async function handleSubmit() {
  try {
    await formRef.value.validate()
    modalLoading.value = true

    if (isEdit.value) {
      await updateTodo(editingId.value, {
        title: formState.title,
        description: formState.description || null,
        completed: formState.completed,
      })
      message.success('更新成功')
    } else {
      await createTodo({
        title: formState.title,
        description: formState.description || null,
      })
      message.success('创建成功')
    }

    modalVisible.value = false
    fetchTodos()
  } catch (e) {
    // 表单验证失败
  } finally {
    modalLoading.value = false
  }
}

// 取消弹窗
function handleCancel() {
  modalVisible.value = false
}

// 退出登录
function handleLogout() {
  userStore.logout()
  message.success('已退出登录')
  router.push('/login')
}

// 页面加载
onMounted(() => {
  fetchTodos()
})
</script>
