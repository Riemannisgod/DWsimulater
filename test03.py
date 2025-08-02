from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import re
import json
from selenium.webdriver.chrome.service import Service
import time
import os
from selenium import webdriver
from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys



# 创建 ChromeOptions 对象
chrome_options = Options()
# 取消"Chrome正在受到自动化软件控制"的提示
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
# 取消开发者模式
chrome_options.add_experimental_option('useAutomationExtension', False)
# 设置窗口最大化
chrome_options.add_argument("--start-maximized")
# 添加代理
chrome_options.add_argument('--proxy-server=http://172.18.219.142:10809')
chrome_options.add_argument('--disable-gpu')
chrome_options.add_argument('--no-sandbox')


# 创建 Service 对象
service = Service('/home/wfj/tool/Browser/ChromeDriver/chromedriver-linux64/chromedriver')
# 创建 Chrome 浏览器实例
driver = webdriver.Chrome(service=service, options=chrome_options)
time.sleep(9999)  # 等待浏览器加载完成
try:
    # 访问指定网站
    driver.get("https://ipfs.io/ipfs/bafybeib4rg5gx7plrvzasrrqa3tcb3tnzm2goxhteaxsbem6hjpzsgihbu/")
    # driver.get("https://www.baidu.com/")
    
    # 打印当前页面标题
    print(f"当前页面标题: {driver.title}")
    
    # 等待用户输入，防止浏览器自动关闭
    input("按回车键退出...")

finally:
    # 关闭浏览器
    driver.quit()