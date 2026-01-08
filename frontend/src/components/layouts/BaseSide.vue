<script lang="ts" setup>
import {
  Document,
  Menu as IconMenu,
  Location,
  Setting,
} from '@element-plus/icons-vue'

function handleOpen(key: string, keyPath: string[]) {
  console.log(key, keyPath)
}
function handleClose(key: string, keyPath: string[]) {
  console.log(key, keyPath)
}
</script>

<template>
  <el-menu
    router
    default-active="1"
    class="el-menu-vertical-demo"
    @open="handleOpen"
    @close="handleClose"
  >
    <el-sub-menu index="1">
      <template #title>
        <el-icon>
          <Location />
        </el-icon>
        <span>路灯控制系统</span>
      </template>
      <el-menu-item-group>
        <el-menu-item index="/nav/item1">
          数据采集与展示
        </el-menu-item>
        <el-menu-item index="/nav/item2">
          图表演示
        </el-menu-item>
      </el-menu-item-group>
    </el-sub-menu>
    <el-menu-item index="/nav/item3">
      <el-icon>
        <IconMenu />
      </el-icon>
      <template #title>
        AI大模型分析
      </template>
    </el-menu-item>
  </el-menu>
</template>
