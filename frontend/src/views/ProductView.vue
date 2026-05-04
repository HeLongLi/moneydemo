<script setup>
import { onMounted, reactive, ref } from 'vue'
import { ElMessage } from 'element-plus'

import api, { getErrorMessage } from '../api'

const loading = ref(false)
const saving = ref(false)
const products = ref([])
const keyword = ref('')
const form = reactive({
  name: '',
  sku: '',
  category: '默认分类',
  unit: '件',
  stock: 0,
})

async function loadProducts() {
  loading.value = true
  try {
    const { data } = await api.get('/products', {
      params: { keyword: keyword.value || undefined },
    })
    products.value = data
  } catch (error) {
    ElMessage.error(getErrorMessage(error))
  } finally {
    loading.value = false
  }
}

function resetForm() {
  form.name = ''
  form.sku = ''
  form.category = '默认分类'
  form.unit = '件'
  form.stock = 0
}

async function createProduct() {
  if (!form.name.trim()) {
    ElMessage.error('请输入商品名称')
    return
  }
  if (!form.sku.trim()) {
    ElMessage.error('请输入商品编码')
    return
  }

  saving.value = true
  try {
    await api.post('/products', {
      name: form.name.trim(),
      sku: form.sku.trim(),
      category: form.category?.trim() || null,
      unit: form.unit?.trim() || null,
      stock: Number(form.stock),
    })
    ElMessage.success('商品新增成功')
    resetForm()
    await loadProducts()
  } catch (error) {
    ElMessage.error(getErrorMessage(error))
  } finally {
    saving.value = false
  }
}

onMounted(loadProducts)
</script>

<template>
  <div class="page-panel">
    <div class="toolbar">
      <div class="toolbar-left">
        <el-input
          v-model="keyword"
          data-testid="product-keyword-input"
          placeholder="按名称或编码查询"
          clearable
          style="width: 260px"
          @keyup.enter="loadProducts"
        />
        <el-button data-testid="product-search-button" @click="loadProducts">查询</el-button>
      </div>
    </div>

    <el-form label-position="top" class="form-grid" @submit.prevent="createProduct">
      <el-form-item label="商品名称" required>
        <el-input v-model="form.name" data-testid="product-name-input" placeholder="例如：水杯" />
      </el-form-item>
      <el-form-item label="商品编码" required>
        <el-input v-model="form.sku" data-testid="product-sku-input" placeholder="例如：SKU001" />
      </el-form-item>
      <el-form-item label="分类">
        <el-input
          v-model="form.category"
          data-testid="product-category-input"
          placeholder="例如：日用品"
        />
      </el-form-item>
      <el-form-item label="单位">
        <el-input v-model="form.unit" data-testid="product-unit-input" placeholder="例如：件" />
      </el-form-item>
      <el-form-item label="初始库存">
        <el-input-number
          v-model="form.stock"
          data-testid="product-stock-input"
          :min="0"
          :precision="0"
        />
      </el-form-item>
      <div class="form-actions">
        <el-button
          type="primary"
          native-type="submit"
          :loading="saving"
          data-testid="product-create-button"
        >
          新增商品
        </el-button>
        <el-button data-testid="product-reset-button" @click="resetForm">重置</el-button>
      </div>
    </el-form>

    <el-divider />

    <el-table
      v-loading="loading"
      :data="products"
      data-testid="product-table"
      border
      style="width: 100%"
    >
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="name" label="商品名称" />
      <el-table-column prop="sku" label="商品编码" />
      <el-table-column prop="category" label="分类" />
      <el-table-column prop="unit" label="单位" width="90" />
      <el-table-column prop="stock" label="库存" width="100" />
      <el-table-column prop="created_at" label="创建时间" min-width="180" />
    </el-table>
  </div>
</template>
