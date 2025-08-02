import re
import json
from selenium.webdriver.chrome.service import Service
# import pyautogui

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
from web3 import Web3, HTTPProvider



class TornadoCash:
    def __init__(self, Browser,URL,title, METAMASK,Hardhat,process_id):
        """
        初始化TornadoCash操作类
        :param driver: WebDriver实例
        :param base_url: TornadoCash网页地址
        """
        self.Browser = Browser
        self.driver = Browser.driver
        self.title=title
        self.url=URL
        self.metamask=METAMASK
        self.Hardhat = Hardhat
        self.ProofSavePath=''
        self.process_id=process_id
        self.typemap={"ETH":'.dropdown-item.is-active',
                 "DAI":'//*[@id="46-content"]/fieldset/div[1]/div/div[3]/div/a[2]',
                 "cDAI":'//*[@id="46-content"]/fieldset/div[1]/div/div[3]/div/a[3]',
                 "UADC":'//*[@id="46-content"]/fieldset/div[1]/div/div[3]/div/a[4]',
                 "USDT":'//*[@id="46-content"]/fieldset/div[1]/div/div[3]/div/a[5]',
                 "WBDC":'//*[@id="46-content"]/fieldset/div[1]/div/div[3]/div/a[6]'}
        self.amountmap={'0.1':0,
                   '1':1,
                   '10':2,
                   '100':3}

    def initialize(self):
        try:
            self.Browser.switch_tab(self.title)
            WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div/div/div/div[2]/article/button')))
            NewVersion = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div/div/div[2]/article/button')))
            NewVersion.click()# 删除提示
        except TimeoutException:
            print('no find delete new version note')

    def ClickMainPage(self):
        try:
            WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, '//*[@id="__layout"]/div/nav/div/div[1]/a[1]/svg/path')))
            MainPage = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="__layout"]/div/nav/div/div[1]/a[1]/svg/path')))
            MainPage.click()
        except TimeoutException:
            print('no find MainPage button')

    def connect(self,pid=999):
        # print(f'[pid {pid}] conncet done pos1')
        try:
            WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'mm-box.loading-overlay')))
            try:WebDriverWait(self.driver, 10).until(EC.invisibility_of_element_located((By.CSS_SELECTOR, 'mm-box.loading-overlay')))
            except TimeoutException: raise TimeoutError(f'[pid {pid}]:connect pos1 loading-overlay not disappear')
        except TimeoutException:
            # print(f'[pid {pid}] no find connect pos1 loading-overlay')
            pass
       
        # 点击METAMASKbutton之前先将当前窗口句柄记录下来
        # self.Browser.handles_log=self.Browser.driver.window_handles
        # print('self.Browser.handles_log:  ', self.Browser.driver.window_handles)
        # for i in self.Browser.driver.window_handles:
        #     self.Browser.driver.switch_to.window(i)
        #     print(self.Browser.driver.title)
        # self.Browser.switch_tab(self.title)# 切换回TornadoCash标签页
        # return 0
        try:# 点击设置键
            WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div/div/div/nav/div/div[2]/div[2]/div/div/button[2]/span[1]/i')))
            SettingButton = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div/div/nav/div/div[2]/div[2]/div/div/button[2]/span[1]/i')))
            SettingButton.click()
        except TimeoutException:
            raise TimeoutError('no find setting button')
        # print(f'[pid {pid}] conncet done pos2')
        # tornadocash_gagehtml=self.Browser.driver.page_source
        # with open('./data/download/tornadocash_pagehtml.html', 'w', encoding='utf-8') as file:
        #     file.write(tornadocash_gagehtml)

        # try:
        #     WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, '//*[@id="__layout"]/div/nav/div/div[1]/a[1]/svg')))
        #     MainPage = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="__layout"]/div/nav/div/div[1]/a[1]/svg')))
        #     MainPage.click()
        # except TimeoutException:
        #     print('no find MainPage button')
        # return 0

        # 点击METAMASKbutton之前先将当前窗口句柄记录下来
        self.Browser.handles_log=self.Browser.driver.window_handles

        try:# 点击连接web3键
            WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div/div/div/section/div/div/div[1]/div/div[2]/div[1]/button/span')))
            ConnectWeb3 = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div/div/section/div/div/div[1]/div/div[2]/div[1]/button/span')))
            ConnectWeb3.click()
        except TimeoutException:
            raise TimeoutError('no find connect web3 button')
        # print(f'[pid {pid}] conncet done pos3')
        try:# 点击METAMASKbutton
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[2]/div[2]/div/div[2]/div/button[3]')))
            METAMASKbutton = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[2]/div[2]/div/div[2]/div/button[3]')))
            METAMASKbutton.click()
        except TimeoutException:
            raise TimeoutError('no find METAMASK button')
        # print(f'[pid {pid}] conncet done pos4')
        # 使用 WebDriverWait 等待窗口句柄数量增加
        try:
            WebDriverWait(self.Browser.driver, 10).until(self.Browser.window_count_increased)
        except TimeoutException:
            raise TimeoutError('no find window_count_increased')
        
        # print(f'[pid {pid}] conncet done pos5')
        # print('self.Browser.handles_log:  ', self.Browser.driver.window_handles)
        # for i in self.Browser.driver.window_handles:
        #     self.Browser.driver.switch_to.window(i)
        #     print(self.Browser.driver.title)
        
        # # 使用 WebDriverWait 等待窗口句柄数量增加
        # try:
        #     WebDriverWait(self.Browser.driver, 10).until(self.Browser.window_count_increased)
        # except TimeoutException:
        #     print('no find window_count_increased')
        
        self.Browser.driver.switch_to.window(self.Browser.driver.window_handles[-1])
        # print(f'[pid {pid}] window title :  {self.Browser.driver.title}')
        # print(f'[pid {pid}] conncet done pos6')
        
        try:
            WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'mm-box.loading-overlay')))
            print(f'[pid {pid}] have find loading-overlay')
            try:WebDriverWait(self.driver, 10).until(EC.invisibility_of_element_located((By.CSS_SELECTOR, 'mm-box.loading-overlay')))
            except TimeoutException: raise TimeoutError(f'[pid {pid}]:connect pos2 loading-overlay not disappear')
        except TimeoutException:
            # print('no find connect pos2 loading-overlay')
            pass
       
        
        # 输出当前标签页的title
        # print('title of prisent: ',self.Browser.driver.title)
        # time.sleep(9999)
        # try:# 点击METAMASK连接按钮
        #     WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="confirm-btn"]')))
        #     METAMASK_connet_confirm = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-testid="confirm-btn"]')))
        #     METAMASK_connet_confirm.click()
        # except TimeoutException:
        #     print('no find METAMASK_connet_confirm button')
        #
        try:# 点击METAMASK连接按钮
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="confirm-btn"]')))
            METAMASK_connet_confirm = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-testid="confirm-btn"]')))
            METAMASK_connet_confirm.click()
        except TimeoutException:
            raise TimeoutError('no find METAMASK_connet_confirm button')
        # print(f'[pid {pid}] conncet done pos7')
        # # 使用强制JavaScript点击确认按钮
        # script = """
        #     const button = document.querySelector('[data-testid="confirm-btn"]');
        #     if (button) {button.click();}
        #     else {throw new Error("未找到确认按钮");}"""
        # self.driver.execute_cdp_cmd("Runtime.evaluate", {"expression": script})
        time.sleep(3)
        self.Browser.switch_tab(self.title)# 切换回TornadoCash标签页
        self.Browser.open_url(self.url,new_tab=False)# 打开TornadoCash主页
        # print(f'[pid {pid}] conncet done pos8')
        # print(f'process {self.Browser.process_id} : connect done')
        # time.sleep(10)

    def logout(self):
        try:
            SettingButton = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="__layout"]/div/nav/div/div[2]/div[2]/div/div/button[2]/span[2]')))
            SettingButton.click()
        except TimeoutException:
            print('no find SettingButton')
        try:
            LogoutButton = WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="__layout"]/div/section/div/div/div[1]/div/div[2]/div[1]/button/span')))
            LogoutButton.click()
        except TimeoutException:
            print('no find LogoutButton')

    def change_rpc(self,rpc_address):
        """执行存款操作"""
        try:# 点击设置键
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div/div/div/nav/div/div[2]/div[2]/div/div/button[2]/span[1]/i')))
            SettingButton = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div/div/nav/div/div[2]/div[2]/div/div/button[2]/span[1]/i')))
            SettingButton.click()
        except TimeoutException:
            raise TimeoutError('no find setting button')

        try:# 点击更改rpc键
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '//*[@id="__layout"]/div/section/div/div/div[1]/div/div[2]/div[2]/button/span')))
            ChangeRPCButton = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="__layout"]/div/section/div/div/div[1]/div/div[2]/div[2]/button/span')))
            ChangeRPCButton.click()
        except TimeoutException:
            raise TimeoutError('no find ChangeRPCButton button')

        try:# 点击节点地址选择键
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[2]/div[2]/div/div[1]/div/div/div[1]/div')))
            RPCSelector = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[2]/div[2]/div/div[1]/div/div/div[1]/div')))
            RPCSelector.click()
        except TimeoutException:
            raise TimeoutError('no find RPCSelector button')

        try:# 点击自定义
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[2]/div[2]/div/div[1]/div/div/div[3]/div/a[4]')))
            CustomizedTerm = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[2]/div[2]/div/div[1]/div/div/div[3]/div/a[4]')))
            CustomizedTerm.click()
        except TimeoutException:
            raise TimeoutError('no find CustomizedTerm button')

        try:# 输入rpc地址
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[2]/div[2]/div/div[1]/div[2]/div/input')))
            InputRPCAddress = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[2]/div[2]/div/div[1]/div[2]/div/input')))
            InputRPCAddress.send_keys(rpc_address)
        except TimeoutException:
            raise TimeoutError('no find InputRPCAddress button')
        time.sleep(5)
        try:# 点击保存更改按钮
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[2]/div[2]/div/div[2]/button[2]/span')))
            ChangeRPCSave = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[2]/div[2]/div/div[2]/button[2]/span')))
            ChangeRPCSave.click()
        except TimeoutException:
            raise TimeoutError('no find ChangeRPCSave button')

        self.Browser.open_url(self.url,new_tab=False)# 打开TornadoCash主页
        # time.sleep(10)
        try:  # 等待加载完成
            WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.sk-child')))
            try:WebDriverWait(self.driver, 1000).until(EC.invisibility_of_element_located((By.CSS_SELECTOR, '.sk-child')))
            except TimeoutException:raise TimeoutError(f'{self.Browser.process_id}: loading-background not disappear')
        except TimeoutException:
            # print('no find loading-background button')
            pass
        # print(f'process {self.Browser.process_id} : change_rpc done')


    def deposit(self, token_type, amount,account_num):
        """执行存款操作"""

        if token_type not in self.typemap:
            print("无效的代币类型")
            raise ValueError("无效的代币类型")
        if amount not in self.amountmap:
            print("无效的代币数量")
            raise ValueError("无效的代币数量")
        try:  # 等待加载完成
            WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[class="loading-background"]')))
            try:WebDriverWait(self.driver, 300).until(EC.invisibility_of_element_located((By.CSS_SELECTOR, '[class="loading-background"]')))
            except TimeoutException:
                raise TimeoutError(f'{self.Browser.process_id}: loading-background not disappear')
        except TimeoutException:
            # print('no find loading-background')
            pass
        try:  # 页面刷新等待加载完成
            WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[class="sk-circle"]')))
            try:WebDriverWait(self.driver, 300).until(EC.invisibility_of_element_located((By.CSS_SELECTOR, '[class="sk-circle"]')))
            except TimeoutException:raise TimeoutError(f'{self.Browser.process_id}: page reopen load not disappear')
        except TimeoutException:
            # print('no find page reopen load')
            pass
        try:  # 等待加载完成
            WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[class="loading-container"]')))
            try:WebDriverWait(self.driver, 300).until(EC.invisibility_of_element_located((By.CSS_SELECTOR, '[class="loading-container"]')))
            except TimeoutException:raise TimeoutError(f'{self.Browser.process_id}: loading-container not disappear')
        except TimeoutException:
            # print('no find loading-container')
            pass

        try:# 点击存款业务按钮
            WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.button_tab_deposit.is-active')))
            DepositblockButton = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '.button_tab_deposit.is-active')))
            DepositblockButton.click()
        except TimeoutException:
            raise TimeoutError('no find DepositblockButton')
        #print('find DepositblockButton')
        try:# 点击代币类型选择按钮
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'div.input')))
            TokentypeSelector = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'div.input')))
            self.Browser.driver.find_elements(By.CSS_SELECTOR, 'div.input')[0].click()
        except TimeoutException:
            raise TimeoutError('no find TokentypeSelector button')
        #print(' find TokentypeSelector button')
        try:# 选择代币类型
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, self.typemap[token_type])))
            TokenTypeButton = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, self.typemap[token_type])))
            self.Browser.driver.find_elements(By.CSS_SELECTOR, self.typemap[token_type])[0].click()
        except TimeoutException:
            raise TimeoutError('no find TokenTypeButton')
        #print(' find TokenTypeButton')
        time.sleep(1)
        try:#选择代币数量
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.step-marker')))
            TokenAmountBotton = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '.step-marker')))
            self.Browser.driver.find_elements(By.CSS_SELECTOR, '.step-marker')[self.amountmap[amount]].click()
        except TimeoutException:
            raise TimeoutError('no find TokenAmountBotton button')
        #print(' find TokenAmountBotton button')
        try:#点击存款按钮
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-test="button_deposit"]')))
            DepositButton = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-test="button_deposit"]')))
            DepositButton.click()
        except TimeoutException:
            raise TimeoutError('no find DepositButton')
        #print(' find DepositButton')
        try:#存款提示框
            Deposit_reminder=WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[class="box-modal-header is-spaced"]')))
            #print('Deposit_reminder.text',Deposit_reminder.text)
            if Deposit_reminder.text=='raise TimeoutError':
                print(f'process {self.process_id} Insufficient balance')
                balance=self.Hardhat.get_balance([self.metamask.wallet["account"][account_num]["address"]])[0]
                print(f'process {self.process_id} balance {self.Hardhat.web3.from_wei(balance, "ether")}')
                print(f'process {self.process_id} deposit amount {amount}')
                raise TimeoutError('Insufficient balance')
        except TimeoutException:
            # print('no find Deposit_reminder')
            pass
        #print(' find Deposit_reminder')
        try:#获取存款凭证
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[2]/div[2]/div/div[2]')))
            Depositproof = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[2]/div[2]/div/div[2]')))
            Depositproof=Depositproof.text
        except TimeoutException:
            raise TimeoutError('no find DepositButton')
        #print(' find DepositButton')
        try:#点击我已备份了凭证
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[2]/div[2]/div/label/span[1]')))
            already_backup = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[2]/div[2]/div/label/span[1]')))
            already_backup.click()
        except TimeoutException:
            raise TimeoutError('no find already_backup button')
        #print(' find already_backup button')
        # 点击发送存款之前先将当前窗口句柄记录下来
        self.Browser.handles_log=self.Browser.driver.window_handles
        try:#点击存款按钮
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-test="send_deposit_button"]')))
            send_deposit_button = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-test="send_deposit_button"]')))
            send_deposit_button.click()
        except TimeoutException:
            raise TimeoutError('no find send_deposit_button')
        #print(' find send_deposit_button')

        # 使用 WebDriverWait 等待窗口句柄数量增加
        try:
            WebDriverWait(self.Browser.driver, 500).until(self.Browser.window_count_increased)
        except TimeoutException:
            raise TimeoutError('no find window_count_increased')
        #print(' find window_count_increased')

        self.Browser.driver.switch_to.window(self.Browser.driver.window_handles[-1])
        # time.sleep(9999999)

        try:#点击edit-gas-fee
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="edit-gas-fee-icon"]')))
            edit_gas_fee = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-testid="edit-gas-fee-icon"]')))
            edit_gas_fee.click()
        except TimeoutException:
            raise TimeoutError('no find edit_gas_fee')

        try:#点击gas_fee_item_medium
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="edit-gas-fee-item-medium"]')))
            gas_fee_item_medium = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-testid="edit-gas-fee-item-medium"]')))
            gas_fee_item_medium.click()
        except TimeoutException:
            raise TimeoutError('no find gas_fee_item_medium')


        time.sleep(5)
        try:#点击存款确认按钮
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'[data-testid="confirm-footer-button"]')))
            send_deposit_confirm_button = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-testid="confirm-footer-button"]')))
            send_deposit_confirm_button.click()
        except TimeoutException:
            raise TimeoutError('no find send_deposit_confirm_button')

        #切换回TornadoCash标签页
        self.Browser.switch_tab(self.title)
        time.sleep(10)
        try:#获取交易哈希
            txhash_button = WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-test="txhash_text"]')))
            tx_hash=txhash_button.text.strip()
        except TimeoutException:
            raise TimeoutError('no find send_deposit_confirm_button')
        #print(' find send_deposit_confirm_button')
        #在规定的时间内不断检查 HH.get_transaction 的返回结果，若超时仍然为0则提示失败并return 0
        def wait_event_complete(timeout):
            for i in range(timeout):
                time.sleep(1)
                transction_dic=self.Hardhat.get_transaction(tx_hash)
                if transction_dic!=0:
                    return 1
            return 0
        if wait_event_complete(100)==0:
            raise TimeoutError('deposit failed')

        # 获取交易信息
        transction_dic=self.Hardhat.get_transaction(tx_hash)
        #保存交易信息
        self.metamask.wallet['account'][account_num]['activity']['deposit'].append(
            {'proof':Depositproof,
             'value':transction_dic['value'],
             'hash':transction_dic['hash'] ,
             'from':transction_dic['from'],
             'to':transction_dic['to'],
             'gas':transction_dic['gas'],
             'gasPrice':transction_dic['gasPrice'] ,
             'maxFeePerGas':transction_dic['maxFeePerGas'] ,
             'maxPriorityFeePerGas':transction_dic['maxPriorityFeePerGas'] ,
             'baseFeePerGas':transction_dic['baseFeePerGas'],
             'nonce':transction_dic['nonce'] ,
             'input':transction_dic['input'] ,
             'timestamp':transction_dic['timestamp'],
             'blockNumber':transction_dic['blockNumber'],
             'token_type':token_type,
             'balance_before_deposit':self.metamask.wallet['account'][account_num]['balance'],
             'withdrawed':False}
        )
        self.metamask.save_wallet()
        # print(f'[wallet {self.Browser.process_id}] : deposit done')


    def proof_check(self,proof):

        try:  # 等待加载完成
            WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[class="loading-background"]')))
            try:WebDriverWait(self.driver, 300).until(EC.invisibility_of_element_located((By.CSS_SELECTOR, '[class="loading-background"]')))
            except TimeoutException:raise TimeoutError(f'{self.Browser.process_id}: loading-background not disappear')
        except TimeoutException:
            # print('no find loading-background button')
            pass

        try:#点击提款业务block
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.button_tab_withdraw')))
            WithdrawBlock = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '.button_tab_withdraw')))
            WithdrawBlock.click()
        except TimeoutException:
            raise TimeoutError('no find WithdrawBlock button')

        try:#清空后输入凭证
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-test="enter_note_field"]')))
            WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-test="enter_note_field"]')))
            InputProof_button=self.Browser.driver.find_elements(By.CSS_SELECTOR, '[data-test="enter_note_field"]')[0]
            InputProof_button.clear()
            InputProof_button.send_keys(proof)
        except TimeoutException:
            raise TimeoutError('no find InputProof_button button')
        wait_start=time.time()
        try:  # 等待加载完成
            WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[class="loading-container"]')))
            # print('wait fetching past event loading-container')
            try:WebDriverWait(self.driver, 1000).until(EC.invisibility_of_element_located((By.CSS_SELECTOR, '[class="loading-container"]')))
            except TimeoutException:raise TimeoutError(f'{self.Browser.process_id}: wait fetching not disappear')
        except TimeoutException:
            # print('no find loading-container button')
            pass
        # print('wait fetching past event time: ',time.time()-wait_start)

        
        time.sleep(3)
        try:#查看有无凭证错误提示
            text_warning=WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[class="has-text-warning"]')))
            # WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[class="has-text-warning"]')))
            if ('错误' in text_warning.text or 'error' in text_warning.text):
                # print(f'wallet{self.Browser.process_id} text_warning.text: {text_warning.text}')
                # with open(f'./data/download/tornadocash_pagehtml_{self.Browser.process_id}.html', 'w', encoding='utf-8') as file:
                #     file.write(self.Browser.driver.page_source) 
                return 0
            else:return 1
        except TimeoutException:
            print('no find text_warning button')
            pass


    def withdraw(self, account_name_recipient,account_name_sender,account_name_deposit,proof_deposit_num):
        """执行取款操作"""
        deposit_dic=self.metamask.wallet['account'][account_name_deposit]['activity']['deposit'][proof_deposit_num]
        address=self.metamask.wallet['account'][account_name_recipient]['address']
        proof=deposit_dic['proof']
        if self.proof_check(proof)==0 :
            raise TimeoutError('proof is error')
            # time.sleep(9999)

        # try:#点击提款业务block
        #     WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.button_tab_withdraw')))
        # try:#点击提款业务block
        #     WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.button_tab_withdraw')))
        #     WithdrawBlock = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '.button_tab_withdraw')))
        #     WithdrawBlock.click()
        # except TimeoutException:
        #     print('no find WithdrawBlock button')

        # try:#清空后输入凭证
        #     WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-test="enter_note_field"]')))
        #     WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-test="enter_note_field"]')))
        #     InputProof_button=self.Browser.driver.find_elements(By.CSS_SELECTOR, '[data-test="enter_note_field"]')[0]
        #     InputProof_button.clear()
        #     InputProof_button.send_keys(proof_path)
        # except TimeoutException:
        #     print('no find InputProof_button button')
        #
        # try:  # 等待加载完成
        #     WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[class="loading-container"]')))
        #     try:
        #         WebDriverWait(self.driver, 300).until(EC.invisibility_of_element_located((By.CSS_SELECTOR, '[class="loading-container"]')))
        #     except TimeoutException:
        #         print(f'{self.Browser.process_id}: loading-container not disappear')
        # except TimeoutException:
        #     print('no find loading-container button')
        # # return 0
        # time.sleep(5)
        try:  # 点击提款设置
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[class="tooltip-trigger"]')))
            WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[class="tooltip-trigger"]')))
            find_elements_setting=self.Browser.driver.find_elements(By.CSS_SELECTOR, '[class="tooltip-trigger"]')
            # print('find_elements_setting: ',len(find_elements_setting))
            for setting_i in range(len(find_elements_setting)):
                if setting_i==5:
                    find_elements_setting[setting_i].click()
                    # print(find_elements_setting[setting_i].get_attribute('outerHTML'))
                    break
        except TimeoutException:
            raise TimeoutError('no find Withdraw_setting button')
        try:#点击提款设置中的钱包
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[class="withdrawal_settings_wallet_tab"]')))
            Withdraw_set_wallet=WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[class="withdrawal_settings_wallet_tab"]')))
            Withdraw_set_wallet.click()
        except TimeoutException:
            raise TimeoutError('no find Withdraw_set_wallet button')
        time.sleep(2)
        try:#点击提款设置中的钱包保存按钮
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '//*[@id="wallet-content"]/div/button[2]/span')))
            Withdraw_set_wallet_save = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="wallet-content"]/div/button[2]/span')))
            Withdraw_set_wallet_save.click()
        except TimeoutException:
            raise TimeoutError('no find Withdraw_set_wallet_save button')
        time.sleep(2)
        try:  # 清空后输入取款地址
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-test="recipient_address_field"]')))
            WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-test="recipient_address_field"]')))
            Input_address=self.Browser.driver.find_elements(By.CSS_SELECTOR, '[data-test="recipient_address_field"]')[0]
            Input_address.clear()
            Input_address.send_keys(address)
        except TimeoutException:
            raise TimeoutError('no find Input_address button')
        try:#点击提款
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-test="button_start_withdraw"]')))
            Withdraw_botton = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-test="button_start_withdraw"]')))
            Withdraw_botton.click()
        except TimeoutException:
            raise TimeoutError('no find Withdraw_botton button')
        # time.sleep(15)
        try:  # 等待生成证明加载消失
            proof_making = WebDriverWait(self.driver, 100,poll_frequency=0.1).until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, '[class="loading-container"]')))
            # 判断标签中的文本是否包含‘生成证明’
            # print(proof_making.text)
            if ('生成证明' in proof_making.text) or ('Generating proof' in proof_making.text):
                # print('等待生成证明加载消失中...')
                try:
                    WebDriverWait(self.driver, 300).until(
                        EC.element_to_be_clickable((By.CSS_SELECTOR, '[class="loading-container"]')))
                except TimeoutException:raise TimeoutError(f'{self.Browser.process_id}: proof_making not disappear')
        except TimeoutException:
            # print('no find proof_making ')
            pass


        # 点击发送之前先将当前窗口句柄记录下来
        self.Browser.handles_log=self.Browser.driver.window_handles
        try:#点击提款确认按钮
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-test="withdrawal_confirm_button"]')))
            Withdraw_confirm_botton = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-test="withdrawal_confirm_button"]')))
            Withdraw_confirm_botton.click()
        except TimeoutException:
            raise TimeoutError('no find Withdraw_confirm_botton button')

        # 使用 WebDriverWait 等待窗口句柄数量增加
        try:
            WebDriverWait(self.Browser.driver, 500).until(self.Browser.window_count_increased)
        except TimeoutException:
            raise TimeoutError('no find window_count_increased')
        # time.sleep(10)

        self.Browser.driver.switch_to.window(self.Browser.driver.window_handles[-1])
        # 输出当前标签页的title
        # print('title of prisent: ',self.Browser.driver.title)


        try:#点击edit-gas-fee
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="edit-gas-fee-icon"]')))
            edit_gas_fee = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-testid="edit-gas-fee-icon"]')))
            edit_gas_fee.click()
        except TimeoutException:
            raise TimeoutError('no find edit_gas_fee')

        try:#点击gas_fee_item_medium
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="edit-gas-fee-item-medium"]')))
            gas_fee_item_medium = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-testid="edit-gas-fee-item-medium"]')))
            gas_fee_item_medium.click()
        except TimeoutException:
            raise TimeoutError('no find gas_fee_item_medium')
        time.sleep(3)
        try:#METAMASK中点击提款确认按钮
            WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="confirm-footer-button"]')))
            METAMASK_Withdraw_confirm_botton = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR,'[data-testid="confirm-footer-button"]')))
            METAMASK_Withdraw_confirm_botton.click()
        except TimeoutException:
            raise TimeoutError('no find METAMASK_Withdraw_confirm_botton button')

        # # 使用强制JavaScript点击确认按钮
        # script = """
        #     const button = document.querySelector('[data-testid="confirm-footer-button"]');
        #     if (button) {button.click();}
        #     else {throw new Error("未找到确认按钮");}"""
        # self.driver.execute_cdp_cmd("Runtime.evaluate", {"expression": script})


        self.Browser.switch_tab('MetaMask')
        time.sleep(10)

        tx_hash=self.metamask.get_activity()['withdraw'][0]["hash"]

        def wait_event_complete(timeout):
            for i in range(timeout):
                time.sleep(1)
                transction_dic=self.Hardhat.get_transaction(tx_hash)
                if transction_dic!=0:
                    return 1
            return 0
        if wait_event_complete(100)==0:
            raise TimeoutError('withwraw failed')

        # 获取交易信息
        transction_dic=self.Hardhat.get_transaction(tx_hash)
        # print(f'process {self.Browser.process_id} : withdraw done')
        self.metamask.wallet['account'][account_name_sender]['activity']['withdraw'].append(
            {'proof':proof,
             # 'amount':amount,
             # 'token_type':token_type,
             'balance':self.metamask.wallet['account'][account_name_sender]['balance'],
             'value': transction_dic['value'],
             'hash': transction_dic['hash'],
             'from': transction_dic['from'],
             'to': transction_dic['to'],
             'recipient': address,
             'gas': transction_dic['gas'],
             'gasPrice': transction_dic['gasPrice'],
             'maxFeePerGas':transction_dic['maxFeePerGas'] ,
             'maxPriorityFeePerGas':transction_dic['maxPriorityFeePerGas'] ,
             'baseFeePerGas':transction_dic['baseFeePerGas'],
             'nonce': transction_dic['nonce'],
             'input': transction_dic['input'],
             'timestamp': transction_dic['timestamp'],
             'blockNumber': transction_dic['blockNumber'],
             'token_type': deposit_dic['token_type'],
             'balance_before_withdraw': self.metamask.wallet['account'][account_name_sender]['balance']
        }
        )
        self.metamask.wallet['account'][account_name_deposit]['activity']['deposit'][proof_deposit_num]['withdrawed']=True
        self.metamask.save_wallet()
        # print(f'[process {self.Browser.process_id}] : withdraw done')
        # self.Browser.open_url(self.url,new_tab=False)# 打开TornadoCash主页


