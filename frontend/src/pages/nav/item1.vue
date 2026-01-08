<template>
  <el-card class="data-card">
    <el-table :data="formattedLightSensorData" style="width: 100%">
      <el-table-column prop="id" label="ID" width="180" />
      <el-table-column prop="value" label="光照强度" width="180" />
      <el-table-column prop="timestamp" label="时间戳" />
      <el-table-column prop="flag" label="判断标志" />
    </el-table>
  </el-card>
</template>

<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue';
// import { ElCard, ElTable, ElTableColumn } from 'element-plus';
import axios from 'axios';
import dayjs from 'dayjs'; // 引入dayjs用于时间格式化，需要先安装dayjs（npm install dayjs）

// 用于存储原始光照强度数据
const lightSensorData = ref([]);
// 用于存储格式化后的数据（包含格式化后的时间戳）
const formattedLightSensorData = ref([]);

let timer = null;

// 在组件挂载后发起请求获取数据，并启动定时任务
onMounted(() => {
  requestData();
  timer = setInterval(requestData, 1000); // 每隔1秒发起一次请求（这里按你原代码逻辑调整为1秒，你可按需更改）
});

// 在组件卸载前清除定时器，避免内存泄漏
onBeforeUnmount(() => {
  if (timer) {
    clearInterval(timer);
  }
});

const requestData = async () => {
  try {
    const response = await axios.get('http://127.0.0.1:8000/light-sensor-data');
    lightSensorData.value = response.data;
    // 调用函数对获取到的数据进行格式化处理
    formattedLightSensorData.value = formatData(lightSensorData.value);
  } catch (error) {
    console.error('获取光照强度数据失败：', error);
  }
};

// 定义数据格式化函数
const formatData = (data) => {
  return data.map((item) => {
    const formattedTime = dayjs(item.timestamp).format('YYYY年MM月DD日HH时mm分');
    return {
     ...item,
      timestamp: formattedTime
    };
  });
};
</script>

<style scoped>
.data-card {
  margin: 20px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}
</style>
