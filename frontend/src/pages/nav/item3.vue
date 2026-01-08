<template>
  <div class="analysis-result-container">
    <el-button @click="fetchAnalysisResult">获取分析结果</el-button>
    <div v-if="showProgress" class="progress-container">
      <el-progress
        :text-inside="true"
        :stroke-width="15"
        :percentage="progressPercentage"
        class="custom-progress"
      />
    </div>
    <div v-if="analysisResult">
      <h2>Ollama模型分析结果</h2>
      <p><strong>模型：</strong>{{ analysisResult.model }}</p>
      <p><strong>创建时间：</strong>{{ analysisResult.created_at }}</p>
      <p><strong>完成状态：</strong>{{ analysisResult.done }}</p>
      <p><strong>总耗时：</strong>{{ formatDuration(analysisResult.total_duration) }}</p>
      <p><strong>加载耗时：</strong>{{ formatDuration(analysisResult.load_duration) }}</p>
      <!-- <p><strong>提示评估次数：</strong>{{ analysisResult.prompt_eval_count }}（用于评估输入提示的质量和相关性）</p> -->
      <p><strong>提示评估耗时：</strong>{{ formatDuration(analysisResult.prompt_eval_duration) }}</p>
      <!-- <p><strong>评估次数：</strong>{{ analysisResult.eval_count }}（用于生成和改进回答的迭代评估次数）</p> -->
      <p><strong>评估耗时：</strong>{{ formatDuration(analysisResult.eval_duration) }}</p>
      <h3>分析内容：</h3>
      <p v-html="formattedMessageContent"></p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick } from 'vue';
import axios from 'axios';

// 用于存储后端返回的ollama分析结果
const analysisResult = ref(null);
const formattedMessageContent = ref('');
const showProgress = ref(false); // 控制进度条是否显示，初始为不显示
const progressPercentage = ref(0); // 进度条的百分比，初始为0

const updateProgress = (newProgress) => {
  progressPercentage.value = newProgress;
  if (newProgress >= 100) {
    showProgress.value = false;
  }
};

const fetchAnalysisResult = async () => {
  try {
    showProgress.value = true; // 开始请求时显示进度条
    // 添加请求拦截器，在请求发送前进行相关设置
    axios.interceptors.request.use((config) => {
      progressPercentage.value = 0; // 重置进度条为0%
      return config;
    });
    // 添加响应拦截器，在收到响应时更新进度条并在进度条完成后处理响应数据
    axios.interceptors.response.use(
      async (response) => {
        let intervalId = setInterval(async () => {
          updateProgress(progressPercentage.value + 10);
          if (progressPercentage.value >= 100) {
            clearInterval(intervalId);
            // 进度条完成后，使用nextTick确保DOM更新后再处理响应数据
            await nextTick(() => {
              // 从后端响应中获取分析结果数据，这里根据前面FastAPI接口返回的格式来提取
              analysisResult.value = response.data.analysis_result;
              // 格式化分析内容中的换行符，使其在页面上正确显示换行效果
              formattedMessageContent.value = analysisResult.value.message.content.replace(
                /\n/g,
                '<br>'
              );
            });
          }
        }, 1000);
        return response;
      },
      (error) => {
        showProgress.value = false;
        return Promise.reject(error);
      }
    );
    // 向后端发送请求，这里假设后端接口地址为http://127.0.0.1:8000/analyze-light-data，根据实际情况调整
    const response = await axios.get('http://127.0.0.1:8000/analyze-light-data');
  } catch (error) {
    console.error('获取分析结果失败：', error);
    showProgress.value = false;
  }
};

// 定义函数将耗时数据转换为秒并保留两位小数
const formatDuration = (duration) => {
  return (duration / 1000000000).toFixed(2) +'s';
};

onMounted(() => {});
</script>

<style scoped>
.analysis-result-container {
  margin: 20px;
  padding: 20px;
  border: 1px solid #ccc;
  border-radius: 5px;
}
.progress-container {
  margin-top: 10px;
  margin-bottom: 10px;
}
.custom-progress.el-progress-bar__outer {
  background-color: #87CEEB; /* 天蓝色的十六进制颜色代码，可根据喜好调整 */
}
.custom-progress.el-progress-bar__inner {
  background-color: #87CEEB; /* 保持内外颜色一致，可根据需要设置不同的内圈颜色 */
}
</style>