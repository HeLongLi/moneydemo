import { createRouter, createWebHistory } from 'vue-router'
import InventoryView from '../views/InventoryView.vue'
import LoginView from '../views/LoginView.vue'
import ProductView from '../views/ProductView.vue'
import PurchaseView from '../views/PurchaseView.vue'
import SaleView from '../views/SaleView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      redirect: '/products',
    },
    {
      path: '/login',
      name: 'login',
      component: LoginView,
      meta: { title: '登录' },
    },
    {
      path: '/products',
      name: 'products',
      component: ProductView,
      meta: { title: '商品管理', requiresAuth: true },
    },
    {
      path: '/purchases',
      name: 'purchases',
      component: PurchaseView,
      meta: { title: '采购入库', requiresAuth: true },
    },
    {
      path: '/sales',
      name: 'sales',
      component: SaleView,
      meta: { title: '销售出库', requiresAuth: true },
    },
    {
      path: '/inventory',
      name: 'inventory',
      component: InventoryView,
      meta: { title: '库存查询', requiresAuth: true },
    },
  ],
})

router.beforeEach((to) => {
  const isLoggedIn = localStorage.getItem('inventory_demo_logged_in') === 'true'
  if (to.meta.requiresAuth && !isLoggedIn) {
    return '/login'
  }
  if (to.name === 'login' && isLoggedIn) {
    return '/products'
  }
  return true
})

export default router
