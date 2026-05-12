<template>
  <div>
    <div class="admin-page-header">
      <h2>旅游团管理</h2>
      <el-button v-if="canCreate" type="primary" @click="openDialog()">新建旅游团</el-button>
    </div>

    <div class="admin-filter-card">
      <el-form :inline="true" :model="search">
        <el-form-item label="团代码">
          <el-input v-model="search.code" placeholder="模糊搜索" clearable @change="fetchData" />
        </el-form-item>
        <el-form-item label="出发日期">
          <el-date-picker v-model="search.departure_date" type="date" placeholder="选择日期"
            value-format="YYYY-MM-DD" @change="fetchData" />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="search.status" placeholder="全部" clearable @change="fetchData">
            <el-option label="开放报名" value="open" />
            <el-option label="名额已满" value="full" />
            <el-option label="已出发" value="departed" />
            <el-option label="已取消" value="cancelled" />
          </el-select>
        </el-form-item>
      </el-form>
    </div>

    <div class="admin-table-card">
      <el-table :data="groups" stripe v-loading="loading" class="data-table">
        <el-table-column prop="code" label="团代码" width="120" />
        <el-table-column prop="route_name" label="路线" />
        <el-table-column prop="departure_date" label="出发日期" width="120" />
        <el-table-column prop="application_deadline" label="截止日期" width="120" />
        <el-table-column label="名额" width="120">
          <template #default="{ row }">
            {{ row.current_count?.total || 0 }} / {{ row.max_capacity }}
          </template>
        </el-table-column>
        <el-table-column prop="adult_price" label="大人价" width="100" />
        <el-table-column prop="child_price" label="小孩价" width="100" />
        <el-table-column label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="statusType(row.status)" size="small">{{ statusLabel(row.status) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="160" v-if="canEdit">
          <template #default="{ row }">
            <el-button size="small" @click="openDialog(row)" :disabled="row.status !== 'open'">编辑</el-button>
            <el-button size="small" type="danger" @click="handleCancel(row.id)"
              :disabled="row.status === 'cancelled' || row.status === 'departed'">取消</el-button>
          </template>
        </el-table-column>
      </el-table>

      <div v-if="!loading && groups.length === 0" class="admin-empty-state">
        <p>暂无旅游团数据</p>
      </div>
    </div>

    <!-- 新建/编辑对话框 -->
    <el-dialog :title="isEdit ? '编辑旅游团' : '新建旅游团'" v-model="dialogVisible" width="550px">
      <el-form :model="form" label-width="120px">
        <el-form-item label="旅游路线" required>
          <el-select v-model="form.route" placeholder="选择路线" :disabled="isEdit">
            <el-option v-for="r in activeRoutes" :key="r.id" :label="r.name" :value="r.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="旅游团代码" required>
          <el-input v-model="form.code" placeholder="如 TG-2026-001" />
        </el-form-item>
        <el-form-item label="出发日期" required>
          <el-date-picker v-model="form.departure_date" type="date" value-format="YYYY-MM-DD" />
        </el-form-item>
        <el-form-item label="申请截止日期" required>
          <el-date-picker v-model="form.application_deadline" type="date" value-format="YYYY-MM-DD" />
        </el-form-item>
        <el-form-item label="名额上限" required>
          <el-input-number v-model="form.max_capacity" :min="1" :max="999" />
        </el-form-item>
        <el-form-item label="大人价格" required>
          <el-input-number v-model="form.adult_price" :min="0" :precision="2" />
        </el-form-item>
        <el-form-item label="小孩价格" required>
          <el-input-number v-model="form.child_price" :min="0" :precision="2" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSave" :loading="saving">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { getTourGroups, createTourGroup, updateTourGroup, cancelTourGroup } from '../api/tours'
import { getRoutes } from '../api/routes'
import { useUserStore } from '../stores/user'
import { ElMessage, ElMessageBox } from 'element-plus'

const store = useUserStore()
const canCreate = computed(() => ['route_manager', 'receptionist'].includes(store.user?.role))
const canEdit = computed(() => store.user?.role === 'route_manager')

const groups = ref([])
const loading = ref(false)
const search = reactive({ code: '', departure_date: '', status: '' })
const activeRoutes = ref([])

const dialogVisible = ref(false)
const isEdit = ref(false)
const editId = ref(null)
const saving = ref(false)
const form = reactive({
  route: null, code: '', departure_date: '', application_deadline: '',
  max_capacity: 30, adult_price: 0, child_price: 0,
})

function statusType(s) {
  return { open: 'success', full: 'warning', departed: 'info', cancelled: 'danger' }[s] || 'info'
}
function statusLabel(s) {
  return { open: '开放报名', full: '名额已满', departed: '已出发', cancelled: '已取消' }[s] || s
}

async function fetchData() {
  loading.value = true
  try {
    const params = {}
    if (search.code) params.code = search.code
    if (search.departure_date) params.departure_date = search.departure_date
    if (search.status) params.status = search.status
    const res = await getTourGroups(params)
    groups.value = res.data
  } finally {
    loading.value = false
  }
}

async function fetchRoutes() {
  const res = await getRoutes()
  activeRoutes.value = res.data.filter(r => r.is_active && r.price_published)
}

function openDialog(row) {
  if (row) {
    isEdit.value = true
    editId.value = row.id
    form.route = row.route
    form.code = row.code
    form.departure_date = row.departure_date
    form.application_deadline = row.application_deadline
    form.max_capacity = row.max_capacity
    form.adult_price = row.adult_price
    form.child_price = row.child_price
  } else {
    isEdit.value = false
    editId.value = null
    Object.assign(form, {
      route: null, code: '', departure_date: '', application_deadline: '',
      max_capacity: 30, adult_price: 0, child_price: 0,
    })
  }
  dialogVisible.value = true
}

async function handleSave() {
  saving.value = true
  try {
    const data = { ...form }
    if (isEdit.value) {
      await updateTourGroup(editId.value, data)
      ElMessage.success('旅游团已更新')
    } else {
      await createTourGroup(data)
      ElMessage.success('旅游团已创建')
    }
    dialogVisible.value = false
    fetchData()
  } catch (err) {
    const msg = typeof err.response?.data === 'object' ? JSON.stringify(err.response.data) : (err.response?.data?.error || '操作失败')
    ElMessage.error(msg)
  } finally {
    saving.value = false
  }
}

async function handleCancel(id) {
  try {
    await ElMessageBox.confirm('确定取消该旅游团？', '提示')
    await cancelTourGroup(id)
    ElMessage.success('已取消')
    fetchData()
  } catch { /* cancelled */ }
}

onMounted(() => {
  fetchData()
  fetchRoutes()
})
</script>

<style scoped>
/* Uses shared admin classes from styles/admin.css */
</style>
