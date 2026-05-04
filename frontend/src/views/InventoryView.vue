<script setup>
import { onMounted, ref } from 'vue'
import { ElMessage } from 'element-plus'

import api, { getErrorMessage } from '../api'

const loading = ref(false)
const keyword = ref('')
const inventory = ref([])

async function loadInventory() {
  loading.value = true
  try {
    const { data } = await api.get('/inventory', {
      params: { keyword: keyword.value || undefined },
    })
    inventory.value = data
  } catch (error) {
    ElMessage.error(getErrorMessage(error))
  } finally {
    loading.value = false
  }
}

onMounted(loadInventory)
</script>

<template>
  <div class="page-panel">
    <div class="toolbar">
      <div class="toolbar-left">
        <el-input
          v-model="keyword"
          data-testid="inventory-keyword-input"
          placeholder="按名称或编码查询"
          clearable
          style="width: 260px"
          @keyup.enter="loadInventory"
        />
        <el-button data-testid="inventory-search-button" @click="loadInventory">查询</el-button>
        <el-button :loading="loading" data-testid="inventory-refresh-button" @click="loadInventory">
          刷新
        </el-button>
      </div>
    </div>

    <el-table
      v-loading="loading"
      :data="inventory"
      data-testid="inventory-table"
      border
      style="width: 100%"
    >
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="name" label="商品名称" />
      <el-table-column prop="sku" label="商品编码" />
      <el-table-column prop="category" label="分类" />
      <el-table-column prop="unit" label="单位" width="90" />
      <el-table-column prop="stock" label="当前库存" width="120" />
    </el-table>
  </div>
</template>
