<template>
  <el-container class="layout">
    <el-header class="header">
      <span class="title">旅游业务管理系统</span>
      <div class="header-right">
        <span class="user-info">{{ store.user?.name }}（{{ roleLabel }}）</span>
        <el-button text @click="handleLogout">退出登录</el-button>
      </div>
    </el-header>
    <el-container>
      <el-aside width="200px" class="sidebar">
        <el-menu router :default-active="route.path" :default-openeds="defaultOpeneds">
          <el-menu-item index="/">
            <el-icon><House /></el-icon> 工作台
          </el-menu-item>
          <el-menu-item v-if="isRouteManager" index="/routes">
            <el-icon><MapLocation /></el-icon> 路线管理
          </el-menu-item>
          <el-menu-item v-if="isRouteManager || isReceptionist" index="/tour-groups">
            <el-icon><Flag /></el-icon> 旅游团管理
          </el-menu-item>
          <el-menu-item v-if="isReceptionist" index="/applications">
            <el-icon><Document /></el-icon> 申请管理
          </el-menu-item>
          <el-menu-item v-if="isReceptionist" index="/cancellations">
            <el-icon><CircleClose /></el-icon> 变更与取消
          </el-menu-item>
          <el-menu-item v-if="isCollector" index="/balance-notices">
            <el-icon><Tickets /></el-icon> 交款单管理
          </el-menu-item>
          <el-menu-item v-if="isAccountant" index="/financial-exports">
            <el-icon><DataAnalysis /></el-icon> 财务导出
          </el-menu-item>
        </el-menu>
      </el-aside>
      <el-main>
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useUserStore } from '../stores/user'
import { logout } from '../api/auth'
import { ElMessage } from 'element-plus'
import { House, MapLocation, Flag, Document, CircleClose, Tickets, DataAnalysis } from '@element-plus/icons-vue'

const store = useUserStore()
const route = useRoute()
const router = useRouter()

const roleLabels = {
  receptionist: '前台接待',
  collector: '催款员工',
  accountant: '会计',
  route_manager: '路线管理',
}
const roleLabel = computed(() => roleLabels[store.user?.role] || '')

const isRouteManager = computed(() => store.user?.role === 'route_manager')
const isReceptionist = computed(() => store.user?.role === 'receptionist')
const isCollector = computed(() => store.user?.role === 'collector')
const isAccountant = computed(() => store.user?.role === 'accountant')

const defaultOpeneds = computed(() => {
  if (['/routes'].includes(route.path)) return ['routes']
  if (route.path.startsWith('/applications')) return ['applications']
  return []
})

async function handleLogout() {
  await logout()
  store.clearUser()
  router.push('/login')
  ElMessage.success('已退出登录')
}
</script>

<style scoped>
.layout {
  min-height: 100vh;
}
.header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: oklch(55% 0.15 28);
  color: oklch(99.5% 0.002 85);
  padding: 0 20px;
}
.header .title {
  font-size: 18px;
  font-weight: bold;
}
.header-right {
  display: flex;
  align-items: center;
  gap: 16px;
}
.header-right :deep(.el-button--text) {
  color: oklch(99.5% 0.002 85 / 85%);
}
.header-right :deep(.el-button--text):hover {
  color: oklch(99.5% 0.002 85);
  background: oklch(99.5% 0.002 85 / 12%);
}
.sidebar {
  background: oklch(97% 0.005 85);
  border-right: 1px solid oklch(88% 0.01 85);
}
.el-main {
  background: oklch(97% 0.005 85);
  min-height: 0;
}
</style>
