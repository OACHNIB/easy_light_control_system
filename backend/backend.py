from fastapi import FastAPI
from tortoise.contrib.fastapi import register_tortoise
from models.data import LightSensorData
from settings import TORTOISE_ORM
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
import ollama

app = FastAPI()

# 定义允许的源列表，这里设置为允许所有源（"*"），在实际应用中可以根据需要限制
origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



# 定义接口函数，用于获取LightSensorData表的数据并返回给前端
@app.get("/light-sensor-data")
async def get_light_sensor_data():
    try:
        # 通过Tortoise ORM查询数据，先获取记录总数
        count = await LightSensorData.all().count()
        # 计算偏移量，确保获取后30条记录（如果总数小于30，则获取全部记录）
        offset = max(0, count - 30)
        # 使用offset和limit方法结合来获取后30条记录，并转换为字典形式
        data = await LightSensorData.all().offset(offset).limit(30).values()
        return data
    except Exception as e:
        return {"error": str(e)}
    
@app.get("/analyze-light-data")
async def analyze_light_data():
    try:
        # 通过Tortoise ORM查询数据，先获取记录总数
        count = await LightSensorData.all().count()
        # 计算偏移量，确保获取后30条记录（如果总数小于30，则获取全部记录）
        offset = max(0, count - 10)
        # 使用offset和limit方法结合来获取后30条记录，并转换为字典形式
        data = await LightSensorData.all().offset(offset).limit(10).values()
        # 将数据转换为适合ollama分析的格式，比如字符串拼接等，这里简单示例，根据ollama要求调整
        data_str = str(data)
        # 调用ollama进行分析，这里假设ollama有一个简单的run方法接收输入文本并返回分析结果字符串，按实际API调整
        response = ollama.chat(model='llama3.1', messages=({'role':'user','content':"请分析以下光照数据：" + data_str+'并简单预测一下未来一段时间如何调整光照用以满足用户需求，内容简洁'},))
        if response is None: 
            print("ollama返回结果为空，可能模型处理出现问题")
        return {"analysis_result": response}
    except Exception as e:
        return {"error": str(e)}

# 该方法会在fastapi启动时触发，内部通过传递进去的app对象，监听服务启动和终止事件
# 当检测到启动事件时，会初始化Tortoise对象，如果generate_schemas为True则还会进行数据库迁移
# 当检测到终止事件时，会关闭连接
register_tortoise(
    app,
    config=TORTOISE_ORM,
    generate_schemas=True,  # 如果数据库为空，则自动生成对应表单，生产环境不要开
    # add_exception_handlers=True,  # 生产环境不要开，会泄露调试信息
)

if __name__ == '__main__':
    # 启动fastapi并监听在127.0.0.1:8000
    uvicorn.run('backend:app', host='127.0.0.1', port=8000, reload=True)