<template>
  <div>
    <div class="page-header">
      <h2>申请详情</h2>
      <el-button @click="$router.push('/applications')">返回列表</el-button>
    </div>

    <el-card v-loading="loading" v-if="app">
      <!-- 基本信息 -->
      <el-descriptions title="旅游团信息" :column="3" border>
        <el-descriptions-item label="团代码">{{ app.tour_group_code }}</el-descriptions-item>
        <el-descriptions-item label="路线">{{ app.route_name }}</el-descriptions-item>
        <el-descriptions-item label="出发日期">{{ app.departure_date }}</el-descriptions-item>
      </el-descriptions>

      <el-descriptions title="申请人信息" :column="3" border style="margin-top:16px">
        <el-descriptions-item label="姓名">{{ app.name }}</el-descriptions-item>
        <el-descriptions-item label="性别">{{ app.gender }}</el-descriptions-item>
        <el-descriptions-item label="出生日期">{{ app.birth_date }}</el-descriptions-item>
        <el-descriptions-item label="电话">{{ app.phone }}</el-descriptions-item>
        <el-descriptions-item label="Email">{{ app.email }}</el-descriptions-item>
        <el-descriptions-item label="邮政编码">{{ app.postal_code }}</el-descriptions-item>
        <el-descriptions-item label="地址" :span="3">{{ app.address }}</el-descriptions-item>
      </el-descriptions>

      <el-descriptions title="费用信息" :column="3" border style="margin-top:16px">
        <el-descriptions-item label="成人数 / 小孩数">{{ app.adult_count }} / {{ app.child_count }}</el-descriptions-item>
        <el-descriptions-item label="团费总价">{{ app.total_price }}</el-descriptions-item>
        <el-descriptions-item label="订金（{{ (app.deposit_ratio * 100).toFixed(0) }}%）">{{ app.deposit_amount }}</el-descriptions-item>
        <el-descriptions-item label="订金状态">
          <el-tag :type="app.deposit_paid ? 'success' : 'warning'">
            {{ app.deposit_paid ? '已付' : '未付' }}
          </el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="余额">{{ app.balance_amount }}</el-descriptions-item>
        <el-descriptions-item label="状态">
          <el-tag :type="statusType(app.status)">{{ statusLabel(app.status) }}</el-tag>
        </el-descriptions-item>
      </el-descriptions>

      <!-- 操作按钮 -->
      <div class="actions" v-if="app.status === 'pending_participants'">
        <el-button v-if="!app.deposit_paid" type="primary" @click="handlePayDeposit" :loading="paying">
          记录订金支付
        </el-button>
        <el-button type="success" @click="showAddParticipants">录入参加者</el-button>
        <el-button type="warning" @click="handleComplete" :loading="completing"
          :disabled="!app.deposit_paid || participantCount < (app.adult_count + app.child_count)">
          标记完成
        </el-button>
      </div>

      <!-- 参加者列表 -->
      <el-divider>参加者列表 ({{ participantCount }} / {{ app.adult_count + app.child_count }})</el-divider>
      <el-table :data="app.participants || []" border stripe>
        <el-table-column prop="name" label="姓名" width="100" />
        <el-table-column prop="gender" label="性别" width="60" />
        <el-table-column prop="birth_date" label="出生日期" width="110" />
        <el-table-column prop="phone" label="电话" width="120" />
        <el-table-column prop="email" label="Email" />
        <el-table-column label="角色" width="100">
          <template #default="{ row }">
            <el-tag v-if="row.is_applicant" size="small" type="primary">责任人</el-tag>
            <span v-else>参加者</span>
          </template>
        </el-table-column>
        <el-table-column label="状态" width="80">
          <template #default="{ row }">
            <el-tag :type="row.status === 'active' ? 'success' : 'danger'" size="small">
              {{ row.status === 'active' ? '有效' : '已取消' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="80" v-if="app.status !== 'cancelled'">
          <template #default="{ row }">
            <el-button v-if="row.status === 'active'" size="small" @click="editParticipant(row)">编辑</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 录入参加者对话框 -->
    <el-dialog title="录入参加者" v-model="participantDialog" width="600px">
      <div v-for="(p, idx) in newParticipants" :key="idx" style="margin-bottom:16px;border:1px solid #ddd;padding:12px;border-radius:4px">
        <el-row :gutter="12">
          <el-col :span="8">
            <el-form-item label="姓名">
              <el-input v-model="p.name" />
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="性别">
              <el-radio-group v-model="p.gender">
                <el-radio label="男">男</el-radio>
                <el-radio label="女">女</el-radio>
              </el-radio-group>
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="出生日期">
              <el-date-picker v-model="p.birth_date" type="date" value-format="YYYY-MM-DD" style="width:100%" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="12">
          <el-col :span="8">
            <el-form-item label="电话">
              <el-input v-model="p.phone" />
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="Email">
              <el-input v-model="p.email" />
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="邮政编码">
              <el-input v-model="p.postal_code" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="地址">
          <el-input v-model="p.address" />
        </el-form-item>
        <el-button text type="danger" @click="newParticipants.splice(idx,1)">删除此行</el-button>
      </div>
      <el-button type="primary" text @click="newParticipants.push({name:'',gender:'男',birth_date:'',phone:'',email:'',postal_code:'',address:''})">
        + 添加一行
      </el-button>
      <template #footer>
        <el-button @click="participantDialog = false">取消</el-button>
        <el-button type="primary" @click="handleAddParticipants" :loading="adding">
          确认录入 ({{ newParticipants.length }}人)
        </el-button>
      </template>
    </el-dialog>

    <!-- 编辑参加者对话框 -->
    <el-dialog title="编辑参加者" v-model="editDialog" width="500px">
      <el-form :model="editForm" label-width="100px" v-if="editForm">
        <el-form-item label="姓名"><el-input v-model="editForm.name" /></el-form-item>
        <el-form-item label="性别">
          <el-radio-group v-model="editForm.gender">
            <el-radio label="男">男</el-radio>
            <el-radio label="女">女</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="出生日期">
          <el-date-picker v-model="editForm.birth_date" type="date" value-format="YYYY-MM-DD" style="width:100%" />
        </el-form-item>
        <el-form-item label="电话"><el-input v-model="editForm.phone" /></el-form-item>
        <el-form-item label="Email"><el-input v-model="editForm.email" /></el-form-item>
        <el-form-item label="地址"><el-input v-model="editForm.address" /></el-form-item>
        <el-form-item label="邮政编码"><el-input v-model="editForm.postal_code" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="editDialog = false">取消</el-button>
        <el-button type="primary" @click="handleEditParticipant" :loading="editing">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { getApplication, payDeposit, addParticipants, updateParticipant, completeApplication }
  from '../api/applications'
import { ElMessage, ElMessageBox } from 'element-plus'

const route = useRoute()
const app = ref(null)
const loading = ref(false)
const paying = ref(false)
const completing = ref(false)
const adding = ref(false)
const participantDialog = ref(false)
const newParticipants = ref([{ name: '', gender: '男', birth_date: '', phone: '', email: '', postal_code: '', address: '' }])
const editDialog = ref(false)
const editForm = ref(null)
const editing = ref(false)

const participantCount = computed(() =>
  (app.value?.participants || []).filter(p => p.status === 'active').length
)

function statusType(s) {
  return { pending_participants: 'warning', completed: 'success', cancelled: 'danger' }[s] || 'info'
}
function statusLabel(s) {
  return { pending_participants: '待录入参加者', completed: '已完成', cancelled: '已取消' }[s] || s
}

async function fetchData() {
  loading.value = true
  try {
    const res = await getApplication(route.params.id)
    app.value = res.data
  } finally {
    loading.value = false
  }
}

async function handlePayDeposit() {
  try {
    await ElMessageBox.confirm(`确认收到订金 ${app.value.deposit_amount} 元？`, '确认订金')
    paying.value = true
    await payDeposit(app.value.id)
    ElMessage.success('订金已记录')
    fetchData()
  } catch { /* cancelled */ }
  finally { paying.value = false }
}

function showAddParticipants() {
  newParticipants.value = [{ name: '', gender: '男', birth_date: '', phone: '', email: '', postal_code: '', address: '' }]
  participantDialog.value = true
}

async function handleAddParticipants() {
  const valid = newParticipants.value.filter(p => p.name)
  if (!valid.length) return ElMessage.warning('请至少录入一位参加者')
  adding.value = true
  try {
    await addParticipants(app.value.id, valid)
    ElMessage.success(`已录入 ${valid.length} 名参加者`)
    participantDialog.value = false
    fetchData()
  } catch (err) {
    ElMessage.error(err.response?.data?.error || '录入失败')
  } finally {
    adding.value = false
  }
}

function editParticipant(row) {
  editForm.value = { ...row }
  editDialog.value = true
}

async function handleEditParticipant() {
  editing.value = true
  try {
    await updateParticipant(editForm.value.id, editForm.value)
    ElMessage.success('已更新')
    editDialog.value = false
    fetchData()
  } catch (err) {
    ElMessage.error(err.response?.data?.error || '更新失败')
  } finally {
    editing.value = false
  }
}

async function handleComplete() {
  try {
    await ElMessageBox.confirm('确认全体参加者已录入完毕？', '确认完成')
    completing.value = true
    await completeApplication(app.value.id)
    ElMessage.success('申请已完成')
    fetchData()
  } catch { /* cancelled */ }
  finally { completing.value = false }
}

onMounted(fetchData)
</script>

<style scoped>
.page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; }
.actions { margin-top: 16px; display: flex; gap: 12px; }
</style>
