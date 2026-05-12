<template>
  <div>
    <h2>欢迎使用旅游业务管理系统</h2>
    <el-row :gutter="20" style="margin-top: 24px">
      <el-col :span="8" v-for="card in cards" :key="card.title">
        <el-card shadow="hover" class="dash-card" @click="$router.push(card.path)" v-if="card.show">
          <el-icon :size="32"><component :is="card.icon" /></el-icon>
          <h3>{{ card.title }}</h3>
          <p>{{ card.desc }}</p>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useUserStore } from '../stores/user'
import { MapLocation, Flag, Document, CircleClose, Tickets, DataAnalysis } from '@element-plus/icons-vue'

const store = useUserStore()

const cards = computed(() => [
  {
    title: '路线管理',
    desc: '管理旅游路线与价格',
    path: '/routes',
    icon: MapLocation,
    show: store.user?.role === 'route_manager',
  },
  {
    title: '旅游团管理',
    desc: '查看和管理旅游团',
    path: '/tour-groups',
    icon: Flag,
    show: ['route_manager', 'receptionist'].includes(store.user?.role),
  },
  {
    title: '申请管理',
    desc: '受理旅游申请',
    path: '/applications',
    icon: Document,
    show: store.user?.role === 'receptionist',
  },
  {
    title: '变更与取消',
    desc: '办理变更取消业务',
    path: '/cancellations',
    icon: CircleClose,
    show: store.user?.role === 'receptionist',
  },
  {
    title: '交款单管理',
    desc: '打印确认书与交款单',
    path: '/balance-notices',
    icon: Tickets,
    show: store.user?.role === 'collector',
  },
  {
    title: '财务导出',
    desc: '查看财务数据',
    path: '/financial-exports',
    icon: DataAnalysis,
    show: store.user?.role === 'accountant',
  },
])
</script>

<style scoped>
.dash-card {
  cursor: pointer;
  text-align: center;
  padding: 20px;
}
.dash-card:hover {
  background: #ecf5ff;
}
.dash-card h3 {
  margin: 12px 0 8px;
}
.dash-card p {
  color: #999;
  font-size: 14px;
}
</style>
