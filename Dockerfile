# 使用基于 Chrome 的 Selenium Docker 镜像
FROM selenium/standalone-chrome

# 更新软件包列表
RUN apt-get update
# 安装 Python3
RUN apt-get install -y python3
# 安装 Python3 的 pip 工具
RUN apt-get install -y python3-pip
# 安装 xdotool 用于鼠标点击
RUN apt-get install -y xdotool

RUN apt-get install -y xvfb x11-xserver-utils  # 虚拟 X 环境（无头模式下必要）
# 复制脚本、扩展、依赖文件到容器
COPY TornadoCashWebSelenium.py /app/
COPY myclass /app/

COPY /home/wfj/tool/Browser/extension/12.15.2_0  /app/metamask_extension
COPY requirements.txt /app/

# 安装所有 Python 依赖
RUN pip3 install --no-cache-dir -r requirements.txt

WORKDIR /app

CMD ["python3", "your_script.py"]