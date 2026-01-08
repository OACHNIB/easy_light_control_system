# 智能路灯控制系统

学校课设：使用fastapi+vue控制光敏传感器实现web检测与控制路灯光照

项目采用前后端分离的架构，前端使用vue3脚手架+vite+axios+element-plus组件库，在frontend目录下打开终端输入npm i安装package.josn文件中说明的需要的依赖库，npm run dev启动前端网页。

## 功能特性

- 实时数据采集：通过串口实时采集传感器数据
- 数据可视化：前端展示采集的数据
- AI分析：使用Ollama 3.1模型分析数据并提供光照调节建议
- 控制：根据分析结果手动控制电机调节光照
- 数据存储：将采集的数据存储到数据库中

## 环境要求

- Python 3.8+
- Node.js 16+
- MySQL 8.0+
- Ollama 3.1
- 串口通信
- 传感器

前端下载的依赖模块在node_modules文件夹
