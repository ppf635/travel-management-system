<template>
  <div>
    <div class="admin-page-header">
      <h2>路线管理</h2>
      <el-button type="primary" @click="openDialog()">新建路线</el-button>
    </div>

    <div class="admin-table-card">
      <el-table :data="routes" stripe v-loading="loading" class="data-table">
        <el-table-column prop="id" label="ID" width="60" />
        <el-table-column prop="name" label="路线名称" />
        <el-table-column prop="adult_price" label="大人价" width="100" />
        <el-table-column prop="child_price" label="小孩价" width="100" />
        <el-table-column label="价格状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.price_published ? 'success' : 'warning'" size="small">
              {{ row.price_published ? '已公开' : '未公开' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="启用" width="80">
          <template #default="{ row }">
            <el-tag :type="row.is_active ? 'success' : 'danger'" size="small">
              {{ row.is_active ? '启用' : '停用' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="320">
          <template #default="{ row }">
            <el-button size="small" @click="openDialog(row)">编辑</el-button>
            <el-button v-if="!row.price_published" size="small" type="success" @click="handlePublish(row.id)">
              公开价格
            </el-button>
            <el-button v-if="row.is_active" size="small" type="danger" @click="handleDeactivate(row.id)">
              停用
            </el-button>
            <el-button size="small" @click="showPriceHistory(row)">价格历史</el-button>
          </template>
        </el-table-column>
      </el-table>

      <div v-if="!loading && routes.length === 0" class="admin-empty-state">
        <p>还没有路线数据，点击「新建路线」开始</p>
        <el-button type="primary" @click="openDialog()">新建路线</el-button>
      </div>
    </div>

    <!-- 新建/编辑对话框 -->
    <el-dialog :title="isEdit ? '编辑路线' : '新建路线'" v-model="dialogVisible" width="500px">
      <el-form :model="form" label-width="100px">
        <el-form-item label="路线名称" required>
          <el-input v-model="form.name" />
        </el-form-item>
        <el-form-item label="描述">
          <el-input v-model="form.description" type="textarea" :rows="3" />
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
        <el-button type="primary" @click="handleSave" :loading="saving">
          {{ isEdit ? '保存' : '创建' }}
        </el-button>
      </template>
    </el-dialog>

    <!-- 价格历史对话框 -->
    <el-dialog title="价格变更历史" v-model="historyVisible" width="600px">
      <el-table :data="priceHistory" stripe class="data-table">
        <el-table-column prop="adult_price" label="大人价" width="100" />
        <el-table-column prop="child_price" label="小孩价" width="100" />
        <el-table-column label="公开时间" width="180">
          <template #default="{ row }">
            {{ row.published_at || '未公开' }}
          </template>
        </el-table-column>
        <el-table-column prop="changed_at" label="变更时间" width="180" />
      </el-table>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { getRoutes, createRoute, updateRoute, deactivateRoute, publishPrice, getPriceHistory }
  from '../api/routes'
import { ElMessage, ElMessageBox } from 'element-plus'

const routes = ref([])
const loading = ref(false)
const dialogVisible = ref(false)
const isEdit = ref(false)
const editId = ref(null)
const saving = ref(false)
const form = reactive({ name: '', description: '', adult_price: 0, child_price: 0 })

const historyVisible = ref(false)
const priceHistory = ref([])

async function fetchRoutes() {
  loading.value = true
  try {
    const res = await getRoutes()
    routes.value = res.data
  } finally {
    loading.value = false
  }
}

function openDialog(row) {
  if (row) {
    isEdit.value = true
    editId.value = row.id
    form.name = row.name
    form.description = row.description
    form.adult_price = row.adult_price
    form.child_price = row.child_price
  } else {
    isEdit.value = false
    editId.value = null
    form.name = ''
    form.description = ''
    form.adult_price = 0
    form.child_price = 0
  }
  dialogVisible.value = true
}

async function handleSave() {
  saving.value = true
  try {
    const data = { ...form }
    if (isEdit.value) {
      await updateRoute(editId.value, data)
      ElMessage.success('路线已更新')
    } else {
      await createRoute(data)
      ElMessage.success('路线已创建')
    }
    dialogVisible.value = false
    fetchRoutes()
  } catch (err) {
    ElMessage.error(err.response?.data?.error || '操作失败')
  } finally {
    saving.value = false
  }
}

async function handlePublish(id) {
  try {
    await ElMessageBox.confirm('公开后价格将不可修改，确定公开？', '提示')
    await publishPrice(id)
    ElMessage.success('价格已公开')
    fetchRoutes()
  } catch { /* cancelled */ }
}

async function handleDeactivate(id) {
  try {
    await ElMessageBox.confirm('确定停用该路线？', '提示')
    await deactivateRoute(id)
    ElMessage.success('路线已停用')
    fetchRoutes()
  } catch { /* cancelled */ }
}

async function showPriceHistory(row) {
  const res = await getPriceHistory(row.id)
  priceHistory.value = res.data
  historyVisible.value = true
}

onMounted(fetchRoutes)
</script>

<style scoped>
/* Uses shared admin classes from styles/admin.css */
</style>
