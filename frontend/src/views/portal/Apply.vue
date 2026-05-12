<template>
  <div>
    <el-button text @click="$router.back()" style="margin-bottom:16px">← 返回</el-button>

    <el-card v-if="tg" style="margin-bottom:16px">
      <h3>{{ tg.route_name }} — {{ tg.code }}</h3>
      <p style="color:#999">出发日期: {{ tg.departure_date }} | 截止: {{ tg.application_deadline }} | 剩余名额: {{ tg.max_capacity - (tg.current_count?.total || 0) }} / {{ tg.max_capacity }}</p>
    </el-card>

    <el-card>
      <h3 style="margin-bottom:16px">填写申请信息</h3>
      <el-form :model="form" label-width="120px" ref="formRef" :rules="rules">
        <el-divider content-position="left">申请人信息</el-divider>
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

        <el-divider content-position="left">紧急联络人（选填）</el-divider>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="姓名"><el-input v-model="form.emergency_contact_name" /></el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="与本人关系"><el-input v-model="form.emergency_relation" /></el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="联络电话"><el-input v-model="form.emergency_phone" /></el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="联络地址"><el-input v-model="form.emergency_address" /></el-form-item>
          </el-col>
        </el-row>

        <el-divider content-position="left">人数与费用</el-divider>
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

        <el-descriptions :column="2" border size="small" v-if="priceInfo.total > 0" style="margin-bottom:16px">
          <el-descriptions-item label="团费总价">¥{{ priceInfo.total }}</el-descriptions-item>
          <el-descriptions-item label="需付订金（{{ (priceInfo.ratio * 100).toFixed(0) }}%）">¥{{ priceInfo.deposit }}</el-descriptions-item>
        </el-descriptions>

        <el-form-item>
          <el-button type="primary" size="large" @click="handleSubmit" :loading="submitting">
            提交申请
          </el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <!-- 提交成功对话框 -->
    <el-dialog title="申请已提交" v-model="successVisible" width="500px" :close-on-click-modal="false">
      <el-result icon="success" title="申请已成功提交">
        <template #sub-title>
          <p>您的<strong>申请ID: {{ result.id }}</strong>，请妥善保存！</p>
          <p>团费总价: ¥{{ result.total_price }}，需付订金: ¥{{ result.deposit_amount }}</p>
          <p style="color:#f56c6c">请尽快到旅行社支付订金，并领取旅游申请书。</p>
        </template>
        <template #extra>
          <el-button type="primary" @click="$router.push('/portal/my-application')">查询我的申请</el-button>
          <el-button @click="$router.push('/portal')">返回首页</el-button>
        </template>
      </el-result>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { getTourGroup, createApplication } from '../../api/portal'
import { ElMessage } from 'element-plus'

const route = useRoute()
const tg = ref(null)
const submitting = ref(false)
const successVisible = ref(false)
const result = ref({})

const form = reactive({
  tour_group: Number(route.params.tourGroupId),
  name: '', gender: '男', birth_date: '', phone: '', address: '',
  email: '', postal_code: '',
  emergency_contact_name: '', emergency_relation: '', emergency_address: '', emergency_phone: '',
  adult_count: 1, child_count: 0,
})

const rules = {
  name: [{ required: true, message: '请输入姓名' }],
  gender: [{ required: true }],
  birth_date: [{ required: true, message: '请选择出生日期' }],
  phone: [{ required: true, message: '请输入电话' }],
  address: [{ required: true, message: '请输入地址' }],
  email: [{ required: true, message: '请输入Email' }],
  postal_code: [{ required: true, message: '请输入邮政编码' }],
}

const priceInfo = reactive({ total: 0, deposit: 0, ratio: 0 })

function calcPrice() {
  if (!tg.value) return
  const adult = form.adult_count || 0
  const child = form.child_count || 0
  priceInfo.total = adult * tg.value.adult_price + child * tg.value.child_price

  const depDate = new Date(tg.value.departure_date)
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
    const res = await createApplication(data)
    result.value = res.data
    successVisible.value = true
  } catch (err) {
    ElMessage.error(err.response?.data?.error || '提交失败')
  } finally {
    submitting.value = false
  }
}

onMounted(async () => {
  const res = await getTourGroup(route.params.tourGroupId)
  tg.value = res.data
  calcPrice()
})
</script>
