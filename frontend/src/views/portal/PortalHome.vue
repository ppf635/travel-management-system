<template>
  <div>
    <div class="hero">
      <h1>探索精彩旅程</h1>
      <p>浏览开放报名的旅游团，在线提交申请</p>
    </div>

    <!-- 搜索栏 -->
    <el-card class="search-card">
      <el-form :inline="true" :model="search">
        <el-form-item label="路线">
          <el-select v-model="search.route" placeholder="全部路线" clearable @change="fetchData">
            <el-option v-for="r in routes" :key="r.id" :label="r.name" :value="r.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="出发日期">
          <el-date-picker v-model="search.departure_date" type="date" value-format="YYYY-MM-DD"
            placeholder="不限" @change="fetchData" />
        </el-form-item>
        <el-form-item label="团代码">
          <el-input v-model="search.code" placeholder="搜索" clearable @change="fetchData" />
        </el-form-item>
      </el-form>
    </el-card>

    <!-- 旅游团列表 -->
    <div v-loading="loading">
      <el-empty v-if="!loading && groups.length === 0" description="暂无开放报名的旅游团" />
      <div class="tour-grid" v-else>
        <el-card v-for="tg in groups" :key="tg.id" class="tour-card" shadow="hover"
          @click="$router.push(`/portal/tour-group/${tg.id}`)">
          <h3>{{ tg.route_name }}</h3>
          <div class="tour-info">
            <div class="info-item">
              <span class="label">团代码</span>
              <span>{{ tg.code }}</span>
            </div>
            <div class="info-item">
              <span class="label">出发日期</span>
              <span class="value highlight">{{ tg.departure_date }}</span>
            </div>
            <div class="info-item">
              <span class="label">截止日期</span>
              <span>{{ tg.application_deadline }}</span>
            </div>
            <div class="info-item">
              <span class="label">剩余名额</span>
              <span>{{ tg.max_capacity - (tg.current_count?.total || 0) }} / {{ tg.max_capacity }}</span>
            </div>
          </div>
          <div class="price-row">
            <span class="price">¥{{ tg.adult_price }}<small>/成人</small></span>
            <span v-if="tg.child_price > 0">¥{{ tg.child_price }}<small>/小孩</small></span>
          </div>
          <el-button type="primary" style="width:100%;margin-top:12px">查看详情 & 申请</el-button>
        </el-card>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { getTourGroups, getRoutes } from '../../api/portal'

const groups = ref([])
const routes = ref([])
const loading = ref(false)
const search = reactive({ route: '', departure_date: '', code: '' })

async function fetchData() {
  loading.value = true
  try {
    const params = {}
    if (search.route) params.route = search.route
    if (search.departure_date) params.departure_date = search.departure_date
    if (search.code) params.code = search.code
    const res = await getTourGroups(params)
    groups.value = res.data
  } finally {
    loading.value = false
  }
}

onMounted(async () => {
  const res = await getRoutes()
  routes.value = res.data
  fetchData()
})
</script>

<style scoped>
.hero { text-align: center; padding: 32px 0 8px; }
.hero h1 { font-size: 28px; color: #303133; margin-bottom: 8px; }
.hero p { color: #909399; font-size: 16px; }
.search-card { margin: 20px 0; }
.tour-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 20px; }
.tour-card { cursor: pointer; }
.tour-card h3 { margin: 0 0 12px; font-size: 17px; }
.tour-info { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-bottom: 12px; }
.info-item .label { color: #999; font-size: 12px; display: block; }
.info-item .value { font-size: 14px; }
.info-item .highlight { color: #409eff; font-weight: bold; }
.price-row { display: flex; gap: 16px; align-items: baseline; }
.price { font-size: 22px; color: #f56c6c; font-weight: bold; }
.price small { font-size: 13px; font-weight: normal; color: #999; }
</style>
