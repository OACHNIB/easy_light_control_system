<template>
  <el-card class="chart-card">
    <div id="chartContainer" style="width: 100%; height: 400px"></div>
    <div>
    <el-button type="primary" @click="open">Open</el-button>
    <el-button type="danger" @click="close">Close</el-button>
    <el-alert
      v-if="showMessage"
      :title="messageTitle"
      :type="messageType"
      :show-icon="true"
      :closable="true"
    />
  </div>
  </el-card>
</template>

<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue';
import { ElCard } from 'element-plus';
import axios from 'axios';
import * as echarts from 'echarts';
import dayjs from 'dayjs'; // 引入dayjs用于时间格式化

// 用于存储光照强度数据
const lightSensorData = ref([]);
// 用于存储格式化后的时间戳数据（对应x轴）
const formattedTimestamps = ref([]);
// 定时器标识
let timer = null;


// 控制消息提示框是否显示
const showMessage = ref(false);
// 消息提示框的标题
const messageTitle = ref('');
// 消息提示框的类型（例如 success、error等对应不同样式）
const messageType = ref('');

const open = async () => {
  try {
    const response = await axios.get('http://127.0.0.1:8888/open');
    showMessage.value = true;
    messageTitle.value = response.data;
    messageType.value ='success';
  } catch (error) {
    showMessage.value = true;
    messageTitle.value = `请求出错: ${error.message}`;
    messageType.value = 'error';
  }
};

const close = async () => {
  try {
    const response = await axios.get('http://127.0.0.1:8888/close');
    showMessage.value = true;
    messageTitle.value = response.data;
    messageType.value ='success';
  } catch (error) {
    showMessage.value = true;
    messageTitle.value = `请求出错: ${error.message}`;
    messageType.value = 'error';
  }
};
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
    lightSensorData.value = response.data.map(item => item.value); // 提取光照强度值
    const rawTimestamps = response.data.map(item => item.timestamp); // 先获取原始时间戳
    // 对原始时间戳进行格式化处理
    formattedTimestamps.value = rawTimestamps.map(timestamp => dayjs(timestamp).format('YYYY年MM月DD日HH时mm分'));
    updateChart(); // 获取数据后更新图表
  } catch (error) {
    console.error('获取光照强度数据失败：', error);
  }
};

// 初始化图表
const chart = ref(null);
onMounted(() => {
  const chartDom = document.getElementById('chartContainer');
  chart.value = echarts.init(chartDom);
  const option = {
    xAxis: {
      type: 'category',
      data: []
    },
    yAxis: {
      type: 'value'
    },
    series: [
      {
        data: [],
        type: 'line'
      }
    ]
  };
  chart.value.setOption(option);
});

// 更新图表的函数
const updateChart = () => {
  if (chart.value) {
    chart.value.setOption({
      xAxis: {
        data: formattedTimestamps.value
      },
      series: [
        {
          data: lightSensorData.value
        }
      ]
    });
  }
};
</script>

<style scoped>
.chart-card {
  margin: 20px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}
</style>