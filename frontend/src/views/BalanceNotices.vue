<template>
  <div>
    <div class="admin-page-header">
      <h2>交款单管理</h2>
      <el-button type="primary" @click="handleGenerate" :loading="generating">生成交款单（前日已完成申请）</el-button>
    </div>

    <div class="admin-table-card">
      <el-table :data="notices" stripe v-loading="loading" class="data-table">
        <el-table-column prop="notice_code" label="交款单编号" width="160" />
        <el-table-column prop="applicant_name" label="责任人" width="100" />
        <el-table-column prop="tour_group_code" label="团代码" width="120" />
        <el-table-column prop="route_name" label="路线" />
        <el-table-column prop="departure_date" label="出发日期" width="110" />
        <el-table-column label="总价" width="100">
          <template #default="{ row }">{{ row.total_price }}</template>
        </el-table-column>
        <el-table-column label="已付订金" width="100">
          <template #default="{ row }">{{ row.deposit_paid }}</template>
        </el-table-column>
        <el-table-column label="余额" width="100">
          <template #default="{ row }">{{ row.balance_amount }}</template>
        </el-table-column>
        <el-table-column prop="due_date" label="支付期限" width="110" />
        <el-table-column label="打印" width="80">
          <template #default="{ row }">
            <el-tag :type="row.printed_at ? 'success' : 'info'" size="small">
              {{ row.printed_at ? '已打印' : '未打印' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="支付" width="80">
          <template #default="{ row }">
            <el-tag :type="row.is_paid ? 'success' : 'warning'" size="small">
              {{ row.is_paid ? '已付' : '未付' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="160" fixed="right">
          <template #default="{ row }">
            <el-button v-if="!row.printed_at" size="small" @click="handlePrint(row.id)">打印</el-button>
            <el-button v-if="!row.is_paid" size="small" type="success" @click="handlePay(row.id)">
              记录到账
            </el-button>
          </template>
        </el-table-column>
      </el-table>

      <div v-if="!loading && notices.length === 0" class="admin-empty-state">
        <p>暂无交款单记录</p>
        <el-button type="primary" @click="handleGenerate" :loading="generating">生成交款单</el-button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getBalanceNotices, generateBalanceNotices, printBalanceNotice, payBalanceNotice }
  from '../api/documents'
import { ElMessage, ElMessageBox } from 'element-plus'

const notices = ref([])
const loading = ref(false)
const generating = ref(false)

async function fetchData() {
  loading.value = true
  try {
    const res = await getBalanceNotices()
    notices.value = res.data
  } finally {
    loading.value = false
  }
}

async function handleGenerate() {
  generating.value = true
  try {
    const res = await generateBalanceNotices()
    ElMessage.success(res.data.message)
    fetchData()
  } catch (err) {
    ElMessage.error(err.response?.data?.error || '生成失败')
  } finally {
    generating.value = false
  }
}

async function handlePrint(id) {
  try {
    await printBalanceNotice(id)
    ElMessage.success('已标记为已打印')
    fetchData()
  } catch (err) {
    ElMessage.error(err.response?.data?.error || '操作失败')
  }
}

async function handlePay(id) {
  try {
    await ElMessageBox.confirm('确认余额已到账？', '确认')
    await payBalanceNotice(id)
    ElMessage.success('余额到账已记录')
    fetchData()
  } catch { /* cancelled */ }
}

onMounted(fetchData)
</script>

<style scoped>
/* Uses shared admin classes from styles/admin.css */
</style>
