<template>
  <div class="min-h-screen bg-gray-50">
    <!-- 顶部导航栏（与 Dashboard 一致） -->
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
          <a-menu-item key="Users">
            <router-link to="/users" class="flex items-center gap-2">
              <TeamOutlined />
              <span>用户管理</span>
            </router-link>
          </a-menu-item>
        </a-menu>
      </a-layout-sider>

      <a-layout-content class="p-6">
        <!-- 页面标题和新增按钮 -->
        <div class="flex justify-between items-center mb-6">
          <a-typography-title :level="2" class="!mb-0">👥 用户管理</a-typography-title>
          <a-button type="primary" @click="showAddModal">
            <PlusOutlined /> 新增用户
          </a-button>
        </div>

        <!-- 搜索栏 -->
        <a-card class="mb-4">
          <a-input-search
            v-model:value="searchText"
            placeholder="搜索用户名或邮箱"
            allow-clear
            @search="handleSearch"
            style="width: 300px"
          />
        </a-card>

        <!-- 用户表格 -->
        <a-card>
          <a-table
            :data-source="filteredUsers"
            :columns="columns"
            :loading="loading"
            :pagination="pagination"
            @change="handleTableChange"
            row-key="id"
          >
            <!-- 状态定制列 -->
            <template #bodyCell="{ column, record }">
              <template v-if="column.key === 'is_active'">
                <a-tag :color="record.is_active ? 'green' : 'red'">
                  {{ record.is_active ? '激活' : '禁用' }}
                </a-tag>
              </template>
              <template v-if="column.key === 'action'">
                <a-space>
                  <a-button type="link" size="small" @click="showEditModal(record)">
                    <EditOutlined /> 编辑
                  </a-button>
                  <a-popconfirm
                    title="确定删除该用户吗？"
                    ok-text="确定"
                    cancel-text="取消"
                    @confirm="handleDelete(record.id)"
                  >
                    <a-button type="link" danger size="small">
                      <DeleteOutlined /> 删除
                    </a-button>
                  </a-popconfirm>
                </a-space>
              </template>
            </template>
          </a-table>
        </a-card>
      </a-layout-content>
    </a-layout>

    <!-- 新增/编辑用户弹窗 -->
    <a-modal
      v-model:open="modalVisible"
      :title="isEdit ? '编辑用户' : '新增用户'"
      :confirm-loading="modalLoading"
      @ok="handleSubmit"
      @cancel="handleCancel"
    >
      <a-form
        ref="formRef"
        :model="formState"
        :rules="rules"
        layout="vertical"
        class="pt-4"
      >
        <a-form-item name="username" label="用户名">
          <a-input
            v-model:value="formState.username"
            placeholder="输入用户名"
            :disabled="isEdit"
          />
        </a-form-item>

        <!-- 仅新增时显示密码 -->
        <a-form-item v-if="!isEdit" name="password" label="密码">
          <a-input-password
            v-model:value="formState.password"
            placeholder="输入密码"
          />
        </a-form-item>

        <a-form-item name="email" label="邮箱">
          <a-input v-model:value="formState.email" placeholder="输入邮箱" />
        </a-form-item>

        <a-form-item name="full_name" label="全名">
          <a-input v-model:value="formState.full_name" placeholder="可选" />
        </a-form-item>

        <a-form-item name="is_active" label="状态">
          <a-switch
            v-model:checked="formState.is_active"
            checked-children="激活"
            un-checked-children="禁用"
          />
        </a-form-item>
      </a-form>
    </a-modal>
  </div>
</template>

<script setup>
/**
 * 👥 用户管理页面 - 完整 CRUD 示例
 *
 * 💡 学习要点：
 * - Table 组件（分页、加载状态、定制渲染）
 * - Form + Modal 组合（增改表单）
 * - Popconfirm 确认删除
 * - 搜索过滤（前端过滤示例）
 * - 执行流程：获取数据 → 渲染表格 → 编辑/删除/新增 → 刷新数据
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
} from '@ant-design/icons-vue'
import { useUserStore } from '../stores/user'
import { getUsers, createUser, updateUser, deleteUser } from '../api/users'

const router = useRouter()
const userStore = useUserStore()

// ========== 表格数据 ==========
const users = ref([])
const loading = ref(false)
const searchText = ref('')

// 表格列配置
const columns = [
  { title: 'ID', dataIndex: 'id', key: 'id', width: 80 },
  { title: '用户名', dataIndex: 'username', key: 'username' },
  { title: '邮箱', dataIndex: 'email', key: 'email' },
  { title: '全名', dataIndex: 'full_name', key: 'full_name' },
  { title: '状态', dataIndex: 'is_active', key: 'is_active' },
  { title: '创建时间', dataIndex: 'created_at', key: 'created_at' },
  { title: '操作', key: 'action', width: 150 },
]

// 分页配置
const pagination = reactive({
  current: 1,
  pageSize: 10,
  total: 0,
  showSizeChanger: true,
  showTotal: (total) => `共 ${total} 条`,
})

// 筛选后的用户列表
const filteredUsers = computed(() => {
  if (!searchText.value) return users.value
  const keyword = searchText.value.toLowerCase()
  return users.value.filter(
    (user) =>
      user.username.toLowerCase().includes(keyword) ||
      user.email.toLowerCase().includes(keyword)
  )
})

// ========== 模态框数据 ==========
const modalVisible = ref(false)
const modalLoading = ref(false)
const isEdit = ref(false)
const editingId = ref(null)
const formRef = ref()

const formState = reactive({
  username: '',
  password: '',
  email: '',
  full_name: '',
  is_active: true,
})

const rules = {
  username: [{ required: true, message: '请输入用户名' }],
  password: [{ required: true, message: '请输入密码' }],
  email: [
    { required: true, message: '请输入邮箱' },
    { type: 'email', message: '邮箱格式不正确' },
  ],
}

// ========== 方法 ==========

// 获取用户列表
async function fetchUsers() {
  loading.value = true
  try {
    const data = await getUsers({
      offset: (pagination.current - 1) * pagination.pageSize,
      limit: pagination.pageSize,
    })
    users.value = data
    pagination.total = data.length // 实际项目中后端返回总数
  } finally {
    loading.value = false
  }
}

// 表格分页变化
function handleTableChange(p) {
  pagination.current = p.current
  pagination.pageSize = p.pageSize
  fetchUsers()
}

// 搜索
function handleSearch() {
  pagination.current = 1
}

// 显示新增弹窗
function showAddModal() {
  isEdit.value = false
  editingId.value = null
  resetForm()
  modalVisible.value = true
}

// 显示编辑弹窗
function showEditModal(record) {
  isEdit.value = true
  editingId.value = record.id
  formState.username = record.username
  formState.email = record.email
  formState.full_name = record.full_name || ''
  formState.is_active = record.is_active
  modalVisible.value = true
}

// 提交表单
async function handleSubmit() {
  try {
    await formRef.value.validate()
    modalLoading.value = true

    if (isEdit.value) {
      // 更新用户
      await updateUser(editingId.value, {
        email: formState.email,
        full_name: formState.full_name,
        is_active: formState.is_active,
      })
      message.success('更新成功')
    } else {
      // 创建用户
      await createUser({
        username: formState.username,
        password: formState.password,
        email: formState.email,
        full_name: formState.full_name || null,
      })
      message.success('用户创建成功')
    }

    modalVisible.value = false
    fetchUsers() // 刷新数据
  } catch (e) {
    // 表单验证失败
  } finally {
    modalLoading.value = false
  }
}

// 取消弹窗
function handleCancel() {
  modalVisible.value = false
  resetForm()
}

// 重置表单
function resetForm() {
  formState.username = ''
  formState.password = ''
  formState.email = ''
  formState.full_name = ''
  formState.is_active = true
}

// 删除用户
async function handleDelete(id) {
  await deleteUser(id)
  message.success('删除成功')
  fetchUsers()
}

// 退出登录
function handleLogout() {
  userStore.logout()
  message.success('已退出登录')
  router.push('/login')
}

// 页面加载
onMounted(() => {
  // 如果不是管理员，提示并跳转首页
  if (!userStore.isAdmin) {
    message.error('权限不足，需要管理员身份')
    router.push('/')
    return
  }
  fetchUsers()
})
</script>
