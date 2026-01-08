import multiprocessing
import subprocess
import signal
import sys


def run_backend():
    """
    函数用于启动FastAPI后端服务
    通过调用subprocess来执行包含后端代码的python文件（这里假设为backend.py）
    """
    try:
        subprocess.run(["python", "backend.py"], check=True)
    except KeyboardInterrupt:
        print("后端服务进程被用户中断，进行相应清理或提示操作...")


def run_sensor_collection():
    """
    函数用于启动传感器数据采集功能
    通过调用subprocess来执行包含传感器采集代码的python文件（这里假设为sensor.py）
    """
    try:
        subprocess.run(["python", "sensor.py"], check=True)
    except KeyboardInterrupt:
        print("传感器数据采集进程被用户中断，进行相应清理或提示操作...")


if __name__ == "__main__":
    # 创建两个进程，分别用于运行后端服务和传感器数据采集功能
    backend_process = multiprocessing.Process(target=run_backend)
    sensor_process = multiprocessing.Process(target=run_sensor_collection)

    # 为Ctrl + C信号注册处理函数，以便在接收到中断信号时能优雅地处理
    def signal_handler(sig, frame):
        print('接收到中断信号，正在停止进程...')
        backend_process.terminate()
        sensor_process.terminate()
        sys.exit(0)

    signal.signal(signal.SIGINT, signal_handler)

    # 启动两个进程
    backend_process.start()
    sensor_process.start()

    # 等待两个进程执行完毕（这里实际上后端服务和传感器采集功能一般是持续运行的，
    # 可以根据实际情况决定是否要添加一些额外逻辑来控制它们的结束，比如基于特定信号等）
    try:
        backend_process.join()
        sensor_process.join()
    except KeyboardInterrupt:
        print("主进程等待子进程时被用户中断，进行相应处理...")