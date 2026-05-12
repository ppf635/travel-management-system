<template>
  <div>
    <div class="admin-page-header">
      <h2>变更与取消</h2>
    </div>

    <el-card style="max-width: 700px; margin-bottom: 32px">
      <el-form :model="form" label-width="120px">
        <el-form-item label="申请ID">
          <el-input-number v-model="form.application_id" :min="1" />
          <el-button style="margin-left:8px" @click="loadApplication">查询申请</el-button>
        </el-form-item>
      </el-form>

      <el-descriptions v-if="app" :column="2" border style="margin-bottom:16px">
        <el-descriptions-item label="团代码">{{ app.tour_group_code }}</el-descriptions-item>
        <el-descriptions-item label="路线">{{ app.route_name }}</el-descriptions-item>
        <el-descriptions-item label="责任人">{{ app.name }}</el-descriptions-item>
        <el-descriptions-item label="电话">{{ app.phone }}</el-descriptions-item>
        <el-descriptions-item label="状态">
          <el-tag :type="app.status === 'cancelled' ? 'danger' : 'success'" size="small">
            {{ statusLabel(app.status) }}
          </el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="已支付">{{ paidAmount }}</el-descriptions-item>
      </el-descriptions>

      <div v-if="app && app.status !== 'cancelled'">
        <el-divider>取消操作</el-divider>
        <el-form label-width="120px">
          <el-form-item label="取消类型">
            <el-radio-group v-model="cancelType">
              <el-radio label="participant">参加者取消</el-radio>
              <el-radio label="application">全单取消</el-radio>
            </el-radio-group>
          </el-form-item>

          <el-form-item v-if="cancelType === 'participant'" label="选择参加者">
            <el-select v-model="form.participant_id" placeholder="选择参加者" style="width:100%">
              <el-option v-for="p in activeParticipants" :key="p.id"
                :label="`${p.name}${p.is_applicant ? ' (责任人)' : ''}`"
                :value="p.id" />
            </el-select>
          </el-form-item>

          <el-form-item v-if="cancelType === 'participant' && isCancellingApplicant" label="新责任人">
            <el-select v-model="form.new_applicant_participant_id" placeholder="必须指定新责任人" style="width:100%">
              <el-option v-for="p in otherParticipants" :key="p.id"
                :label="p.name" :value="p.id" />
            </el-select>
          </el-form-item>

          <el-descriptions v-if="feeInfo.rate !== null" :column="2" border size="small" style="margin-bottom:16px">
            <el-descriptions-item label="已支付总额">{{ paidAmount }}</el-descriptions-item>
            <el-descriptions-item label="手续费比例">{{ (feeInfo.rate * 100).toFixed(0) }}%</el-descriptions-item>
            <el-descriptions-item label="手续费">{{ feeInfo.fee }}</el-descriptions-item>
            <el-descriptions-item label="应退款">{{ feeInfo.refund }}</el-descriptions-item>
          </el-descriptions>

          <el-form-item>
            <el-button type="danger" @click="handleCancel" :loading="cancelling"
              :disabled="!canCancel">确认取消</el-button>
          </el-form-item>
        </el-form>
      </div>
    </el-card>

    <div class="admin-page-header" style="margin-top: 0">
      <h2 style="font-size: 1.0625rem">取消记录</h2>
    </div>

    <div class="admin-table-card">
      <el-table :data="cancellations" stripe v-loading="cloading" class="data-table">
        <el-table-column prop="id" label="ID" width="60" />
        <el-table-column prop="applicant_name" label="申请人" width="100" />
        <el-table-column prop="participant_name" label="参加者" width="100" />
        <el-table-column label="类型" width="100">
          <template #default="{ row }">
            <el-tag size="small">{{ row.type === 'application' ? '全单取消' : '参加者取消' }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="fee_rate" label="手续费率" width="80">
          <template #default="{ row }">{{ (row.fee_rate * 100).toFixed(0) }}%</template>
        </el-table-column>
        <el-table-column prop="fee_amount" label="手续费" width="100" />
        <el-table-column prop="refund_amount" label="退款" width="100" />
        <el-table-column prop="cancelled_at" label="取消时间" width="180" />
      </el-table>

      <div v-if="!cloading && cancellations.length === 0" class="admin-empty-state">
        <p>暂无变更取消记录</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { getApplication } from '../api/applications'
import { getCancellations, createCancellation } from '../api/cancellations'
import { ElMessage, ElMessageBox } from 'element-plus'

const app = ref(null)
const form = reactive({ application_id: null, participant_id: null, new_applicant_participant_id: null })
const cancelType = ref('participant')
const cancelling = ref(false)
const cancellations = ref([])
const cloading = ref(false)

const activeParticipants = computed(() =>
  (app.value?.participants || []).filter(p => p.status === 'active')
)
const isCancellingApplicant = computed(() => {
  const p = activeParticipants.value.find(p => p.id === form.participant_id)
  return p?.is_applicant || false
})
const otherParticipants = computed(() =>
  activeParticipants.value.filter(p => !p.is_applicant)
)
const paidAmount = computed(() => {
  if (!app.value) return 0
  return app.value.deposit_paid ? app.value.deposit_amount : 0
})

const feeInfo = reactive({ rate: null, fee: 0, refund: 0 })

// Calculate fee when cancel type changes
const canCancel = computed(() => {
  if (!app.value) return false
  if (cancelType.value === 'application') return true
  if (!form.participant_id) return false
  if (isCancellingApplicant.value && !form.new_applicant_participant_id) return false
  return true
})

function statusLabel(s) {
  return { pending_participants: '待录入参加者', completed: '已完成', cancelled: '已取消' }[s] || s
}

async function loadApplication() {
  if (!form.application_id) return
  try {
    const res = await getApplication(form.application_id)
    app.value = res.data
    // Estimate fee
    const depDate = new Date(app.value.departure_date)
    const today = new Date()
    const days = Math.ceil((depDate - today) / (1000 * 60 * 60 * 24))
    if (days > 30) feeInfo.rate = 0
    else if (days >= 10) feeInfo.rate = 0.2
    else if (days >= 1) feeInfo.rate = 0.5
    else feeInfo.rate = 1.0
    feeInfo.fee = paidAmount.value * feeInfo.rate
    feeInfo.refund = paidAmount.value - feeInfo.fee
  } catch (err) {
    ElMessage.error(err.response?.data?.error || '查询失败')
  }
}

async function handleCancel() {
  try {
    await ElMessageBox.confirm(
      `手续费 ${feeInfo.fee} 元，退款 ${feeInfo.refund} 元，确认取消？`,
      '确认取消',
      { confirmButtonText: '确认', cancelButtonText: '返回', type: 'warning' }
    )
    cancelling.value = true
    const data = {
      application_id: app.value.id,
      type: cancelType.value,
    }
    if (cancelType.value === 'participant') {
      data.participant_id = form.participant_id
      if (isCancellingApplicant.value) {
        data.new_applicant_participant_id = form.new_applicant_participant_id
      }
    }
    await createCancellation(data)
    ElMessage.success('取消已办理')
    loadApplication()
    fetchCancellations()
  } catch { /* cancelled */ }
  finally { cancelling.value = false }
}

async function fetchCancellations() {
  cloading.value = true
  try {
    const res = await getCancellations()
    cancellations.value = res.data
  } finally {
    cloading.value = false
  }
}

onMounted(fetchCancellations)
</script>
