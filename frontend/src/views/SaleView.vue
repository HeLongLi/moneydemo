<script setup>
import { onMounted, reactive, ref } from 'vue'
import { ElMessage } from 'element-plus'

import api, { getErrorMessage } from '../api'

const products = ref([])
const inventory = ref([])
const loading = ref(false)
const saving = ref(false)
const form = reactive({
  product_id: undefined,
  quantity: 1,
  remark: '销售出库',
})

async function loadData() {
  loading.value = true
  try {
    const [productsResponse, inventoryResponse] = await Promise.all([
      api.get('/products'),
      api.get('/inventory'),
    ])
    products.value = productsResponse.data
    inventory.value = inventoryResponse.data
  } catch (error) {
    ElMessage.error(getErrorMessage(error))
  } finally {
    loading.value = false
  }
}

async function submitSale() {
  saving.value = true
  try {
    const { data } = await api.post('/sales', {
      product_id: Number(form.product_id),
      quantity: Number(form.quantity),
      remark: form.remark,
    })
    ElMessage.success(`销售成功，更新后库存：${data.updated_stock}`)
    await loadData()
  } catch (error) {
    ElMessage.error(getErrorMessage(error))
  } finally {
    saving.value = false
  }
}

onMounted(loadData)
</script>

<template>
  <div class="page-panel">
    <el-form label-position="top" class="form-grid" @submit.prevent="submitSale">
      <el-form-item label="商品" required>
        <el-select
          v-model="form.product_id"
          data-testid="sale-product-select"
          placeholder="请选择商品"
          filterable
          style="width: 100%"
        >
          <el-option
            v-for="product in products"
            :key="product.id"
            :label="`${product.name}（${product.sku}，库存 ${product.stock}）`"
            :value="product.id"
          />
        </el-select>
      </el-form-item>
      <el-form-item label="销售数量" required>
        <el-input-number
          v-model="form.quantity"
          data-testid="sale-quantity-input"
          :min="1"
          :precision="0"
        />
      </el-form-item>
      <el-form-item label="备注">
        <el-input v-model="form.remark" data-testid="sale-remark-input" />
      </el-form-item>
      <div class="form-actions">
        <el-button
          type="primary"
          native-type="submit"
          :loading="saving"
          data-testid="sale-submit-button"
        >
          提交销售
        </el-button>
        <el-button :loading="loading" data-testid="sale-refresh-button" @click="loadData">
          刷新库存
        </el-button>
      </div>
    </el-form>

    <el-divider />

    <el-table
      v-loading="loading"
      :data="inventory"
      data-testid="sale-inventory-table"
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
