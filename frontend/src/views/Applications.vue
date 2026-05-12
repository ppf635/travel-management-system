<template>
  <div>
    <div class="admin-page-header">
      <h2>申请管理</h2>
      <el-button type="primary" @click="$router.push('/applications/new')">新建申请</el-button>
    </div>

    <div class="admin-filter-card">
      <el-form :inline="true" :model="search">
        <el-form-item label="团代码">
          <el-input v-model="search.tour_group_code" placeholder="模糊搜索" clearable @change="fetchData" />
        </el-form-item>
        <el-form-item label="出发日期">
          <el-date-picker v-model="search.departure_date" type="date" value-format="YYYY-MM-DD"
            placeholder="选择日期" @change="fetchData" />
        </el-form-item>
        <el-form-item label="责任人">
          <el-input v-model="search.name" placeholder="搜索姓名" clearable @change="fetchData" />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="search.status" placeholder="全部" clearable @change="fetchData">
            <el-option label="待录入参加者" value="pending_participants" />
            <el-option label="已完成" value="completed" />
            <el-option label="已取消" value="cancelled" />
          </el-select>
        </el-form-item>
      </el-form>
    </div>

    <div class="admin-table-card">
      <el-table :data="applications" stripe v-loading="loading" class="data-table">
        <el-table-column prop="id" label="ID" width="60" />
        <el-table-column prop="tour_group_code" label="团代码" width="120" />
        <el-table-column prop="route_name" label="路线" min-width="140" />
        <el-table-column prop="departure_date" label="出发日期" width="110" />
        <el-table-column prop="name" label="责任人" width="100" />
        <el-table-column prop="phone" label="电话" width="120" />
        <el-table-column label="人数" width="100">
          <template #default="{ row }">
            成{{ row.adult_count }} 小{{ row.child_count }}
          </template>
        </el-table-column>
        <el-table-column label="团费/订金" width="150">
          <template #default="{ row }">
            {{ row.total_price }} / {{ row.deposit_amount }}
          </template>
        </el-table-column>
        <el-table-column label="订金" width="80">
          <template #default="{ row }">
            <el-tag :type="row.deposit_paid ? 'success' : 'warning'" size="small">
              {{ row.deposit_paid ? '已付' : '未付' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="状态" width="120">
          <template #default="{ row }">
            <el-tag :type="statusType(row.status)" size="small">{{ statusLabel(row.status) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="100">
          <template #default="{ row }">
            <el-button size="small" @click="$router.push(`/applications/${row.id}`)">详情</el-button>
          </template>
        </el-table-column>
      </el-table>

      <div v-if="!loading && applications.length === 0" class="admin-empty-state">
        <p>暂无申请记录</p>
        <el-button type="primary" @click="$router.push('/applications/new')">新建申请</el-button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { getApplications } from '../api/applications'

const applications = ref([])
const loading = ref(false)
const search = reactive({ tour_group_code: '', departure_date: '', name: '', status: '' })

function statusType(s) {
  return { pending_participants: 'warning', completed: 'success', cancelled: 'danger' }[s] || 'info'
}
function statusLabel(s) {
  return { pending_participants: '待录入参加者', completed: '已完成', cancelled: '已取消' }[s] || s
}

async function fetchData() {
  loading.value = true
  try {
    const params = {}
    if (search.tour_group_code) params.tour_group_code = search.tour_group_code
    if (search.departure_date) params.departure_date = search.departure_date
    if (search.name) params.name = search.name
    if (search.status) params.status = search.status
    const res = await getApplications(params)
    applications.value = res.data
  } finally {
    loading.value = false
  }
}

onMounted(fetchData)
</script>

<style scoped>
/* Uses shared admin classes from styles/admin.css */
</style>
