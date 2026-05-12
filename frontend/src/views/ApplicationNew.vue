<template>
  <div>
    <h2>新建申请</h2>
    <el-card style="max-width: 800px; margin-top: 16px">
      <el-form :model="form" label-width="130px" ref="formRef" :rules="rules">
        <el-divider content-position="left">旅游团信息</el-divider>
        <el-form-item label="旅游团" prop="tour_group">
          <el-select v-model="form.tour_group" placeholder="选择旅游团" filterable @change="onTourChange">
            <el-option v-for="tg in tourGroups" :key="tg.id"
              :label="`${tg.code} - ${tg.route_name} (${tg.departure_date})`"
              :value="tg.id">
              <span>{{ tg.code }} - {{ tg.route_name }}</span>
              <span style="float:right;color:#999;font-size:12px">
                {{ tg.current_count?.total || 0 }}/{{ tg.max_capacity }}
              </span>
            </el-option>
          </el-select>
        </el-form-item>
        <el-descriptions v-if="selectedTour" :column="3" border size="small" style="margin-bottom:16px">
          <el-descriptions-item label="出发日期">{{ selectedTour.departure_date }}</el-descriptions-item>
          <el-descriptions-item label="截止日期">{{ selectedTour.application_deadline }}</el-descriptions-item>
          <el-descriptions-item label="名额">{{ selectedTour.current_count?.total || 0 }} / {{ selectedTour.max_capacity }}</el-descriptions-item>
          <el-descriptions-item label="大人价">{{ selectedTour.adult_price }}</el-descriptions-item>
          <el-descriptions-item label="小孩价">{{ selectedTour.child_price }}</el-descriptions-item>
        </el-descriptions>

        <el-divider content-position="left">申请人（责任人）信息</el-divider>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="姓名" prop="name">
              <el-input v-model="form.name" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="性别" prop="gender">
              <el-radio-group v-model="form.gender">
                <el-radio label="男">男</el-radio>
                <el-radio label="女">女</el-radio>
              </el-radio-group>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="出生日期" prop="birth_date">
              <el-date-picker v-model="form.birth_date" type="date" value-format="YYYY-MM-DD" style="width:100%" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="电话" prop="phone">
              <el-input v-model="form.phone" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="联系地址" prop="address">
          <el-input v-model="form.address" />
        </el-form-item>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="Email" prop="email">
              <el-input v-model="form.email" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="邮政编码" prop="postal_code">
              <el-input v-model="form.postal_code" />
            </el-form-item>
          </el-col>
        </el-row>

        <el-divider content-position="left">紧急联络人</el-divider>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="姓名">
              <el-input v-model="form.emergency_contact_name" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="与本人关系">
              <el-input v-model="form.emergency_relation" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="联络地址">
          <el-input v-model="form.emergency_address" />
        </el-form-item>
        <el-form-item label="联络电话">
          <el-input v-model="form.emergency_phone" />
        </el-form-item>

        <el-divider content-position="left">人数与费用预估</el-divider>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="成人数" prop="adult_count">
              <el-input-number v-model="form.adult_count" :min="1" :max="50" @change="calcPrice" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="小孩数" prop="child_count">
              <el-input-number v-model="form.child_count" :min="0" :max="50" @change="calcPrice" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-descriptions :column="2" border size="small" v-if="priceInfo.total > 0">
          <el-descriptions-item label="团费总价">{{ priceInfo.total }}</el-descriptions-item>
          <el-descriptions-item label="订金（{{ priceInfo.ratio * 100 }}%）">{{ priceInfo.deposit }}</el-descriptions-item>
        </el-descriptions>

        <el-form-item style="margin-top: 24px">
          <el-button type="primary" @click="handleSubmit" :loading="submitting">提交申请</el-button>
          <el-button @click="$router.back()">返回</el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { getTourGroups } from '../api/tours'
import { createApplication } from '../api/applications'
import { ElMessage } from 'element-plus'

const router = useRouter()
const tourGroups = ref([])
const submitting = ref(false)

const form = reactive({
  tour_group: null, name: '', gender: '男', birth_date: '',
  phone: '', address: '', email: '', postal_code: '',
  emergency_contact_name: '', emergency_relation: '', emergency_address: '', emergency_phone: '',
  adult_count: 1, child_count: 0,
})

const rules = {
  tour_group: [{ required: true, message: '请选择旅游团' }],
  name: [{ required: true, message: '请输入姓名' }],
  gender: [{ required: true }],
  birth_date: [{ required: true, message: '请选择出生日期' }],
  phone: [{ required: true, message: '请输入电话' }],
  address: [{ required: true, message: '请输入地址' }],
  email: [{ required: true, message: '请输入Email' }],
  postal_code: [{ required: true, message: '请输入邮政编码' }],
  adult_count: [{ required: true }],
  child_count: [{ required: true }],
}

const selectedTour = ref(null)
const priceInfo = reactive({ total: 0, deposit: 0, ratio: 0 })

function onTourChange(val) {
  selectedTour.value = tourGroups.value.find(t => t.id === val) || null
  calcPrice()
}

function calcPrice() {
  if (!selectedTour.value) return
  const adult = form.adult_count || 0
  const child = form.child_count || 0
  priceInfo.total = adult * selectedTour.value.adult_price + child * selectedTour.value.child_price

  // Estimate deposit ratio based on days before departure
  const depDate = new Date(selectedTour.value.departure_date)
  const today = new Date()
  const days = Math.ceil((depDate - today) / (1000 * 60 * 60 * 24))
  if (days >= 60) priceInfo.ratio = 0.1
  else if (days >= 30) priceInfo.ratio = 0.2
  else priceInfo.ratio = 1.0
  priceInfo.deposit = priceInfo.total * priceInfo.ratio
}

async function handleSubmit() {
  submitting.value = true
  try {
    const data = { ...form }
    await createApplication(data)
    ElMessage.success('申请已创建，请收取订金并发放收据')
    router.push('/applications')
  } catch (err) {
    const msg = err.response?.data?.error || '创建失败'
    ElMessage.error(msg)
  } finally {
    submitting.value = false
  }
}

onMounted(async () => {
  const res = await getTourGroups({ status: 'open' })
  tourGroups.value = res.data
})
</script>
