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




class Tenderly:
    def __init__(self, Browser,account='tornadocashtest001@gmail.com', password='W19823764w!',
                 # rpc_http='http://127.0.0.1:8545'
                 rpc_http='https://virtual.mainnet.rpc.tenderly.co/691dca0c-ceae-4b90-8412-9ff6c8a7224e'
                 ):
        """
        初始化MetaMask扩展
        :param driver: WebDriver实例
        :param password: MetaMask解锁密码
        :param extension_path: MetaMask扩展本地路径（可选）
        :param user_data_dir: Chrome用户数据目录（可选，用于复用已有账户）
        """
        self.Browser = Browser
        self.password = password
        self.account=account
        self.rpc_http=rpc_http

    def initialize(self):
        pass

    def login(self,vir_net_name):
        try:#输入邮箱账户名
            WebDriverWait(self.Browser.driver, 100).until(EC.visibility_of_element_located((By.XPATH,'//*[@id="LoginPage"]/div/div[1]/div/form/div[1]/input')))
            input_account = WebDriverWait(self.Browser.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'//*[@id="LoginPage"]/div/div[1]/div/form/div[1]/input')))
            input_account.send_keys(self.account)
        except TimeoutException:
            print('no find input_account button')

        try:#输入密码
            WebDriverWait(self.Browser.driver, 100).until(EC.visibility_of_element_located((By.XPATH,'//*[@id="LoginPage"]/div/div[1]/div/form/div[2]/input')))
            input_passward = WebDriverWait(self.Browser.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'//*[@id="LoginPage"]/div/div[1]/div/form/div[2]/input')))
            input_passward.send_keys(self.password)
        except TimeoutException:
            print('no find input_passward button')

        try:#点击login
            WebDriverWait(self.Browser.driver, 100).until(EC.visibility_of_element_located((By.XPATH,'//*[@id="LoginPage"]/div/div[1]/div/form/button')))
            login_button = WebDriverWait(self.Browser.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'//*[@id="LoginPage"]/div/div[1]/div/form/button')))
            login_button.click()
        except TimeoutException:
            print('no find login_button button')
        time.sleep(10)
        try:#点击virtual testnet
            WebDriverWait(self.Browser.driver, 300).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'.AppSidebarLink__Label.MarginNone')))
            WebDriverWait(self.Browser.driver, 300).until(EC.element_to_be_clickable((By.CSS_SELECTOR,'.AppSidebarLink__Label.MarginNone')))
            virtual_testnets =self.Browser.driver.find_elements(By.CSS_SELECTOR,'.AppSidebarLink__Label.MarginNone')
            for virtual_testnet in virtual_testnets:
                if 'Virtual TestNets' in virtual_testnet.text:
                    virtual_testnet.click()
                    break
        except TimeoutException:
            print('no find virtual_testnet button')

        try:#点击test4tornado
            WebDriverWait(self.Browser.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'.he3iyn4.he3iyn5._1gnotkpro._1o4ybpu0')))
            WebDriverWait(self.Browser.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR,'.he3iyn4.he3iyn5._1gnotkpro._1o4ybpu0')))
            test4tornado=self.Browser.driver.find_elements(By.CSS_SELECTOR,'.he3iyn4.he3iyn5._1gnotkpro._1o4ybpu0')
            for vir_net in test4tornado:
                if vir_net_name in vir_net.text:
                    vir_net.click()
                    break
        except TimeoutException:
            print('no find test4tornado button')
        print(f'process {self.Browser.process_id} : login done')

    def create_testnet(self,num):
        try:#输入邮箱账户名
            WebDriverWait(self.Browser.driver, 100).until(EC.visibility_of_element_located((By.XPATH,'//*[@id="LoginPage"]/div/div[1]/div/form/div[1]/input')))
            input_account = WebDriverWait(self.Browser.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'//*[@id="LoginPage"]/div/div[1]/div/form/div[1]/input')))
            input_account.send_keys(self.account)
        except TimeoutException:
            print('no find input_account button')

        try:#输入密码
            WebDriverWait(self.Browser.driver, 100).until(EC.visibility_of_element_located((By.XPATH,'//*[@id="LoginPage"]/div/div[1]/div/form/div[2]/input')))
            input_passward = WebDriverWait(self.Browser.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'//*[@id="LoginPage"]/div/div[1]/div/form/div[2]/input')))
            input_passward.send_keys(self.password)
        except TimeoutException:
            print('no find input_passward button')

        try:#点击login
            WebDriverWait(self.Browser.driver, 100).until(EC.visibility_of_element_located((By.XPATH,'//*[@id="LoginPage"]/div/div[1]/div/form/button')))
            login_button = WebDriverWait(self.Browser.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'//*[@id="LoginPage"]/div/div[1]/div/form/button')))
            login_button.click()
        except TimeoutException:
            print('no find login_button button')
        time.sleep(10)
        try:#点击virtual testnet
            WebDriverWait(self.Browser.driver, 300).until(EC.visibility_of_element_located((By.XPATH,'//*[@id="AppContent"]/div[1]/div[2]/div[1]/div[2]/div[2]/div[2]/a/span')))
            virtual_testnet = WebDriverWait(self.Browser.driver, 300).until(EC.element_to_be_clickable((By.XPATH,'//*[@id="AppContent"]/div[1]/div[2]/div[1]/div[2]/div[2]/div[2]/a/span')))
            virtual_testnet.click()
        except TimeoutException:
            print('no find virtual_testnet button')





    def faucet(self,faucet_address,faucet_amount):
        try:#点击facut
            WebDriverWait(self.Browser.driver, 300).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'[class="AppSidebarLink__Label"]')))
            WebDriverWait(self.Browser.driver, 300).until(EC.element_to_be_clickable((By.CSS_SELECTOR,'[class="AppSidebarLink__Label"]')))
            faucet_buttons =self.Browser.driver.find_elements(By.CSS_SELECTOR,'[class="AppSidebarLink__Label"]')
            for faucet_button in faucet_buttons:
                if 'Faucet' in faucet_button.text:
                    faucet_button.click()
                    break
        except TimeoutException:
            print('no find faucet_button button')
        page_html = self.Browser.driver.page_source
        with open('page_source.html', 'w', encoding='utf-8') as file:
            file.write(page_html)
        try:#输入地址
            WebDriverWait(self.Browser.driver, 300).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'[class="_1igmlmi0 _1gnotkp9w _1gnotkp88 _1gnotkp4s _1gnotkp6g _1gnotkpqy _1gnotkpru _1gnotkplk qghaoo0 he3iyn4 he3iyn5 qghaoo4"]')))
            WebDriverWait(self.Browser.driver, 300).until(EC.element_to_be_clickable((By.CSS_SELECTOR,'[class="_1igmlmi0 _1gnotkp9w _1gnotkp88 _1gnotkp4s _1gnotkp6g _1gnotkpqy _1gnotkpru _1gnotkplk qghaoo0 he3iyn4 he3iyn5 qghaoo4"]')))
            input_addresses =self.Browser.driver.find_elements(By.CSS_SELECTOR,'[class="_1igmlmi0 _1gnotkp9w _1gnotkp88 _1gnotkp4s _1gnotkp6g _1gnotkpqy _1gnotkpru _1gnotkplk qghaoo0 he3iyn4 he3iyn5 qghaoo4"]')
            for input_address in input_addresses:
                print("input_address.get_attribute('placeholder'): ",input_address.get_attribute('placeholder'))
                if input_address.get_attribute('placeholder') and 'Paste address' ==input_address.get_attribute('placeholder'):
                    input_address.send_keys(faucet_address)
                    break
        except TimeoutException:
            print('no find input_address button')

        try:#点击token selector
            WebDriverWait(self.Browser.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'[class="he3iyn4 he3iyn5 he3iyn8 _1o4ybpu0"]')))
            token_selector = WebDriverWait(self.Browser.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR,'[class="he3iyn4 he3iyn5 he3iyn8 _1o4ybpu0"]')))
            token_selector.click()
        except TimeoutException:
            print('no find token_selector button')

        try:#点击选择Ethereum
            WebDriverWait(self.Browser.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'div._1igmlmi0._1gnotkpg._1gnotkpks._1gnotkplk._1gnotkpou')))
            WebDriverWait(self.Browser.driver, 100).until(EC.element_to_be_clickable((By.CSS_SELECTOR,'div._1igmlmi0._1gnotkpg._1gnotkpks._1gnotkplk._1gnotkpou')))
            self.Browser.driver.find_elements(By.CSS_SELECTOR,'div._1igmlmi0._1gnotkpg._1gnotkpks._1gnotkplk._1gnotkpou')[0].click()
        except TimeoutException:
            print('no find input_amount button')

        try:#代币金额
            WebDriverWait(self.Browser.driver, 300).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'[class="_1igmlmi0 _1gnotkp9w _1gnotkp88 _1gnotkp4s _1gnotkp6g _1gnotkpqy _1gnotkpru _1gnotkplk qghaoo0 he3iyn4 he3iyn5 qghaoo4"]')))
            WebDriverWait(self.Browser.driver, 300).until(EC.element_to_be_clickable((By.CSS_SELECTOR,'[class="_1igmlmi0 _1gnotkp9w _1gnotkp88 _1gnotkp4s _1gnotkp6g _1gnotkpqy _1gnotkpru _1gnotkplk qghaoo0 he3iyn4 he3iyn5 qghaoo4"]')))
            input_amounts =self.Browser.driver.find_elements(By.CSS_SELECTOR,'[class="_1igmlmi0 _1gnotkp9w _1gnotkp88 _1gnotkp4s _1gnotkp6g _1gnotkpqy _1gnotkpru _1gnotkplk qghaoo0 he3iyn4 he3iyn5 qghaoo4"]')
            for input_amount in input_amounts:
                if input_amount.get_attribute('placeholder') and 'Enter' ==input_amount.get_attribute('placeholder'):
                    input_amount.send_keys(faucet_amount)
                    break
        except TimeoutException:
            print('no find input_amount button')
        # time.sleep(1)
        try:#点击选择top up account
            WebDriverWait(self.Browser.driver, 300).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'[class="he3iyn4 he3iyn5 he3iyn9 _1o4ybpu0"]')))
            WebDriverWait(self.Browser.driver, 300).until(EC.element_to_be_clickable((By.CSS_SELECTOR,'[class="he3iyn4 he3iyn5 he3iyn9 _1o4ybpu0"]')))
            top_up_accounts =self.Browser.driver.find_elements(By.CSS_SELECTOR,'[class="he3iyn4 he3iyn5 he3iyn9 _1o4ybpu0"]')
            for top_up_account in top_up_accounts:
                if 'Top up account' ==top_up_account.text:
                    top_up_account.click()
                    break
        except TimeoutException:
            print('no find top_up_account button')

        print(f'process {self.Browser.process_id} : faucet done')




    # def create_wallet(self,mnemonic_path=None,mnemonic=True):
    #
    #     try:
    #         WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/ul/li[1]/div/input')))
    #         agree_terms = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/ul/li[1]/div/input')))
    #         agree_terms.click()#同意条款
    #     except TimeoutException:
    #         print('no find agree_terms button')
    #     try:
    #         WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/ul/li[2]/button')))
    #         create_new_wallet_button = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/ul/li[2]/button')))
    #         create_new_wallet_button.click()#创建新钱包
    #     except TimeoutException:
    #         print('no find create_new_wallet_button button')
    #     try:
    #         WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/button[2]')))
    #         agree_improve_metamask = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[2]/button[2]')))
    #         agree_improve_metamask.click()#同意改进MetaMask
    #     except TimeoutException:
    #         print('no find agree_improve_metamask button')
    #     # return True
    #     try:
    #         WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[1]/label/input')))
    #         new_password = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[1]/label/input')))
    #         new_password.send_keys(self.password)#输入密码
    #     except TimeoutException:
    #         print('no find new_password button')
    #     try:
    #         WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[2]/label/input')))
    #         confirm_new_password = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[2]/label/input')))
    #         confirm_new_password.send_keys(self.password)#确认密码
    #     except TimeoutException:
    #         print('no find confirm_new_password button')
    #     try:
    #         WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[3]/label/span[1]/input')))
    #         anderstand_inretrive = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[3]/label/span[1]/input')))
    #         anderstand_inretrive.click()#明白METAMASK不可恢复密码
    #     except TimeoutException:
    #         print('no find anderstand_inretrive button')
    #     try:
    #         WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/button')))
    #         create_new_wallet_button2 = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/button')))
    #         create_new_wallet_button2.click()#创建新钱包
    #     except TimeoutException:
    #         print('no find create_new_wallet_button2 button')
    #     if mnemonic:
    #         try:
    #             WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[3]/button[2]')))
    #             protect_my_wallet_button = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[3]/button[2]')))
    #             protect_my_wallet_button.click()#保护我的钱包
    #         except TimeoutException:
    #             print('no find protect_my_wallet_button button')
    #
    #         try:
    #             WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[6]/button')))
    #             uncover_mnemonic = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[6]/button')))
    #             uncover_mnemonic.click()  # 显示私钥助记词
    #         except TimeoutException:
    #             print('no find uncover_mnemonic button')
    #
    #         try: # 等待私钥助记词并保存
    #             WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located(
    #                 (By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[5]/div/div[1]/div[2]')))
    #             items = self.driver.find_elements(By.CSS_SELECTOR,'.recovery-phrase__chip.chip.chip--border-color-border-default.chip--background-color-undefined.chip--max-content')
    #             mnemonic_json={}
    #             # print('len of items',len(items))
    #             for mnemonic_i in range(len(items)):
    #                 # print(items[mnemonic_i].text)
    #                 mnemonic_json[f'{mnemonic_i+1}']=items[mnemonic_i].text
    #             with open(mnemonic_path, 'w') as f:
    #                 json.dump(mnemonic_json, f)
    #         except TimeoutException:
    #             print('no find uncover_mnemonic')
    #         try:
    #             WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[6]/div/button')))
    #             mnemonic_next_step = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[6]/div/button')))
    #             mnemonic_next_step.click()#下一步
    #         except TimeoutException:
    #             print('no find mnemonic_next_step button')
    #         try:#确认填写私钥助记词
    #             WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'.recovery-phrase__chip-item')))
    #             items_confirm = self.driver.find_elements(By.CSS_SELECTOR,'.recovery-phrase__chip-item')
    #             for items_element in range(len(items_confirm)):
    #                 # print('now is items: ',items_element)
    #                 items_input = items_confirm[items_element].find_elements(By.CSS_SELECTOR, '.recovery-phrase__chip--with-input.chip--with-input.chip.chip--border-color-primary-default.chip--background-color-undefined.chip--max-content')
    #                 if len(items_input)>0:
    #                     items_input[0].click()
    #                     # print(type(items_input[0]))
    #                     # # time.sleep(10)
    #                     # print(type(mnemonic_json[items_element+1]))
    #                     # print(mnemonic_json[items_element+1])
    #                     confirm_new_password = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable(
    #                         (By.XPATH, f'/html/body/div[1]/div/div[2]/div/div/div/div[4]/div/div[{items_element+1}]/div[2]/input')))
    #                     confirm_new_password.send_keys(mnemonic_json[items_element + 1])
    #                     # return 0
    #                     # items_input[0].send_keys(mnemonic_json[items_element+1])
    #                 # WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, f'/html/body/div[1]/div/div[2]/div/div/div/div[4]/div/div[{mnemonic_i+1}]/div[2]')))
    #                 # mnemonic_element = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,f'/html/body/div[1]/div/div[2]/div/div/div/div[4]/div/div[{mnemonic_i+1}]/div[2]/input')))
    #                 # mnemonic_element=self.driver.find_element(By.XPATH,f'/html/body/div[1]/div/div[2]/div/div/div/div[4]/div/div[{mnemonic_i+1}]/div[2]')
    #                 # if not mnemonic_element.text==mnemonic_json[mnemonic_i+1]:
    #                 #     mnemonic_element.send_keys(mnemonic_json[mnemonic_i+1])
    #         except TimeoutException:
    #             print('no find protect_my_wallet_button button')
    #         try:
    #             WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[5]/button')))
    #             confirm_button = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[5]/button')))
    #             confirm_button.click()#确认私钥助记词按钮
    #         except TimeoutException:
    #             print('no find confirm_button')
    #         try:
    #             WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[3]/button')))
    #             donne_button = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[3]/button')))
    #             donne_button.click()#完成按钮
    #         except TimeoutException:
    #             print('no find donne_button')
    #
    #     else:
    #         try:
    #             WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[3]/button[1]')))
    #             protect_my_wallet_button_not_now = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[3]/button[1]')))
    #             protect_my_wallet_button_not_now.click()  # 暂时不保护我的钱包
    #         except TimeoutException:
    #             print('no find protect_my_wallet_button_not_now button')
    #         try:
    #             WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[2]/div/div/section/div[1]/div/div/label/input')))
    #             undetstand_skip = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[2]/div/div/section/div[1]/div/div/label/input')))
    #             undetstand_skip.click()  #明白跳过助记词
    #         except TimeoutException:
    #             print('no find undetstand_skip button')
    #         try:
    #             WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[2]/div/div/section/div[2]/div/button[2]')))
    #             skip_mnemonic = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[2]/div/div/section/div[2]/div/button[2]')))
    #             skip_mnemonic.click()  # 跳过私钥助记词
    #         except TimeoutException:
    #             print('no find skip_mnemonic button')
    #         try:
    #             WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[3]/button')))
    #             create_done = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[3]/button')))
    #             create_done.click()  # 创建完成
    #         except TimeoutException:
    #             print('no find create_done button')
    #     try:
    #         WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/button')))
    #         next_step = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/button')))
    #         next_step.click()  # 下一步
    #     except TimeoutException:
    #         print('no find next_step button')
    #     try:
    #         WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/button')))
    #         next_step = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/button')))
    #         next_step.click()  # 下一步
    #     except TimeoutException:
    #         print('no find next_step button')

    # def create_account(self,mnemonic_path=None,mnemonic=True):
    #     try:
    #         WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH,'/html/body/div[1]/div/nav/div/div[2]/div[2]/div/a[2]/span[1]')))
    #         agree_terms = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/nav/div/div[2]/div[2]/div/a[2]/span[1]')))
    #         agree_terms.click()#同意条款
    #     except TimeoutException:
    #         print('no find agree_terms button')
    #     return 0
    #     try:
    #         WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/ul/li[2]/button')))
    #         create_new_wallet_button = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/ul/li[2]/button')))
    #         create_new_wallet_button.click()#创建新钱包
    #     except TimeoutException:
    #         print('no find create_new_wallet_button button')
    #     try:
    #         WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/button[2]')))
    #         agree_improve_metamask = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[2]/button[2]')))
    #         agree_improve_metamask.click()#同意改进MetaMask
    #     except TimeoutException:
    #         print('no find agree_improve_metamask button')
    #     # return True
    #     try:
    #         WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[1]/label/input')))
    #         new_password = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[1]/label/input')))
    #         new_password.send_keys(self.password)#输入密码
    #     except TimeoutException:
    #         print('no find new_password button')
    #     try:
    #         WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[2]/label/input')))
    #         confirm_new_password = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[2]/label/input')))
    #         confirm_new_password.send_keys(self.password)#确认密码
    #     except TimeoutException:
    #         print('no find confirm_new_password button')
    #     try:
    #         WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[3]/label/span[1]/input')))
    #         anderstand_inretrive = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/div[3]/label/span[1]/input')))
    #         anderstand_inretrive.click()#明白METAMASK不可恢复密码
    #     except TimeoutException:
    #         print('no find anderstand_inretrive button')
    #     try:
    #         WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/button')))
    #         create_new_wallet_button2 = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[2]/form/button')))
    #         create_new_wallet_button2.click()#创建新钱包
    #     except TimeoutException:
    #         print('no find create_new_wallet_button2 button')
    #     if mnemonic:
    #         try:
    #             WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[3]/button[2]')))
    #             protect_my_wallet_button = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[3]/button[2]')))
    #             protect_my_wallet_button.click()#保护我的钱包
    #         except TimeoutException:
    #             print('no find protect_my_wallet_button button')
    #
    #         try:
    #             WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[6]/button')))
    #             uncover_mnemonic = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[6]/button')))
    #             uncover_mnemonic.click()  # 显示私钥助记词
    #         except TimeoutException:
    #             print('no find uncover_mnemonic button')
    #
    #         try: # 等待私钥助记词并保存
    #             WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located(
    #                 (By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[5]/div/div[1]/div[2]')))
    #             items = self.driver.find_elements(By.CSS_SELECTOR,'.recovery-phrase__chip.chip.chip--border-color-border-default.chip--background-color-undefined.chip--max-content')
    #             mnemonic_json={}
    #             print('len of items',len(items))
    #             for mnemonic_i in range(len(items)):
    #                 print(items[mnemonic_i].text)
    #                 mnemonic_json[f'{mnemonic_i+1}']=items[mnemonic_i].text
    #             with open(mnemonic_path, 'w') as f:
    #                 json.dump(mnemonic_json, f)
    #         except TimeoutException:
    #             print('no find uncover_mnemonic')
    #         try:
    #             WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[6]/div/button')))
    #             mnemonic_next_step = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[6]/div/button')))
    #             mnemonic_next_step.click()#下一步
    #         except TimeoutException:
    #             print('no find mnemonic_next_step button')
    #         try:#确认填写私钥助记词
    #             WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'.recovery-phrase__chip-item')))
    #             items_confirm = self.driver.find_elements(By.CSS_SELECTOR,'.recovery-phrase__chip-item')
    #             for items_element in range(len(items_confirm)):
    #                 print('now is items: ',items_element)
    #                 items_input = items_confirm[items_element].find_elements(By.CSS_SELECTOR, '.recovery-phrase__chip--with-input.chip--with-input.chip.chip--border-color-primary-default.chip--background-color-undefined.chip--max-content')
    #                 if len(items_input)>0:
    #                     items_input[0].click()
    #                     # print(type(items_input[0]))
    #                     # # time.sleep(10)
    #                     # print(type(mnemonic_json[items_element+1]))
    #                     # print(mnemonic_json[items_element+1])
    #                     confirm_new_password = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable(
    #                         (By.XPATH, f'/html/body/div[1]/div/div[2]/div/div/div/div[4]/div/div[{items_element+1}]/div[2]/input')))
    #                     confirm_new_password.send_keys(mnemonic_json[items_element + 1])
    #                     # return 0
    #                     # items_input[0].send_keys(mnemonic_json[items_element+1])
    #                 # WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, f'/html/body/div[1]/div/div[2]/div/div/div/div[4]/div/div[{mnemonic_i+1}]/div[2]')))
    #                 # mnemonic_element = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,f'/html/body/div[1]/div/div[2]/div/div/div/div[4]/div/div[{mnemonic_i+1}]/div[2]/input')))
    #                 # mnemonic_element=self.driver.find_element(By.XPATH,f'/html/body/div[1]/div/div[2]/div/div/div/div[4]/div/div[{mnemonic_i+1}]/div[2]')
    #                 # if not mnemonic_element.text==mnemonic_json[mnemonic_i+1]:
    #                 #     mnemonic_element.send_keys(mnemonic_json[mnemonic_i+1])
    #         except TimeoutException:
    #             print('no find protect_my_wallet_button button')
    #         try:
    #             WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[5]/button')))
    #             confirm_button = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[5]/button')))
    #             confirm_button.click()#确认私钥助记词按钮
    #         except TimeoutException:
    #             print('no find confirm_button')
    #         try:
    #             WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[3]/button')))
    #             donne_button = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[2]/div/div/div/div[3]/button')))
    #             donne_button.click()#完成按钮
    #         except TimeoutException:
    #             print('no find donne_button')
    #
    #     else:
    #         try:
    #             WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[3]/button[1]')))
    #             protect_my_wallet_button_not_now = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[3]/button[1]')))
    #             protect_my_wallet_button_not_now.click()  # 暂时不保护我的钱包
    #         except TimeoutException:
    #             print('no find protect_my_wallet_button_not_now button')
    #         try:
    #             WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[2]/div/div/section/div[1]/div/div/label/input')))
    #             undetstand_skip = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[2]/div/div/section/div[1]/div/div/label/input')))
    #             undetstand_skip.click()  #明白跳过助记词
    #         except TimeoutException:
    #             print('no find undetstand_skip button')
    #         try:
    #             WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[2]/div/div/section/div[2]/div/button[2]')))
    #             skip_mnemonic = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[2]/div/div/section/div[2]/div/button[2]')))
    #             skip_mnemonic.click()  # 跳过私钥助记词
    #         except TimeoutException:
    #             print('no find skip_mnemonic button')
    #         try:
    #             WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[3]/button')))
    #             create_done = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[3]/button')))
    #             create_done.click()  # 创建完成
    #         except TimeoutException:
    #             print('no find create_done button')
    #     try:
    #         WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/button')))
    #         next_step = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/button')))
    #         next_step.click()  # 下一步
    #     except TimeoutException:
    #         print('no find next_step button')
    #     try:
    #         WebDriverWait(self.driver, 100).until(EC.visibility_of_element_located((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/button')))
    #         next_step = WebDriverWait(self.driver, 100).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div/div[2]/div/div/div/div[2]/button')))
    #         next_step.click()  # 下一步
    #     except TimeoutException:
    #         print('no find next_step button')






