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

# class Browser:
#     def __init__(self,
#             download_path='C:/Users/haveagoodtime/Desktop',  # 自定义文件下载路径
#             metamask_extension=r'D:\Tool\Extension\Chrome\METAMASK\12.15.2_0',
#             linuxsys=False,
#             process_id=0,
#             prompt_for_download=True  # 自动接受弹窗
#     ):# 1. 初始化浏览器
#         self.options = Options()
#         service = Service(r'D:\Tool\Plugs\ChromeDriver\135.0.7049.95\chromedriver-win64\chromedriver-win64\chromedriver.exe')
#         if metamask_extension:self.options.add_argument(f"--load-extension={metamask_extension}")  # 加载MetaMask扩展
#         # 下载设置
#         if download_path:
#             prefs = {
#                 "download.default_directory": download_path,
#                 "download.prompt_for_download": False
#             }
#         self.timesleep={'1':1,'10':10,'100':100,'300':300}
#         self.options.add_experimental_option("excludeSwitches", ["enable-automation"])  # 隐藏自动化控制提示
#         self.options.add_experimental_option("prefs", {
#             "credentials_enable_service": False,  # 禁用密码保存服务
#             "profile.password_manager_enabled": False  # 禁用密码管理器
#         })
#         if linuxsys:
#             service = Service('/home/wfj/tool/Browser/ChromeDriver/chromedriver-linux64/chromedriver')
#             metamask_extension = r'/home/wfj/tool/Browser/extension/12.15.2_0/'
#             self.options.add_argument('--proxy-server=http://172.18.219.142:10809')
#             self.options.add_argument(f"--load-extension={metamask_extension}")
#             self.driver = webdriver.Chrome(service=service, options=self.options)
#         else:
#             self.driver = webdriver.Chrome(service=service, options=self.options)
#         self.rpc_http='http://127.0.0.1:8545'
#         self.handles_log = []
#         self.process_id=process_id


class Browser:
    def __init__(self,
            download_path='C:/Users/haveagoodtime/Desktop',  # 自定义文件下载路径
            # user_data_dir=r'C:\Users\haveagoodtime\AppData\Local\Google\Chrome\User Data',  # 自定义Chrome用户数据目录,
            metamask_extension=r'D:\Tool\Extension\Chrome\METAMASK\12.15.2_0',
            # metamask_extension='C:/Users/haveagoodtime/AppData/Local/Google/Chrome/User Data/Default/Extensions/nkbihfbeogaeaoehlefnkodbefgpgknn/12.15.2_0',
            linuxsys=False,
            process_id=0,
            prompt_for_download=True  # 自动接受弹窗
    ):# 1. 初始化浏览器
        self.options = Options()
        # 基础配置
        # if user_data_dir:
        #     self.options.add_argument(f"--user-data-dir='{user_data_dir}'")  # 复用用户数据
        # options.add_argument("--disable-blink-features=AutomationControlled")
        # options.add_experimental_option("excludeSwitches", ["enable-automation"])
        # options.add_experimental_option('useAutomationExtension', False)
        # options.add_argument(f"--disable-extensions-except={path_to_metamask_extension}")
        # options.add_argument("--remote-debugging-port=9222")  # 保持浏览器调试端口开放
        service = Service(r'D:\Tool\Plugs\ChromeDriver\135.0.7049.95\chromedriver-win64\chromedriver-win64\chromedriver.exe')
        if metamask_extension:self.options.add_argument(f"--load-extension={metamask_extension}")  # 加载MetaMask扩展
        # 下载设置
        if download_path:
            prefs = {
                "download.default_directory": download_path,
                "download.prompt_for_download": False
            }
        #     self.options.add_experimental_option("prefs", prefs)
        self.timesleep={'1':1,'10':10,'100':100,'300':300}
        self.options.add_experimental_option("excludeSwitches", ["enable-automation"])  # 隐藏自动化控制提示
        self.options.add_experimental_option("prefs", {
            "credentials_enable_service": False,  # 禁用密码保存服务
            "profile.password_manager_enabled": False  # 禁用密码管理器
        })

        if linuxsys:
            service = Service('/home/wfj/tool/Browser/ChromeDriver/chromedriver-linux64/chromedriver')
            metamask_extension = r'/home/wfj/tool/Browser/extension/12.15.2_0/'
            self.options.add_argument('--proxy-server=http://172.18.219.142:10809')
            # self.options.add_argument('--proxy-server=socks5://192.168.124.62:10808')
            self.options.add_argument(f"--load-extension={metamask_extension}")
            #self.options.add_argument('--headless')
            # self.options.add_argument('--disable-gpu')
            # self.options.add_argument('--no-sandbox')
            #self.options.add_argument('--headless=new')
            self.driver = webdriver.Chrome(service=service, options=self.options)
        else:
            self.driver = webdriver.Chrome(service=service, options=self.options)

        # self.driver = webdriver.Chrome(options=self.options)
        # self.rpc_http = 'https://virtual.mainnet.rpc.tenderly.co/691dca0c-ceae-4b90-8412-9ff6c8a7224e'
        self.rpc_http='http://127.0.0.1:8545'
        # self.rpc_http='http://127.0.0.1:8546'
        #self.driver.maximize_window()
        self.handles_log = []
        self.process_id=process_id

    def window_count_increased(self,driver):
        return len(self.driver.window_handles) > len(self.handles_log)

    def open_url(self, url, new_tab=True):
        """
         打开URL，支持新标签页打开
         """
        if new_tab:
            self.handles_log=self.driver.window_handles
            # 执行CDP命令打开新标签页
            self.driver.execute_cdp_cmd('Target.createTarget', {'url': 'about:blank'})
            # 使用 WebDriverWait 等待窗口句柄数量增加
            try:WebDriverWait(self.driver, 100).until(self.window_count_increased)
            except TimeoutException:print('no find window_count_increased')
            # 切换到新打开的标签页
            for handle in self.driver.window_handles:
                if handle not in self.handles_log:
                    new_tab=handle
                    break
            self.driver.switch_to.window(new_tab)
            # 在新标签页中打开目标URL
            self.driver.get(url)
        else:
            self.driver.get(url)

    def wait_for_page_title(self, title_text, timeout=10):
        """
        等待页面标题包含指定文本
        :param title_text: 期望的标题文本（部分匹配）
        :param timeout: 超时时间（秒）
        :return: 标题匹配成功返回 True，超时返回 False
        """
        try:
            WebDriverWait(self.driver, timeout).until(EC.title_contains(title_text))
            return True
        except TimeoutException:
            print(f"页面标题未在 {timeout} 秒内包含 '{title_text}'")
            return False

    def switch_tab(self, tab_title):
        """切换标签页"""
        def check_tab_title(driver):
            for handle in self.driver.window_handles:
                self.driver.switch_to.window(handle)  # 先切换窗口
                # print(self.driver.title)
                if tab_title in self.driver.title:  # 再获取当前窗口标题
                    return True
        try:
            WebDriverWait(self.driver, 300).until(check_tab_title)
            # print('target window find')
        except TimeoutException:
            print('no find new window ')
        for window in self.driver.window_handles:
            # print(self.driver.title)
            self.driver.switch_to.window(window)
            if self.driver.title == tab_title:
                return 0
        print('no find target window')


    def accept_alert(self, timeout=10):
        """处理alert弹窗[[5]]"""
        try:
            WebDriverWait(self.driver, timeout).until(EC.alert_is_present())
            alert = self.driver.switch_to.alert
            alert.accept()
        except:
            pass






