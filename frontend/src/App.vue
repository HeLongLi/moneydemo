<script setup>
import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'

const route = useRoute()
const router = useRouter()

const isLoginPage = computed(() => route.name === 'login')

const menuItems = [
  { path: '/products', label: '商品管理', testId: 'nav-products' },
  { path: '/purchases', label: '采购入库', testId: 'nav-purchases' },
  { path: '/sales', label: '销售出库', testId: 'nav-sales' },
  { path: '/inventory', label: '库存查询', testId: 'nav-inventory' },
]

function logout() {
  localStorage.removeItem('inventory_demo_logged_in')
  router.push('/login')
}
</script>

<template>
  <router-view v-if="isLoginPage" />

  <el-container v-else class="app-shell">
    <el-aside class="app-sidebar" width="220px">
      <div class="brand" data-testid="app-title">简易进销存</div>
      <el-menu :default-active="route.path" router data-testid="main-menu">
        <el-menu-item
          v-for="item in menuItems"
          :key="item.path"
          :index="item.path"
          :data-testid="item.testId"
        >
          {{ item.label }}
        </el-menu-item>
      </el-menu>
    </el-aside>

    <el-container>
      <el-header class="app-header">
        <div>
          <strong data-testid="page-title">{{ route.meta.title }}</strong>
        </div>
        <el-button data-testid="logout-button" @click="logout">退出登录</el-button>
      </el-header>
      <el-main class="app-main">
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>
