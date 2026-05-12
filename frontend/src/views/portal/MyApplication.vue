<template>
  <div>
    <h2>查询我的申请</h2>
    <el-card style="max-width: 500px; margin-top: 16px">
      <el-form :model="lookup" label-width="100px" @submit.prevent="handleLookup">
        <el-form-item label="申请ID">
          <el-input-number v-model="lookup.application_id" :min="1" style="width:100%" placeholder="申请成功后获得的ID" />
        </el-form-item>
        <el-form-item label="申请人姓名">
          <el-input v-model="lookup.name" placeholder="请输入申请时填写的姓名" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleLookup" :loading="looking">查询</el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <!-- 查询结果 -->
    <el-card v-if="app" style="margin-top: 20px">
      <h3>申请详情 #{{ app.id }}</h3>

      <el-descriptions :column="2" border style="margin:16px 0">
        <el-descriptions-item label="旅游团">{{ app.tour_group_code }} - {{ app.route_name }}</el-descriptions-item>
        <el-descriptions-item label="出发日期">{{ app.departure_date }}</el-descriptions-item>
        <el-descriptions-item label="责任人">{{ app.name }}</el-descriptions-item>
        <el-descriptions-item label="电话">{{ app.phone }}</el-descriptions-item>
        <el-descriptions-item label="成人数 / 小孩数">{{ app.adult_count }} / {{ app.child_count }}</el-descriptions-item>
        <el-descriptions-item label="状态">
          <el-tag :type="statusType(app.status)">{{ statusLabel(app.status) }}</el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="团费总价">¥{{ app.total_price }}</el-descriptions-item>
        <el-descriptions-item label="订金（{{ (app.deposit_ratio * 100).toFixed(0) }}%）">
          ¥{{ app.deposit_amount }}
          <el-tag :type="app.deposit_paid ? 'success' : 'danger'" size="small" style="margin-left:8px">
            {{ app.deposit_paid ? '已付' : '未付' }}
          </el-tag>
        </el-descriptions-item>
        <el-descriptions-item v-if="app.balance_amount > 0" label="余额">¥{{ app.balance_amount }}</el-descriptions-item>
      </el-descriptions>

      <!-- 参加者列表 -->
      <el-divider>参加者 ({{ activeCount }} / {{ app.adult_count + app.child_count }})</el-divider>
      <el-table :data="app.participants || []" border stripe size="small">
        <el-table-column prop="name" label="姓名" />
        <el-table-column prop="gender" label="性别" width="60" />
        <el-table-column prop="birth_date" label="出生日期" width="110" />
        <el-table-column prop="phone" label="电话" width="120" />
        <el-table-column label="角色" width="80">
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
      </el-table>

      <!-- 录入参加者（仅待录入状态） -->
      <div v-if="app.status === 'pending_participants' && activeCount < (app.adult_count + app.child_count)" style="margin-top:20px">
        <el-divider>在线录入参加者</el-divider>
        <p style="color:#999;margin-bottom:12px">请在此录入其余参加者信息（尚缺 {{ (app.adult_count + app.child_count) - activeCount }} 人）</p>

        <div v-for="(p, idx) in newParticipants" :key="idx"
          style="border:1px solid #e8e8e8;border-radius:4px;padding:12px;margin-bottom:10px">
          <el-row :gutter="12">
            <el-col :span="8">
              <el-form-item label="姓名" label-width="60px">
                <el-input v-model="p.name" size="small" />
              </el-form-item>
            </el-col>
            <el-col :span="8">
              <el-form-item label="性别" label-width="60px">
                <el-radio-group v-model="p.gender" size="small">
                  <el-radio label="男">男</el-radio>
                  <el-radio label="女">女</el-radio>
                </el-radio-group>
              </el-form-item>
            </el-col>
            <el-col :span="8">
              <el-form-item label="出生日期" label-width="70px">
                <el-date-picker v-model="p.birth_date" type="date" value-format="YYYY-MM-DD" size="small" style="width:100%" />
              </el-form-item>
            </el-col>
          </el-row>
          <el-row :gutter="12">
            <el-col :span="8">
              <el-form-item label="电话" label-width="60px">
                <el-input v-model="p.phone" size="small" />
              </el-form-item>
            </el-col>
            <el-col :span="8">
              <el-form-item label="Email" label-width="60px">
                <el-input v-model="p.email" size="small" />
              </el-form-item>
            </el-col>
            <el-col :span="8">
              <el-form-item label="邮编" label-width="60px">
                <el-input v-model="p.postal_code" size="small" />
              </el-form-item>
            </el-col>
          </el-row>
          <el-form-item label="地址" label-width="60px">
            <el-input v-model="p.address" size="small" />
          </el-form-item>
          <el-button text type="danger" size="small" @click="newParticipants.splice(idx,1)">删除</el-button>
        </div>
        <el-button text type="primary" @click="newParticipants.push({name:'',gender:'男',birth_date:'',phone:'',email:'',postal_code:'',address:''})">
          + 添加一位参加者
        </el-button>
        <div style="margin-top:16px">
          <el-button type="primary" @click="handleAddParticipants" :loading="adding">确认录入</el-button>
          <el-button v-if="(activeCount + newParticipants.filter(p=>p.name).length) >= (app.adult_count + app.child_count)"
            type="success" @click="handleComplete" :loading="completing" style="margin-left:8px">
            全部录入完成
          </el-button>
        </div>
      </div>

      <!-- 交款单 -->
      <div v-if="app.balance_notices && app.balance_notices.length" style="margin-top:20px">
        <el-divider>交款单</el-divider>
        <el-table :data="app.balance_notices" border stripe size="small">
          <el-table-column prop="notice_code" label="编号" width="160" />
          <el-table-column prop="balance_amount" label="余额" width="100" />
          <el-table-column prop="due_date" label="支付期限" width="110" />
          <el-table-column label="状态" width="80">
            <template #default="{ row }">
              <el-tag :type="row.is_paid ? 'success' : 'warning'" size="small">
                {{ row.is_paid ? '已付' : '未付' }}
              </el-tag>
            </template>
          </el-table-column>
        </el-table>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, reactive, computed } from 'vue'
import { lookupApplication, addParticipants, completeApplication } from '../../api/portal'
import { ElMessage, ElMessageBox } from 'element-plus'

const lookup = reactive({ application_id: null, name: '' })
const looking = ref(false)
const app = ref(null)
const adding = ref(false)
const completing = ref(false)
const newParticipants = ref([{ name: '', gender: '男', birth_date: '', phone: '', email: '', postal_code: '', address: '' }])

const activeCount = computed(() =>
  (app.value?.participants || []).filter(p => p.status === 'active').length
)

function statusType(s) {
  return { pending_participants: 'warning', completed: 'success', cancelled: 'danger' }[s] || 'info'
}
function statusLabel(s) {
  return { pending_participants: '待录入参加者', completed: '已完成', cancelled: '已取消' }[s] || s
}

async function handleLookup() {
  if (!lookup.application_id) return ElMessage.warning('请输入申请ID')
  looking.value = true
  try {
    const res = await lookupApplication(lookup.application_id, lookup.name)
    app.value = res.data
    newParticipants.value = [{ name: '', gender: '男', birth_date: '', phone: '', email: '', postal_code: '', address: '' }]
  } catch (err) {
    app.value = null
    ElMessage.error(err.response?.data?.error || '查询失败')
  } finally {
    looking.value = false
  }
}

async function handleAddParticipants() {
  const valid = newParticipants.value.filter(p => p.name)
  if (!valid.length) return ElMessage.warning('请至少填写一位参加者')
  adding.value = true
  try {
    await addParticipants(app.value.id, valid)
    ElMessage.success('参加者已录入')
    // Refresh
    handleLookup()
  } catch (err) {
    ElMessage.error(err.response?.data?.error || '录入失败')
  } finally {
    adding.value = false
  }
}

async function handleComplete() {
  try {
    await ElMessageBox.confirm('确认全体参加者已录入完毕？')
    completing.value = true
    await completeApplication(app.value.id)
    ElMessage.success('申请已完成！')
    handleLookup()
  } catch { /* cancelled */ }
  finally { completing.value = false }
}
</script>
