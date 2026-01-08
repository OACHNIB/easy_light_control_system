# import serial
# import time
# import asyncio
# from tortoise import Tortoise
# from models.data import LightSensorData
# from datetime import datetime  # 导入datetime模块用于获取当前时间

# async def init_db():
#     await Tortoise.init(
#         db_url='mysql://root:271828@127.0.0.1/light_control',  # 替换为实际的数据库连接字符串
#         modules={'models': ['__main__']}
#     )
#     # await Tortoise.generate_schemas()


# async def read_and_extract_data():
#     try:
#         # 根据实际情况配置串口参数，这里示例使用COM3和波特率115200
#         ser = serial.Serial('COM3', 115200)
#     except serial.SerialException as e:
#         print(f"串口打开失败，错误信息: {e}")
#         return

#     try:
#         await init_db()
#         while True:
#             if ser.in_waiting > 0:
#                 data_bytes = ser.read(16)  # 读取16字节数据，假设每次接收的数据长度固定为16字节，可按实际调整
#                 if len(data_bytes) == 16:  # 验证读取到的数据长度是否正确
#                     valid_data = data_bytes[6:8]  # 提取第7、8字节作为有效数据，索引从0开始
#                     hex_str = valid_data.hex().upper()
#                     decimal_value = int(hex_str, 16)  # 将十六进制字符串转换为十进制整数
#                     light_intensity = decimal_value / 100.0  # 根据假设的转换关系转换为光照强度值，需按实际调整系数
#                     if light_intensity > 0.0:  # 排除光照强度为0.0的无效数据
#                         print(light_intensity)
#                         # 将有效数据插入数据库
#                         current_time = datetime.now()
#                         if light_intensity >= 300:
#                             # 将有效数据插入数据库，同时添加时间戳字段
#                             data = LightSensorData(value=light_intensity,timestamp=current_time,flag=True)
#                         else:
#                             data = LightSensorData(value=light_intensity,timestamp=current_time,flag=False)
                        
#                         # 检查数据量
#                         count = await LightSensorData.all().count()
#                         if count >= 100:
#                             # 获取最早的数据记录（假设id是按时间顺序递增的，这里获取id最小的记录）
#                             oldest_data = await LightSensorData.all().order_by("id").first()
#                             await oldest_data.delete()
#                         await data.save()
#                 else:
#                     print("读取到的数据长度不符合要求，可能数据传输有误，请检查。")
#             time.sleep(1)  # 每隔一秒收集一次数据
#     except serial.SerialException as e:
#         print(f"串口读取数据时出现异常: {e}")
#     except Exception as other_e:  # 捕获其他可能出现的异常，避免程序崩溃
#         print(f"其他异常: {other_e}")
#     finally:
#         if'ser' in locals():  # 判断ser是否已定义，避免未成功打开串口时报错
#             ser.close()


# async def handle_interrupt():
#     print("程序被用户手动中断，正在保存数据并关闭资源...")
#     loop = asyncio.new_event_loop()
#     asyncio.set_event_loop(loop)
#     tasks = asyncio.all_tasks(loop)
#     try:
#         await asyncio.gather(*tasks)
#         print("数据已保存，资源已关闭，程序正常退出。")
#     except asyncio.CancelledError:
#         print("部分异步任务被取消，可能存在数据未完全保存的情况，请检查。")
#     finally:
#         loop.close()


# if __name__ == "__main__":
#     try:
#         asyncio.run(read_and_extract_data())
#     except KeyboardInterrupt:
#         asyncio.run(handle_interrupt())



import serial
import time
import asyncio
import threading
from tortoise import Tortoise
from models.data import LightSensorData
from datetime import datetime
from fastapi import FastAPI
import uvicorn
from fastapi.middleware.cors import CORSMiddleware

# 定义FastAPI应用实例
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
# 全局的串口对象，方便在不同函数中访问
ser = None


async def init_db():
    await Tortoise.init(
        db_url='mysql://root:271828@127.0.0.1/light_control',  # 替换为实际的数据库连接字符串
        modules={'models': ['__main__']}
    )
    # await Tortoise.generate_schemas()


async def read_and_extract_data():
    global ser
    try:
        # 根据实际情况配置串口参数，这里示例使用COM3和波特率115200
        ser = serial.Serial('COM3', 115200)
    except serial.SerialException as e:
        print(f"串口打开失败，错误信息: {e}")
        return

    try:
        await init_db()
        while True:
            if ser.in_waiting > 0:
                data_bytes = ser.read(16)  # 读取16字节数据，假设每次接收的数据长度固定为16字节，可按实际调整
                if len(data_bytes) == 16:  # 验证读取到的数据长度是否正确
                    valid_data = data_bytes[6:8]  # 提取第7、8字节作为有效数据，索引从0开始
                    hex_str = valid_data.hex().upper()
                    decimal_value = int(hex_str, 16)  # 将十六进制字符串转换为十进制整数
                    light_intensity = decimal_value / 100.0  # 根据假设的转换关系转换为光照强度值，需按实际调整系数
                    if light_intensity > 0.0:  # 排除光照强度为0.0的无效数据
                        print(light_intensity)
                        # 将有效数据插入数据库
                        current_time = datetime.now()
                        if light_intensity >= 300:
                            # 将有效数据插入数据库，同时添加时间戳字段
                            data = LightSensorData(value=light_intensity, timestamp=current_time, flag=True)
                        else:
                            data = LightSensorData(value=light_intensity, timestamp=current_time, flag=False)

                        # 检查数据量
                        count = await LightSensorData.all().count()
                        if count >= 100:
                            # 获取最早的数据记录（假设id是按时间顺序递增的，这里获取id最小的记录）
                            oldest_data = await LightSensorData.all().order_by("id").first()
                            await oldest_data.delete()
                        await data.save()
                else:
                    print("读取到的数据长度不符合要求，可能数据传输有误，请检查。")
            time.sleep(1)  # 每隔一秒收集一次数据
    except serial.SerialException as e:
        print(f"串口读取数据时出现异常: {e}")
    except Exception as other_e:  # 捕获其他可能出现的异常，避免程序崩溃
        print(f"其他异常: {other_e}")
    finally:
        if ser:
            ser.close()


async def handle_interrupt():
    print("程序被用户手动中断，正在保存数据并关闭资源...")
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    tasks = asyncio.all_tasks(loop)
    try:
        await asyncio.gather(*tasks)
        print("数据已保存，资源已关闭，程序正常退出。")
    except asyncio.CancelledError:
        print("部分异步任务被取消，可能存在数据未完全保存的情况，请检查。")
    finally:
        loop.close()


def run_sensor_data_task():
    try:
        asyncio.run(read_and_extract_data())
    except KeyboardInterrupt:
        asyncio.run(handle_interrupt())


@app.get("/open")
async def open_serial():
    try:
        global ser
        if not ser.is_open:
            ser.open()
        hex_data = "CCEE01090900000000000000000000FF"
        byte_data = bytes.fromhex(hex_data)
        ser.write(byte_data)
        # 等待一段时间，可根据实际情况调整等待时间
        await asyncio.sleep(1.5)
        # 这里可以添加代码来读取串口的返回数据，以确认命令是否被成功执行
        return {"message": "已发送打开电机传感器的命令"}
    except serial.SerialException as e:
        return {"error": f"操作失败，错误信息: {e}"}



@app.get("/close")
async def close_serial():
    try:
        global ser
        if ser.is_open:
            hex_data = "CCEE01090B00000000000000000000FF"
            byte_data = bytes.fromhex(hex_data)
            ser.write(byte_data)
            # 等待一段时间，可根据实际情况调整等待时间
            await asyncio.sleep(1.5)
            # 这里可以添加代码来读取串口的返回数据，以确认命令是否被成功执行
            return {"message": "已发送关闭电机传感器的命令"}
        else:
            return {"message": "串口未打开，无法发送关闭命令"}
    except serial.SerialException as e:
        return {"error": f"操作失败，错误信息: {e}"}



if __name__ == "__main__":
    # 创建用于运行传感器数据相关任务的子线程
    sensor_thread = threading.Thread(target=run_sensor_data_task)
    sensor_thread.start()

    # 创建用于运行FastAPI服务的子线程
    fastapi_thread = threading.Thread(target=lambda: uvicorn.run(app, host="127.0.0.1", port=8888))
    fastapi_thread.start()

    # 可以在这里添加主线程的其他逻辑，或者等待子线程结束（根据实际需求决定）
    # 例如，让主线程等待两个子线程执行完毕
    sensor_thread.join()
    fastapi_thread.join()