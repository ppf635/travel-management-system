<template>
  <div>
    <el-button text @click="$router.push('/portal')" style="margin-bottom:16px">← 返回列表</el-button>

    <el-card v-loading="loading" v-if="tg">
      <h2>{{ tg.route_name }}</h2>
      <el-descriptions :column="3" border style="margin:16px 0">
        <el-descriptions-item label="团代码">{{ tg.code }}</el-descriptions-item>
        <el-descriptions-item label="出发日期">{{ tg.departure_date }}</el-descriptions-item>
        <el-descriptions-item label="截止日期">{{ tg.application_deadline }}</el-descriptions-item>
        <el-descriptions-item label="名额">{{ tg.max_capacity }}人（已报 {{ tg.current_count?.total || 0 }} 人）</el-descriptions-item>
        <el-descriptions-item label="大人价格">¥{{ tg.adult_price }}</el-descriptions-item>
        <el-descriptions-item label="小孩价格">¥{{ tg.child_price }}</el-descriptions-item>
      </el-descriptions>

      <div v-if="tg.discount_info && Object.keys(tg.discount_info).length">
        <h4>优惠措施</h4>
        <p style="color:#666">{{ JSON.stringify(tg.discount_info) }}</p>
      </div>

      <div style="margin-top: 24px">
        <el-button type="primary" size="large" @click="$router.push(`/portal/apply/${tg.id}`)">
          立即申请
        </el-button>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { getTourGroup } from '../../api/portal'

const route = useRoute()
const tg = ref(null)
const loading = ref(false)

onMounted(async () => {
  loading.value = true
  try {
    const res = await getTourGroup(route.params.id)
    tg.value = res.data
  } finally {
    loading.value = false
  }
})
</script>
