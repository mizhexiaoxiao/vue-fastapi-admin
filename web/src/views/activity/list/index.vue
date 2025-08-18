<script setup>
import { onMounted, ref, resolveDirective } from 'vue';
import { useCRUD } from '@/composables'
import { getOrderList } from '~/src/api/order';

defineOptions({ name: "activity_list" });
onMounted(() => {
})

const queryItems = ref({});
const list = ref([]); // 列表数据
const vPermission = resolveDirective('permission')

const {
  // modalVisible,
  // modalTitle,
  // modalLoading,
  // handleSave,
  // modalForm,
  // modalFormRef,
  // handleEdit,
  // handleDelete,
  // handleAdd,
} = useCRUD({
  name: 'API',
  initForm: {},
  refresh: () => $table.value?.handleSearch(),
})

onMounted(() => {
  $table.value?.handleSearch()
})

async function handleRefreshApi() {
  await $dialog.confirm({
    title: '提示',
    type: 'warning',
    content: '此操作会根据后端 app.routes 进行路由更新，确定继续刷新 API 操作？',
    async confirm() {
      $message.success('刷新完成')
      $table.value?.handleSearch()
    },
  })
}
</script>

<template>
  <CommonPage show-footer title="订单列表">
    <template #action>
      <div>
        <NButton
          v-permission="'post/api/v1/api/refresh'"
          class="float-right mr-15"
          type="warning"
          @click="handleRefreshApi"
        >
          <TheIcon icon="material-symbols:refresh" :size="18" class="mr-5" />刷新订单
        </NButton>
      </div>
    </template>

    <CrudTable
      ref="$table"
      v-model:query-items="queryItems"
      :columns="columns"
      :get-data="getOrderList"
    >
      <template #queryBar>
        <QueryBarItem label="路径" :label-width="40">
          <NInput
            v-model:value="queryItems.path"
            clearable
            type="text"
            placeholder="请输入搜索词"
            @keypress.enter="$table?.handleSearch()"
          />
        </QueryBarItem>
      </template>
    </CrudTable>
  </CommonPage>
</template>

<style scoped></style>
