<template>
  <div class="portal">
    <header class="portal-header">
      <div class="header-content">
        <span class="logo" @click="$router.push('/portal')">🏕 旅游业务在线申请</span>
        <div class="header-links">
          <el-button text @click="$router.push('/portal')">浏览旅游团</el-button>
          <el-button text @click="$router.push('/portal/my-application')">查询我的申请</el-button>
          <el-button text @click="$router.push('/login')">员工登录</el-button>
        </div>
      </div>
    </header>
    <main class="portal-main">
      <router-view />
    </main>
    <footer class="portal-footer">
      <span>© 2026 旅游业务管理系统</span>
    </footer>
  </div>
</template>

<script setup>
</script>

<style scoped>
.portal { min-height: 100vh; background: #f5f7fa; display: flex; flex-direction: column; }
.portal-header { background: #fff; box-shadow: 0 2px 8px rgba(0,0,0,.08); position: sticky; top: 0; z-index: 100; }
.header-content { max-width: 1100px; margin: 0 auto; display: flex; justify-content: space-between;
  align-items: center; padding: 0 20px; height: 56px; }
.logo { font-size: 18px; font-weight: bold; color: #409eff; cursor: pointer; }
.header-links { display: flex; gap: 4px; }
.portal-main { flex: 1; max-width: 1100px; width: 100%; margin: 24px auto; padding: 0 20px; }
.portal-footer { text-align: center; padding: 20px; color: #999; font-size: 13px; }
</style>
