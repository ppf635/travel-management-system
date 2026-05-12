<template>
  <div>
    <div class="admin-page-header">
      <h2>财务数据导出</h2>
      <el-button type="primary" @click="handleGenerate" :loading="generating">导出前日数据</el-button>
    </div>

    <div class="admin-table-card">
      <el-table :data="exports" stripe v-loading="loading" class="data-table">
        <el-table-column prop="id" label="ID" width="60" />
        <el-table-column prop="export_date" label="导出日期" width="150" />
        <el-table-column label="交易笔数" width="120">
          <template #default="{ row }">
            {{ row.data?.total_count || 0 }}
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="创建时间" width="180" />
        <el-table-column label="详情">
          <template #default="{ row }">
            <div v-for="(p, idx) in (row.data?.payments || []).slice(0, 5)" :key="idx" style="font-size:12px;color:oklch(50% 0.008 85)">
              {{ p.applicant }} - {{ p.tour_group }} - {{ p.type || '订金' }} - {{ p.deposit_amount || p.amount }}
            </div>
            <span v-if="(row.data?.payments?.length || 0) > 5" style="color:oklch(65% 0.006 85);font-size:12px">
              ...共 {{ row.data.total_count }} 笔
            </span>
          </template>
        </el-table-column>
      </el-table>

      <div v-if="!loading && exports.length === 0" class="admin-empty-state">
        <p>暂无财务导出数据</p>
        <el-button type="primary" @click="handleGenerate" :loading="generating">导出数据</el-button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getFinancialExports, generateFinancialExport } from '../api/documents'
import { ElMessage } from 'element-plus'

const exports = ref([])
const loading = ref(false)
const generating = ref(false)

async function fetchData() {
  loading.value = true
  try {
    const res = await getFinancialExports()
    exports.value = res.data
  } finally {
    loading.value = false
  }
}

async function handleGenerate() {
  generating.value = true
  try {
    await generateFinancialExport()
    ElMessage.success('财务数据已导出')
    fetchData()
  } catch (err) {
    ElMessage.error(err.response?.data?.error || '导出失败')
  } finally {
    generating.value = false
  }
}

onMounted(fetchData)
</script>

<style scoped>
/* Uses shared admin classes from styles/admin.css */
</style>
