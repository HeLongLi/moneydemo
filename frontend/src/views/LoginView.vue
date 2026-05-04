<script setup>
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'

import api, { getErrorMessage } from '../api'

const router = useRouter()
const loading = ref(false)
const form = reactive({
  username: 'admin',
  password: '123456',
})

async function handleLogin() {
  loading.value = true
  try {
    const { data } = await api.post('/login', form)
    if (data.success) {
      localStorage.setItem('inventory_demo_logged_in', 'true')
      ElMessage.success(data.message)
      router.push('/products')
    } else {
      ElMessage.error(data.message)
    }
  } catch (error) {
    ElMessage.error(getErrorMessage(error))
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="login-page">
    <div class="login-panel" data-testid="login-panel">
      <h1 class="login-title">简易进销存系统</h1>
      <el-form label-position="top" @submit.prevent="handleLogin">
        <el-form-item label="用户名">
          <el-input
            v-model="form.username"
            data-testid="login-username-input"
            placeholder="请输入用户名"
          />
        </el-form-item>
        <el-form-item label="密码">
          <el-input
            v-model="form.password"
            data-testid="login-password-input"
            placeholder="请输入密码"
            show-password
            type="password"
          />
        </el-form-item>
        <el-button
          type="primary"
          native-type="submit"
          :loading="loading"
          data-testid="login-submit-button"
          style="width: 100%"
        >
          登录
        </el-button>
      </el-form>
    </div>
  </div>
</template>
