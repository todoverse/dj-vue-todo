<template>
  <a-config-provider :locale="zhCN">
    <!-- 路由视图：页面内容在这里渲染 -->
    <router-view />
  </a-config-provider>
</template>

<script setup>
import zhCN from 'ant-design-vue/es/locale/zh_CN'
</script>
