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
import pyperclip
from web3 import Web3, HTTPProvider
from filelock import FileLock
import random

class MetaMask:
    def __init__(self, Browser,wallet_path, Hardhat,password='W19823764w!', extension_path=None, user_data_dir=None):
        """
        初始化MetaMask扩展
        :param driver: WebDriver实例
        :param password: MetaMask解锁密码
        :param extension_path: MetaMask扩展本地路径（可选）
        :param user_data_dir: Chrome用户数据目录（可选，用于复用已有账户）
        """
        self.Browser = Browser
        self.driver = Browser.driver
        self.password = password
        self.extension_path = extension_path
        self.user_data_dir = user_data_dir
        self.wallet={'password':password,"mnemonic": {},"account": {}}
        self.wallet_path=wallet_path
        self.Hardhat=Hardhat
        # self.save_wallet()
        # # 配置MetaMask扩展
        # if self.user_data_dir:
        #     self.driver.switch_to.new_window('tab')
        #     self.driver.get("chrome-extension://nkbihfbeogaeaoehlefnkodbefgpgknn/home.html")
        # elif self.extension_path:
        #     self.driver.install_addon(self.extension_path, temporary=True)
        # else:
        #     raise ValueError("需提供extension_path或user_data_dir")
    def initialize(self):
        pass

    def save_wallet(self):
        #首先如果钱包地址不为空的话就更新钱包余额
        if self.wallet['account']:
            for i in range(len(self.wallet['account'])):
                address=self.wallet['account'][f'Account {i+1}']['address']
                balance=self.Hardhat.web3.eth.get_balance(address)
                self.wallet['account'][f'Account {i + 1}']['balance']=balance
        with FileLock(self.wallet_path + '.lock'):
            with open(self.wallet_path, 'w') as f:
                json.dump(self.wallet, f)
        # with open(self.wallet_path, 'w') as f:
        #     json.dump(self.wallet, f)
            # print('wallet already saved in ',self.wallet_path)

    def create_wallet(self,mnemonic_path=None,mnemonic=True):
        # return True
        """创建新的MetaMask钱包"""
        # try:#同意条款按键加载完成
        #     agree_terms = WebDriverWait(self.driver, 100).until(EC.presence_of_element_located((By.XPATH,'//*[@id="onboarding__terms-checkbox"]')))
        # except TimeoutException:
        #     print('no find agree_terms button')
        try:#同意条款
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/ul/li[1]/div/input')))
            agree_terms = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/ul/li[1]/div/input')))
            agree_terms.click()
        except TimeoutException:
            print('no find agree_terms button')
            return False
        try:#创建新钱包
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/ul/li[2]/button')))
            create_new_wallet_button = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/ul/li[2]/button')))
            create_new_wallet_button.click()
        except TimeoutException:
            print('no find create_new_wallet_button button')
            return False
        try:#同意改进MetaMask
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/button[2]')))
            agree_improve_metamask = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[2]/button[2]')))
            agree_improve_metamask.click()
        except TimeoutException:
            print('no find agree_improve_metamask button')
            return False
        # return True
        try:#输入密码
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[1]/label/input')))
            new_password = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[1]/label/input')))
            new_password.send_keys(self.password)
        except TimeoutException:
            print('no find new_password button')
            return False
        try:#确认密码
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[2]/label/input')))
            confirm_new_password = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[2]/label/input')))
            confirm_new_password.send_keys(self.password)
        except TimeoutException:
            print('no find confirm_new_password button')
            return False
        try:#明白METAMASK不可恢复密码
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[3]/label/span[1]/input')))
            anderstand_inretrive = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[3]/label/span[1]/input')))
            anderstand_inretrive.click()
        except TimeoutException:
            print('no find anderstand_inretrive button')
            return False
        try:#创建新钱包
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/button')))
            create_new_wallet_button2 = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/button')))
            create_new_wallet_button2.click()
        except TimeoutException:
            print('no find create_new_wallet_button2 button')
            return False
        if mnemonic:
            try:#保护我的钱包
                WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[3]/button[2]')))
                protect_my_wallet_button = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[3]/button[2]')))
                protect_my_wallet_button.click()
            except TimeoutException:
                print('no find protect_my_wallet_button button')
                return False

            try: # 显示私钥助记词
                WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[6]/button')))
                uncover_mnemonic = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[6]/button')))
                uncover_mnemonic.click()
            except TimeoutException:
                print('no find uncover_mnemonic button')
                return False

            try: # 等待私钥助记词并保存
                WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located(
                    (By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[5]/div/div[1]/div[2]')))
                items = self.driver.find_elements(By.CSS_SELECTOR,'.recovery-phrase__chip.chip.chip--border-color-border-default.chip--background-color-undefined.chip--max-content')
                mnemonic_json={}
                # print('len of items',len(items))
                for mnemonic_i in range(len(items)):
                    # print(items[mnemonic_i].text)
                    mnemonic_json[f'{mnemonic_i+1}']=items[mnemonic_i].text
                self.wallet['mnemonic']=mnemonic_json
            except TimeoutException:
                print('no find uncover_mnemonic')
                return False
            try:
                WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[6]/div/button')))
                mnemonic_next_step = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[6]/div/button')))
                mnemonic_next_step.click()#下一步
            except TimeoutException:
                print('no find mnemonic_next_step button')
                return False
            try:#确认填写私钥助记词
                WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'.recovery-phrase__chip-item')))
                items_confirm = self.driver.find_elements(By.CSS_SELECTOR,'.recovery-phrase__chip-item')
                # print('len of items_confirm:',len(items_confirm))
                # print(items_confirm)
                # time.sleep(1000)
                for items_element in range(len(items_confirm)):
                    # print('now is items: ',items_element)
                    items_input = items_confirm[items_element].find_elements(By.CSS_SELECTOR, '.recovery-phrase__chip--with-input.chip--with-input.chip.chip--border-color-primary-default.chip--background-color-undefined.chip--max-content')
                    if len(items_input)>0:
                        items_input[0].click()
                        # print(type(items_input[0]))
                        # # time.sleep(10)
                        # print(type(mnemonic_json[items_element+1]))
                        # print(mnemonic_json[items_element+1])
                        confirm_new_password = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable(
                            (By.XPATH, f'/html/body/div[1]/div/div[2]/div/div/div/div[4]/div/div[{items_element+1}]/div[2]/input')))
                        # print(items_element + 1)
                        # print(mnemonic_json[f'{items_element + 1}'])
                        confirm_new_password.send_keys(mnemonic_json[f'{items_element + 1}'])
                        # return 0
                        # items_input[0].send_keys(mnemonic_json[items_element+1])
                    # WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, f'/html/body/div[1]/div/div[2]/div/div/div/div[4]/div/div[{mnemonic_i+1}]/div[2]')))
                    # mnemonic_element = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,f'/html/body/div[1]/div/div[2]/div/div/div/div[4]/div/div[{mnemonic_i+1}]/div[2]/input')))
                    # mnemonic_element=self.driver.find_element(By.XPATH,f'/html/body/div[1]/div/div[2]/div/div/div/div[4]/div/div[{mnemonic_i+1}]/div[2]')
                    # if not mnemonic_element.text==mnemonic_json[mnemonic_i+1]:
                    #     mnemonic_element.send_keys(mnemonic_json[mnemonic_i+1])
            except TimeoutException:
                print('no find protect_my_wallet_button button')
                return False
            try:
                WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[5]/button')))
                confirm_button = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[5]/button')))
                confirm_button.click()#确认私钥助记词按钮
            except TimeoutException:
                print('no find confirm_button')
                return False
            try:
                WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[3]/button')))
                donne_button = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[3]/button')))
                donne_button.click()#完成按钮
            except TimeoutException:
                print('no find donne_button')
                return False

        else:
            try:
                WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[3]/button[1]')))
                protect_my_wallet_button_not_now = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[3]/button[1]')))
                protect_my_wallet_button_not_now.click()  # 暂时不保护我的钱包
            except TimeoutException:
                print('no find protect_my_wallet_button_not_now button')
            try:
                WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[2]/div/div/section/div[1]/div/div/label/input')))
                undetstand_skip = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[2]/div/div/section/div[1]/div/div/label/input')))
                undetstand_skip.click()  #明白跳过助记词
            except TimeoutException:
                print('no find undetstand_skip button')
            try:
                WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[2]/div/div/section/div[2]/div/button[2]')))
                skip_mnemonic = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[2]/div/div/section/div[2]/div/button[2]')))
                skip_mnemonic.click()  # 跳过私钥助记词
            except TimeoutException:
                print('no find skip_mnemonic button')
            try:
                WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[3]/button')))
                create_done = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[3]/button')))
                create_done.click()  # 创建完成
            except TimeoutException:
                print('no find create_done button')
        try:
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/button')))
            next_step = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/button')))
            next_step.click()  # 下一步
        except TimeoutException:
            print('no find next_step button')
            return False
        try:
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/button')))
            next_step = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/button')))
            next_step.click()  # 下一步
        except TimeoutException:
            print('no find next_step button')
            return False

        # time.sleep(1)
        # pagesource=self.driver.page_source
        # # 保存到当前目录下
        # with open('./metamask_page_source3.html', 'w', encoding='utf-8') as file:
        #     file.write(pagesource)  # 写入文件
        # print('save succeed')

        try:# 正在连接以太坊主网 等待加载层消失
            WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.mm-box.loading-overlay')))
            try:WebDriverWait(self.driver, 300).until(EC.invisibility_of_element_located((By.CSS_SELECTOR, '.mm-box.loading-overlay')))
            except TimeoutException:print(f'{self.Browser.process_id}: loading-overlay dont disappear')
        except TimeoutException:
            # print(f'process {self.Browser.process_id} : no find loading-overlay ')
            pass
        try:  # 等待加载层消失
            WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[class="mm-box mm-text-field mm-text-field--size-lg mm-text-field--truncate mm-form-text-field__text-field mm-box--padding-right-0 mm-box--padding-left-0 mm-box--display-inline-flex mm-box--align-items-center mm-box--background-color-background-default mm-box--rounded-sm mm-box--border-width-1 box--border-style-solid"]')))
            try:WebDriverWait(self.driver, 300).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[class="mm-box mm-text-field mm-text-field--size-lg mm-text-field--truncate mm-form-text-field__text-field mm-box--padding-right-0 mm-box--padding-left-0 mm-box--display-inline-flex mm-box--align-items-center mm-box--background-color-background-default mm-box--rounded-sm mm-box--border-width-1 box--border-style-solid"]')))
            except TimeoutException:print(f'{self.Browser.process_id}: loading-overlay dont disappear')
        except TimeoutException:
            # print(f'process {self.Browser.process_id}:no find loading-overlay ')
            pass

        # 记录account 1的信息并保存
        try:  # 点击选择账户键
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '//*[@id="app-content"]/div/div[2]/div/div[2]/button/span[2]')))
            address_selector = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="app-content"]/div/div[2]/div/div[2]/button/span[2]')))
            address_selector.click()
        except TimeoutException:
            print('no find address_selector button')
            return False
        try:#点击账号设置的位置
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[class="mm-box mm-icon mm-icon--size-sm mm-box--display-inline-block mm-box--color-inherit"]')))
            WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR,'[class="mm-box mm-icon mm-icon--size-sm mm-box--display-inline-block mm-box--color-inherit"]')))
            account_settings=self.Browser.driver.find_elements(By.CSS_SELECTOR,'[class="mm-box mm-icon mm-icon--size-sm mm-box--display-inline-block mm-box--color-inherit"]')
            account_settings[len(account_settings)-1].click()
        except TimeoutException:
            print('no find account_settings button')
            return False
        try:#点击账号详情
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="account-list-menu-details"]')))
            account_details=WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR,'[data-testid="account-list-menu-details"]')))
            account_details.click()
        except TimeoutException:
            print('no find account_details button')
            return False
        try:#复制账号地址
            addressname_element=WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[class="mm-box mm-text qr-code__address-segments mm-text--body-md mm-box--margin-bottom-4 mm-box--color-text-default"]')))
            self.wallet['account'][f'Account 1'] ={
                'address':Web3.to_checksum_address(addressname_element.text),
                'balance':0,
                'activity':{'deposit':[],'withdraw':[]}}
        except TimeoutException:
            print('no find addressname_element button')
            return False
        try:  # 点击删除详情
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'[class="mm-box mm-button-icon mm-button-icon--size-sm mm-box--display-inline-flex mm-box--justify-content-center mm-box--align-items-center mm-box--color-icon-default mm-box--background-color-transparent mm-box--rounded-lg"]')))
            dele_details = self.Browser.driver.find_elements(By.CSS_SELECTOR, '[class="mm-box mm-button-icon mm-button-icon--size-sm mm-box--display-inline-flex mm-box--justify-content-center mm-box--align-items-center mm-box--color-icon-default mm-box--background-color-transparent mm-box--rounded-lg"]')
            dele_details[-1].click()
        except TimeoutException:
            print('no find dele_details button')
            return False
        time.sleep(1)
        # print(f'process {self.Browser.process_id} : create_wallet done')
        self.save_wallet()#保存钱包信息
        return 1

    def create_wallet_account(self,account_num):
        # 判断加载层


        # try:  # 点击复制账号地址
        #     WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '//*[@id="app-content"]/div/div[2]/div/div[2]/div/div/button/span[2]')))
        #     confirm_duplicate_address = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="app-content"]/div/div[2]/div/div[2]/div/div/button/span[2]')))
        #     confirm_duplicate_address.click()
        # except TimeoutException:
        #     print('no find confirm_duplicate_address button')
        # # 等待复制操作完成
        # time.sleep(1)
        # # 使用 pyperclip 获取剪贴板中的内容
        # address = pyperclip.paste()
        # try:  # 获取账号名称
        #     WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '//*[@id="app-content"]/div/div[2]/div/div[2]/button/span[1]/span')))
        #     address_name_block = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="app-content"]/div/div[2]/div/div[2]/button/span[1]/span')))
        #     AddressName = address_name_block.text
        # except TimeoutException:
        #     print('no find confirm_new_password button')
        # self.wallet['account'][f'{AddressName}']=address
        # if account_num==0:return 0
        if account_num > 0:
            for account_i in range(account_num):
                try:#点击选择账户键
                    WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH,'//*[@id="app-content"]/div/div[2]/div/div[2]/button/span[2]')))
                    address_selector = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'//*[@id="app-content"]/div/div[2]/div/div[2]/button/span[2]')))
                    address_selector.click()
                except TimeoutException:
                    print('no find address_selector button')
                if account_i==0:list_num=2
                else:list_num=3
                time.sleep(1)
                try:#点击添加账户或者钱包
                    WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'[data-testid="multichain-account-menu-popover-action-button"]')))
                    goto_add_address = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR,'[data-testid="multichain-account-menu-popover-action-button"]')))
                    goto_add_address.click()
                except TimeoutException:
                    print('no find goto_add_address button')
                try:#点击添加以太坊账户
                    WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[3]/div[3]/div/section/div/div[1]/button')))
                    add_etherum_address = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[3]/div[3]/div/section/div/div[1]/button')))
                    add_etherum_address.click()
                except TimeoutException:
                    print('no find add_etherum_address button')
                try:#点击添加账户键
                    WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[3]/div[3]/div/section/div/form/div[2]/button[2]')))
                    add_address_button = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[3]/div[3]/div/section/div/form/div[2]/button[2]')))
                    add_address_button.click()
                except TimeoutException:
                    print('no find add_address_button')
                # time.sleep(5)
                # # 判断加载层
                # try:  # 等待加载层消失
                #     WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'[class="mm-box mm-text-field mm-text-field--size-lg mm-text-field--truncate mm-form-text-field__text-field mm-box--padding-right-0 mm-box--padding-left-0 mm-box--display-inline-flex mm-box--align-items-center mm-box--background-color-background-default mm-box--rounded-sm mm-box--border-width-1 box--border-style-solid"]')))
                #     try:WebDriverWait(self.driver, 300).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'[class="mm-box mm-text-field mm-text-field--size-lg mm-text-field--truncate mm-form-text-field__text-field mm-box--padding-right-0 mm-box--padding-left-0 mm-box--display-inline-flex mm-box--align-items-center mm-box--background-color-background-default mm-box--rounded-sm mm-box--border-width-1 box--border-style-solid"]')))
                #     except TimeoutException:print(f'{self.Browser.process_id}: loading-overlay dont disappear')
                # except TimeoutException:print(f'process {self.Browser.process_id}: creat account num loading-overlay dont appear')
                #
                # try:#点击复制账号地址
                #     WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '//*[@id="app-content"]/div/div[2]/div/div[2]/div/div/button/span[2]')))
                #     confirm_duplicate_address = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'//*[@id="app-content"]/div/div[2]/div/div[2]/div/div/button/span[2]')))
                #     confirm_duplicate_address.click()
                # except TimeoutException:
                #     print('no find confirm_duplicate_address button')
                # # 等待复制操作完成
                # time.sleep(1)
                # # 使用 pyperclip 获取剪贴板中的内容
                # address = pyperclip.paste()
                # try:#获取账号名称
                #     WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '//*[@id="app-content"]/div/div[2]/div/div[2]/button/span[1]/span')))
                #     address_name_block = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'//*[@id="app-content"]/div/div[2]/div/div[2]/button/span[1]/span')))
                #     AddressName=address_name_block.text
                # except TimeoutException:
                #     print('no find address_name_block button')
                # self.wallet['account'][f'{AddressName}'] = address

        # for i in range(account_num+1):
        #     try:  # 等等账户详情消失（如果有的话）
        #         WebDriverWait(self.driver, 1).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'[class="mm-box mm-button-icon mm-button-icon--size-sm mm-box--display-inline-flex mm-box--justify-content-center mm-box--align-items-center mm-box--color-icon-default mm-box--background-color-transparent mm-box--rounded-lg"]')))
        #         try:WebDriverWait(self.driver, 10).until(EC.invisibility_of_element_located((By.CSS_SELECTOR,'[class="mm-box mm-button-icon mm-button-icon--size-sm mm-box--display-inline-flex mm-box--justify-content-center mm-box--align-items-center mm-box--color-icon-default mm-box--background-color-transparent mm-box--rounded-lg"]')))
        #         except TimeoutException:print(f'process {self.Browser.process_id}: account details dont appear')
        #     except TimeoutException:
        #         # print('no find dele_details button')
        #         pass
        #     try:  # 点击选择账户键
        #         WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '//*[@id="app-content"]/div/div[2]/div/div[2]/button/span[2]')))
        #         address_selector = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="app-content"]/div/div[2]/div/div[2]/button/span[2]')))
        #         address_selector.click()
        #     except TimeoutException:
        #         print('no find address_selector button')
        #     try:#点击账号设置的位置
        #         WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[class="mm-box mm-icon mm-icon--size-sm mm-box--display-inline-block mm-box--color-inherit"]')))
        #         WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR,'[class="mm-box mm-icon mm-icon--size-sm mm-box--display-inline-block mm-box--color-inherit"]')))
        #         account_settings=self.Browser.driver.find_elements(By.CSS_SELECTOR,'[class="mm-box mm-icon mm-icon--size-sm mm-box--display-inline-block mm-box--color-inherit"]')
        #         account_settings[len(account_settings)-account_num-1+i].click()
        #     except TimeoutException:
        #         print('no find account_settings button')
        #     try:#点击账号详情
        #         WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="account-list-menu-details"]')))
        #         account_details=WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR,'[data-testid="account-list-menu-details"]')))
        #         account_details.click()
        #     except TimeoutException:
        #         print('no find account_details button')
        #     try:#复制账号地址
        #         addressname_element=WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[class="mm-box mm-text qr-code__address-segments mm-text--body-md mm-box--margin-bottom-4 mm-box--color-text-default"]')))
        #         self.wallet['account'][f'Account {i+1}'] ={
        #             'address':Web3.to_checksum_address(addressname_element.text),
        #             'balance':0,
        #             'activity':{'deposit':[],'withdraw':[]}}
        #     except TimeoutException:
        #         print('no find addressname_element button')
        #     try:  # 点击删除详情
        #         WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'[class="mm-box mm-button-icon mm-button-icon--size-sm mm-box--display-inline-flex mm-box--justify-content-center mm-box--align-items-center mm-box--color-icon-default mm-box--background-color-transparent mm-box--rounded-lg"]')))
        #         dele_details = self.Browser.driver.find_elements(By.CSS_SELECTOR, '[class="mm-box mm-button-icon mm-button-icon--size-sm mm-box--display-inline-flex mm-box--justify-content-center mm-box--align-items-center mm-box--color-icon-default mm-box--background-color-transparent mm-box--rounded-lg"]')
        #         # print(len(dele_details))
        #         # print(dele_details[-1])
        #         # return 0
        #         dele_details[-1].click()
        #     except TimeoutException:
        #         print('no find dele_details button')
        #     time.sleep(1)

        # self.save_wallet()

        try:  # 点击选择账户键
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '//*[@id="app-content"]/div/div[2]/div/div[2]/button/span[2]')))
            address_selector = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="app-content"]/div/div[2]/div/div[2]/button/span[2]')))
            address_selector.click()
        except TimeoutException:
            print('no find address_selector button')
        try:  # 点击选择account1
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[class="mm-box multichain-account-menu-popover__list--menu-item mm-box--display-block"]')))
            WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[class="mm-box multichain-account-menu-popover__list--menu-item mm-box--display-block"]')))
            account_array = self.Browser.driver.find_elements(By.CSS_SELECTOR, '[class="mm-box multichain-account-menu-popover__list--menu-item mm-box--display-block"]')
            account_array[0].click()
        except TimeoutException:
            print('no find address_selector button')
        # print(f'process {self.Browser.process_id} : create_wallet_account done')

    def load_wallet(self, load_wallet_path):
        self.wallet = json.load(open(load_wallet_path, 'r'))
        # print(f'process {self.Browser.process_id} : load_wallet done ')
        # print(self.wallet)

    def login_wallet(self, new_password,pid,wallet_path=None):
        self.wallet = json.load(open(wallet_path, 'r'))
        mnemonic_json=self.wallet['mnemonic']
        self.save_wallet()

        try:
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/ul/li[1]/div/input')))
            agree_terms = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/ul/li[1]/div/input')))
            agree_terms.click()  # 同意条款
        except TimeoutException:
            print('no find agree_terms button')
        try:
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/ul/li[3]/button')))
            import_wallet_button = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/ul/li[3]/button')))
            import_wallet_button.click()  # 创建新钱包
        except TimeoutException:
            print('no find import_wallet_button button')
        try:
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/button[2]')))
            agree_improve_metamask = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[2]/button[2]')))
            agree_improve_metamask.click()#同意改进MetaMask
        except TimeoutException:
            print('no find agree_improve_metamask button')

        # print(mnemonic_json)
        # print(mnemonic_json[1])
        for mnemonic_i in range(len(mnemonic_json)):
            try:
                WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, f'/html/body/div[1]/div/div[2]/div/div/div/div[4]/div/div/div[3]/div[{mnemonic_i+1}]/div[1]/div/input')))
                mnemonic_element = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, f'/html/body/div[1]/div/div[2]/div/div/div/div[4]/div/div/div[3]/div[{mnemonic_i+1}]/div[1]/div/input')))
                mnemonic_element.send_keys(mnemonic_json[f'{mnemonic_i+1}'])  # 输入密码
            except TimeoutException:
                print('no find new_password button')
        try:
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[4]/div/button')))
            confirm_mnemonic = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[4]/div/button')))
            confirm_mnemonic.click()#确认私钥助记词
        except TimeoutException:
            print('no find confirm_mnemonic button')
        try:
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, f'/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[1]/label/input')))
            remake_password = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, f'/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[1]/label/input')))
            remake_password.send_keys(new_password)  # 输入新密码
        except TimeoutException:
            print('no find remake_password button')
        try:
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, f'/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[2]/label/input')))
            confirm_remake_password = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, f'/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[2]/label/input')))
            confirm_remake_password.send_keys(new_password)  # 确认新密码
        except TimeoutException:
            print('no find confirm_remake_password button')
        try:
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[3]/label/span[1]/input')))
            understand_inretrive = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[3]/label/span[1]/input')))
            understand_inretrive.click()#明白METAMASK不可恢复密码
        except TimeoutException:
            print('no find understand_inretrive button')
        try:
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/button')))
            import_my_wallet_button = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/button')))
            import_my_wallet_button.click()#导入我的钱包
        except TimeoutException:
            print('no find import_my_wallet_button button')
        try:
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[3]/button')))
            done_button = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[3]/button')))
            done_button.click()#完成
        except TimeoutException:
            print('no find done_button button')
        try:
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/button')))
            next_step_button = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[2]/button')))
            next_step_button.click()#下一步
        except TimeoutException:
            print('no find next_step_button')
        try:
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/button')))
            next_step_done = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[2]/button')))
            next_step_done.click()#完成
        except TimeoutException:
            print('no find next_step_done button')
        time.sleep(1)
        # pagesource=self.driver.page_source
        # # 保存到当前目录下
        # with open(f'./data/download/page_source{pid}pos1.html', 'w', encoding='utf-8') as file:
        #     file.write(pagesource)  # 写入文件
        # time.sleep(1)
        # with open(f'./data/download/page_source{pid}pos2.html', 'w', encoding='utf-8') as file:
        #     file.write(pagesource)  # 写入文件
        # time.sleep(3)
        # with open(f'./data/download/page_source{pid}pos3.html', 'w', encoding='utf-8') as file:
        #     file.write(pagesource)  # 写入文件
        # time.sleep(5)
        # with open(f'./data/download/page_source{pid}pos4.html', 'w', encoding='utf-8') as file:
        #     file.write(pagesource)  # 写入文件
        # print('save succeed')
        
        try:# 正在连接以太坊主网 等待加载层消失
            WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.mm-box.loading-overlay')))
            try:WebDriverWait(self.driver, 300).until(EC.invisibility_of_element_located((By.CSS_SELECTOR, '.mm-box.loading-overlay')))
            except TimeoutException:print(f'{self.Browser.process_id}: loading-overlay dont disappear')
        except TimeoutException:
            # print(f'process {self.Browser.process_id} : no find loading-overlay ')
            pass
        try:  # 等待加载层消失
            WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[class="mm-box mm-text-field mm-text-field--size-lg mm-text-field--truncate mm-form-text-field__text-field mm-box--padding-right-0 mm-box--padding-left-0 mm-box--display-inline-flex mm-box--align-items-center mm-box--background-color-background-default mm-box--rounded-sm mm-box--border-width-1 box--border-style-solid"]')))
            try:WebDriverWait(self.driver, 300).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[class="mm-box mm-text-field mm-text-field--size-lg mm-text-field--truncate mm-form-text-field__text-field mm-box--padding-right-0 mm-box--padding-left-0 mm-box--display-inline-flex mm-box--align-items-center mm-box--background-color-background-default mm-box--rounded-sm mm-box--border-width-1 box--border-style-solid"]')))
            except TimeoutException:print(f'{self.Browser.process_id}: loading-overlay dont disappear')
        except TimeoutException:
            # print(f'process {self.Browser.process_id}:no find loading-overlay ')
            pass
        # 恢复钱包的账户信息
        for account_i in range(len(self.wallet['account'])-1):
            try:  # 等待加载层消失
                WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'[class="mm-box mm-box--padding-top-0 mm-box--padding-right-4 mm-box--padding-bottom-4 mm-box--padding-left-4"]')))
                try:WebDriverWait(self.driver, 300).until(EC.invisibility_of_element_located((By.CSS_SELECTOR, '[class="mm-box mm-box--padding-top-0 mm-box--padding-right-4 mm-box--padding-bottom-4 mm-box--padding-left-4"]')))
                except TimeoutException:print(f'{self.Browser.process_id}: loading-overlay dont disappear')
            except TimeoutException:
                # print(f'process {self.Browser.process_id}:no find loading-overlay ')
                pass
            try:  # 等待加载层消失
                WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'[class="mm-box mm-text mm-text--body-sm mm-box--margin-top-2 mm-box--color-text-default"]')))
                try:WebDriverWait(self.driver, 300).until(EC.invisibility_of_element_located((By.CSS_SELECTOR, '[class="mm-box mm-text mm-text--body-sm mm-box--margin-top-2 mm-box--color-text-default"]')))
                except TimeoutException:print(f'{self.Browser.process_id}: loading-overlay dont disappear')
            except TimeoutException:
                # print(f'process {self.Browser.process_id}:no find loading-overlay ')
                pass

            try:  # 点击选择账户键
                WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located(
                    (By.XPATH, '//*[@id="app-content"]/div/div[2]/div/div[2]/button/span[2]')))
                address_selector = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable(
                    (By.XPATH, '//*[@id="app-content"]/div/div[2]/div/div[2]/button/span[2]')))
                address_selector.click()
            except TimeoutException:
                print('no find address_selector button')
            if account_i == 0:
                list_num = 2
            else:
                list_num = 3
            try:  # 点击添加账户或者钱包
                WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located(
                    (By.CSS_SELECTOR, '[data-testid="multichain-account-menu-popover-action-button"]')))
                goto_add_address = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, '[data-testid="multichain-account-menu-popover-action-button"]')))
                goto_add_address.click()
            except TimeoutException:
                print('no find goto_add_address button')
            try:  # 点击添加private key
                WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located(
                    (By.CSS_SELECTOR, '[data-testid="multichain-account-menu-popover-add-imported-account"]')))
                add_private_key = WebDriverWait(self.driver, 100).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-testid="multichain-account-menu-popover-add-imported-account"]')))
                add_private_key.click()
            except TimeoutException:
                print('no find add_private_key button')
            try:  # pase private key
                WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located(
                    (By.CSS_SELECTOR, '[class="mm-box mm-text mm-input mm-input--disable-state-styles mm-text-field__input mm-text--body-md mm-box--margin-0 mm-box--padding-0 mm-box--padding-right-2 mm-box--padding-left-4 mm-box--color-text-default mm-box--background-color-transparent mm-box--border-style-none"]')))
                input_private_key = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, '[class="mm-box mm-text mm-input mm-input--disable-state-styles mm-text-field__input mm-text--body-md mm-box--margin-0 mm-box--padding-0 mm-box--padding-right-2 mm-box--padding-left-4 mm-box--color-text-default mm-box--background-color-transparent mm-box--border-style-none"]')))
                input_private_key.send_keys(self.wallet['account'][f'Account {account_i+2}']['private_key'])
            except TimeoutException:
                print('no find input_private_key')
            try:  # 点击导入
                WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located(
                    (By.CSS_SELECTOR, '[data-testid="import-account-confirm-button"]')))
                import_address_button = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, '[data-testid="import-account-confirm-button"]')))
                import_address_button.click()
            except TimeoutException:
                print('no find import_address_button')
            # 将当前html下载下来
            # time.sleep(3)
            # print('save succeed')
        # print(f'process {self.Browser.process_id} : login_wallet done ')

        try:  # 点击选择账户键
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '//*[@id="app-content"]/div/div[2]/div/div[2]/button/span[2]')))
            address_selector = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="app-content"]/div/div[2]/div/div[2]/button/span[2]')))
            address_selector.click()
        except TimeoutException:
            print('no find address_selector button')
        try:  # 点击选择account1
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[class="mm-box multichain-account-menu-popover__list--menu-item mm-box--display-block"]')))
            WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[class="mm-box multichain-account-menu-popover__list--menu-item mm-box--display-block"]')))
            account_array = self.Browser.driver.find_elements(By.CSS_SELECTOR, '[class="mm-box multichain-account-menu-popover__list--menu-item mm-box--display-block"]')
            account_array[0].click()
        except TimeoutException:
            print('no find address_selector button')

    def switch_account(self,account_name):
        # 获取account_name这个字符串中最后一位的数字
        account_num=int(account_name[-1])
        try:  # 点击选择账户键
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located(
                (By.XPATH, '//*[@id="app-content"]/div/div[2]/div/div[2]/button/span[2]')))
            address_selector = WebDriverWait(self.driver, 100).until(
                EC.element_to_be_clickable((By.XPATH, '//*[@id="app-content"]/div/div[2]/div/div[2]/button/span[2]')))
            address_selector.click()
        except TimeoutException:
            print('no find address_selector button')
        try:  # 点击选择account1
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR,
                                                                                    '[class="mm-box multichain-account-menu-popover__list--menu-item mm-box--display-block"]')))
            WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR,
                                                                              '[class="mm-box multichain-account-menu-popover__list--menu-item mm-box--display-block"]')))
            account_array = self.Browser.driver.find_elements(By.CSS_SELECTOR,
                                                              '[class="mm-box multichain-account-menu-popover__list--menu-item mm-box--display-block"]')
            account_array[account_num-1].click()
        except TimeoutException:
            print('no find address_selector button')
        # print(f'process {self.Browser.process_id} : create_wallet_account done')

    def change_rpc(self,rpc_address=None):
        if rpc_address:
            # return 0
            time.sleep(10)
            try:
                WebDriverWait(self.driver, 300).until(EC.visibility_of_element_located((By.XPATH,'/html/body/div[1]/div/div[2]/div/div[1]/button/span')))
                network_selector = WebDriverWait(self.driver, 300).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div[1]/button/span')))
                # print('network_selector done')
                # time.sleep(15)
                network_selector.click()  # 选择网络
            except TimeoutException:
                print('no find network_selector button')
            try:
                WebDriverWait(self.driver, 300).until(EC.visibility_of_element_located((By.XPATH,'/html/body/div[3]/div[3]/div/section/div[1]/div[3]/div[2]/div[1]/div/button/span')))
                edit_network = WebDriverWait(self.driver, 300).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[3]/div[3]/div/section/div[1]/div[3]/div[2]/div[1]/div/button/span')))
                edit_network.click()  # 编辑网络
                # print('edit_network.click()')
            except TimeoutException:
                print('no find edit_network button')
            # return 0
            try:
                WebDriverWait(self.driver, 300).until(EC.visibility_of_element_located((By.XPATH,'/html/body/div[6]/div[2]/div/button/div/div/p')))
                edit_network_button = WebDriverWait(self.driver, 300).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[6]/div[2]/div/button/div/div/p')))
                edit_network_button.click()  # 编辑网络button
                # # # 获取元素的位置和大小
                # location = edit_network_button.location
                # size = edit_network_button.size
                # print(f"元素的位置: {location}")
                # print(f"元素的大小: {size}")
                # print(edit_network_button.text)
            except TimeoutException:
                print('no find edit_network_button button')
            # return 0
            try:
                WebDriverWait(self.driver, 300).until(EC.visibility_of_element_located((By.XPATH,'/html/body/div[3]/div[3]/div/section/div/div[1]/div[2]/div/button/span')))
                select_rpc = WebDriverWait(self.driver, 300).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[3]/div[3]/div/section/div/div[1]/div[2]/div/button/span')))
                select_rpc.click()  # 选择rpc
            except TimeoutException:
                print('no find select_rpc button')
            try:
                WebDriverWait(self.driver, 300).until(EC.visibility_of_element_located((By.XPATH,'/html/body/div[3]/div[3]/div/section/div/div[1]/div[2]/div[2]/div/div[2]/button')))
                add_rpc = WebDriverWait(self.driver, 300).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[3]/div[3]/div/section/div/div[1]/div[2]/div[2]/div/div[2]/button')))
                add_rpc.click()  # 添加rpc
            except TimeoutException:
                print('no find add_rpc button')
            try:
                WebDriverWait(self.driver, 300).until(EC.visibility_of_element_located((By.XPATH,'/html/body/div[3]/div[3]/div/section/div/div[1]/div[1]/div/input')))
                input_rpc = WebDriverWait(self.driver, 300).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[3]/div[3]/div/section/div/div[1]/div[1]/div/input')))
                input_rpc.send_keys(rpc_address)  # 输入rpc
            except TimeoutException:
                print('no find input_rpc button')
            try:
                WebDriverWait(self.driver, 300).until(EC.visibility_of_element_located((By.XPATH,'/html/body/div[3]/div[3]/div/section/div/div[2]/button')))
                add_rpc_url_button = WebDriverWait(self.driver, 300).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[3]/div[3]/div/section/div/div[2]/button')))
                add_rpc_url_button.click()  # 确定添加
            except TimeoutException:
                print('no find add_rpc_url_button button')
            try:
                WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH,'/html/body/div[3]/div[3]/div/section/div/div[2]/button')))
                save_add_rpc = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[3]/div[3]/div/section/div/div[2]/button')))
                save_add_rpc.click()  # 保存rpc的添加
                # print('save_add_rpc.click()')
            except TimeoutException:
                print('no find save_add_rpc button')
        # print(f'process {self.Browser.process_id} : wallet_change_rpc done ')
        return 0

    def get_activity(self):
        try:  # 点击activity
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'[data-testid="account-overview__activity-tab"]')))
            activity=WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR,'[data-testid="account-overview__activity-tab"]')))
            activity.click()
        except TimeoutException:
            print('no find activity button')
        except ElementClickInterceptedException:
            print("元素仍被遮挡，无法点击")
            pagesource = self.driver.page_source
            with open('./metamask_page_source1.html', 'w', encoding='utf-8') as file:
                file.write(pagesource)  # 写入文件
            return False
        try:  # 点击activitys_con
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'[class="mm-box mm-badge-wrapper mm-box--display-block"]')))
            activitys_con=WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR,'[class="mm-box mm-badge-wrapper mm-box--display-block"]')))
            activitys_con.click()
        except TimeoutException:
            print('no find activitys_con button')
        try:  # 点击check_on_etherscan
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[class="button btn-link"]')))
            check_on_etherscan = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[class="button btn-link"]')))
            check_on_etherscan.click()
        except TimeoutException:
            print('no find check_on_etherscan button')
        # self.Browser.switch_tab('Ethereum Transaction Hash (Txhash) Details | Etherscan')
        # 获取所有打开的标签页句柄（列表形式）
        window_handles = self.driver.window_handles
        time.sleep(5)
        # 切换到最后一个标签页（索引为 -1）
        if window_handles:  # 确保至少有一个标签页
            self.driver.switch_to.window(window_handles[-1])
            current_url = self.driver.current_url
        activity={"deposit":[{}],"withdraw":[{"hash":current_url.split("/")[-1] }]}
        return activity


    def unlock_wallet(self):
        """解锁MetaMask钱包"""
        try:
            # 输入密码并解锁
            WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, "//input[@type='password']"))
            ).send_keys(self.password)
            self.driver.find_element(By.XPATH, "//button[text()='解锁']").click()
        except Exception as e:
            raise RuntimeError("解锁MetaMask失败，请检查密码或扩展配置") from e

    def confirm_transaction(self, timeout=20):
        """确认交易弹窗"""
        # 切换到MetaMask弹窗窗口
        WebDriverWait(self.driver, timeout).until(EC.number_of_windows_to_be(2))
        self.driver.switch_to.window(self.driver.window_handles[1])

        # 确认交易
        WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(., '确认')]"))
        ).click()

        # 切换回主窗口
        self.driver.switch_to.window(self.driver.window_handles[0])





