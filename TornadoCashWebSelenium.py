import re
import json
from selenium.webdriver.chrome.service import Service
import time
import os
from myclass.classBrowser import Browser
from myclass.classMetaMask import MetaMask
from myclass.classTenderly import Tenderly
from myclass.classTornadoCash import TornadoCash
from myclass.classHardhat import Hardhat
import multiprocessing
from pyvirtualdisplay import Display

def get_all_files_os(path):
    files = []
    # 遍历路径下的所有条目
    for entry in os.listdir(path):
        # 拼接完整路径
        full_path = os.path.join(path, entry)
        # 判断是否为文件
        if os.path.isfile(full_path):
            files.append(full_path)
    return files

def tornadocash_deposit(wallet_save_path,process_id,account_num):
    display = Display(visible=0, size=(1920, 1080))
    display.start()
    print(f'process {process_id} :begin')
    ChromeBrowser = Browser(linuxsys=True,process_id=process_id)
    # ChromeBrowserTornadoCash = Browser(user_data_dir=None)
    # ChromeBrowserTenderly = Browser(metamask_extension=None)

    ChromeBrowser.open_url('chrome-extension://nkbihfbeogaeaoehlefnkodbefgpgknn/home.html')
    print(ChromeBrowser.driver.title)
    ChromeBrowser.open_url('https://ipfs.io/ipfs/bafybeib4rg5gx7plrvzasrrqa3tcb3tnzm2goxhteaxsbem6hjpzsgihbu/')
    print(ChromeBrowser.driver.title)
    print(f'process {process_id} :open done')

    # tenderly = Tenderly(ChromeBrowser,account='tornadocashtest001@gmail.com',password='W19823764w!')
    HH=Hardhat(rpc_url = "http://127.0.0.1:8545")
    metamask = MetaMask(ChromeBrowser,Hardhat=HH, wallet_path=wallet_save_path)
    TCweb=TornadoCash(ChromeBrowser,
                      URL='https://ipfs.io/ipfs/bafybeib4rg5gx7plrvzasrrqa3tcb3tnzm2goxhteaxsbem6hjpzsgihbu/',
                      title='Tornado.cash',
                      METAMASK=metamask,
                      Hardhat=HH,
                      process_id=process_id)
    print(f'process {process_id} :class done')

    ChromeBrowser.switch_tab('MetaMask')
    #metamask.create_wallet(mnemonic=True)
    # time.sleep(9999)
    #metamask.create_wallet_account(account_num=2)
    # time.sleep(9999)
    metamask.login_wallet(new_password='W19823764w!', wallet_path=wallet_save_path)
    metamask.switch_account(account_num)
    # time.sleep(99999)
    metamask.change_rpc(rpc_address=ChromeBrowser.rpc_http)
    # metamask.load_wallet(load_wallet_path=wallet_save_path)
    print(f'process {process_id} :metamask.wallet done')
    #
    recipients1=[json.load(open(wallet_save_path, 'r'))['account'][account_num]['address']]
    print(f'address:{recipients1}  balance:',HH.get_balance(recipients1)[0])
    recipients2=[recipients1[0],'0x47CE0C6eD5B0Ce3d3A51fdb1C52DC66a7c3c2936']
    print(recipients1)
    HH.faucet(recipients=recipients1)
    print(f'address:{recipients1}  balance:',HH.get_balance(recipients1)[0])
    #HH.get_balance(recipients2)
    metamask.save_wallet()
    print(f'process {process_id} :Hardhat done')
    # time.sleep(99999)

    ChromeBrowser.switch_tab('Tornado.cash')
    TCweb.initialize()
    TCweb.connect()
    # time.sleep(9999)
    TCweb.change_rpc(rpc_address=ChromeBrowser.rpc_http)
    print(f'process {process_id} :change_rpc done')
    # proof_save_path='data/tx/deposit/'+str(int(time.time()))+'_'+'wallet2'+'0xfD7813eb692be2516861377E211DDc73D08D043F'+'_'+'10ETH'+'_'+'.txt'
    # proof_save_path=r'.\data\tx\deposit\1744968315_wallet20xfD7813eb692be2516861377E211DDc73D08D043F_10ETH_.txt'
    # time.sleep(999999)
    # for i in range(1):
    TCweb.deposit(token_type='ETH', amount='1',account_num=account_num)
    # print(metamask.wallet['account']['Account 2']['address'])
    # proof_list=get_all_files_os('data/tx/deposit2/')
    # proof_list=[r'D:\school\Postgraduate\SYSU\Wujiajing\Program\TornadoCash\TornadoCashTest6_linux\data\tx\deposit2\1745342838_wallet20xfD7813eb692be2516861377E211DDc73D08D043F_10ETH_.txt']
    # for proof_path in proof_list:
    #     if TCweb.proof_check(proof_path=proof_path):print(f' {proof_path} :  proof check ok')
    #     else :
    #         print(f' {proof_path} :  proof check error')
    # TCweb.withdraw(proof=metamask.wallet['account']['Account 1']['deposit'],address=metamask.wallet['account']['Account 2']['address'])
    # input(f'process {process_id} :按回车键关闭浏览器...')
    #HH.get_balance(recipients2)
    print(f'address:{recipients1}  balance:',HH.get_balance(recipients1)[0])
    print(f'process {process_id} :deposit done')
    #time.sleep(9999)
    print(f'process {process_id} :done')


def tornadocash_withdraw(wallet_save_path,process_id,account_num):
    display = Display(visible=0, size=(1920, 1080))
    display.start()

    print(f'process {process_id} :begin')
    ChromeBrowser = Browser(linuxsys=False,process_id=process_id)
    # ChromeBrowserTornadoCash = Browser(user_data_dir=None)
    # ChromeBrowserTenderly = Browser(metamask_extension=None)

    ChromeBrowser.open_url('chrome-extension://nkbihfbeogaeaoehlefnkodbefgpgknn/home.html')
    ChromeBrowser.open_url('https://ipfs.io/ipfs/bafybeib4rg5gx7plrvzasrrqa3tcb3tnzm2goxhteaxsbem6hjpzsgihbu/')
    # ChromeBrowser.open_url('https://dashboard.tenderly.co/login')
    print(f'process {process_id} :open done')

    # tenderly = Tenderly(ChromeBrowser,account='tornadocashtest001@gmail.com',password='W19823764w!')
    HH=Hardhat(rpc_url = "http://127.0.0.1:8545")
    metamask = MetaMask(ChromeBrowser,Hardhat=HH, wallet_path=wallet_save_path)
    TCweb=TornadoCash(ChromeBrowser,
                      URL='https://ipfs.io/ipfs/bafybeib4rg5gx7plrvzasrrqa3tcb3tnzm2goxhteaxsbem6hjpzsgihbu/',
                      title='Tornado.cash',
                      METAMASK=metamask,
                      Hardhat=HH)
    print(f'process {process_id} :class done')
    ChromeBrowser.switch_tab('MetaMask')
    # metamask.create_wallet(mnemonic=True)
    # time.sleep(9999)
    # metamask.create_wallet_account(account_num=2)
    # time.sleep(9999)
    metamask.login_wallet(new_password='W19823764w!', wallet_path=wallet_save_path)
    # time.sleep(99999)
    metamask.change_rpc(rpc_address=ChromeBrowser.rpc_http)
    # metamask.load_wallet(load_wallet_path=wallet_save_path)
    print(f'process {process_id} :metamask.wallet done')
    #
    # recipients1=[json.load(open(wallet_save_path, 'r'))['account']['Account 1']['address']]
    # recipients2=[json.load(open('data/wallet/'+'wallet'+f"{i:03d}"+'.json', 'r'))
    #             ['account']['Account 2']['address'] for i in range(101,106)]
    # print(recipients)
    # HH.faucet(recipients=recipients1)
    # metamask.save_wallet()
    print(f'process {process_id} :Hardhat done')
    # time.sleep(99999)

    ChromeBrowser.switch_tab('Tornado.cash')
    TCweb.initialize()
    TCweb.connect()
    # time.sleep(9999)
    TCweb.change_rpc(rpc_address=ChromeBrowser.rpc_http)
    # proof_save_path='data/tx/deposit/'+str(int(time.time()))+'_'+'wallet2'+'0xfD7813eb692be2516861377E211DDc73D08D043F'+'_'+'10ETH'+'_'+'.txt'
    # proof_save_path=r'.\data\tx\deposit\1744968315_wallet20xfD7813eb692be2516861377E211DDc73D08D043F_10ETH_.txt'
    # time.sleep(999999)
    # for i in range(1):
    # TCweb.deposit(token_type='ETH', amount='1',account_num=account_num)
    # print(metamask.wallet['account']['Account 2']['address'])
    # proof_list=get_all_files_os('data/tx/deposit2/')
    # proof_list=[r'D:\school\Postgraduate\SYSU\Wujiajing\Program\TornadoCash\TornadoCashTest6_linux\data\tx\deposit2\1745342838_wallet20xfD7813eb692be2516861377E211DDc73D08D043F_10ETH_.txt']
    # for proof_path in proof_list:
    #     if TCweb.proof_check(proof_path=proof_path):print(f' {proof_path} :  proof check ok')
    #     else :
    #         print(f' {proof_path} :  proof check error')
    recipients2=['0x47CE0C6eD5B0Ce3d3A51fdb1C52DC66a7c3c2936',metamask.wallet['account'][account_num_withdraw]['address']]
    HH.get_balance(recipients2)
    TCweb.withdraw(account_num_withdraw,account_num_deposit, proof_deposit_num)
    HH.get_balance(recipients2)
    # input(f'process {process_id} :按回车键关闭浏览器...')
    time.sleep(9999)
    print(f'process {process_id} :done')




def deposit_test():

    # num_of_wallet=5
    # wallet_names=['wallet'+f"{num:03d}" for num in range(201,202)]
    # proof_save_paths=['data/tx/deposit/'+str(int(time.time()))+'_'+wallet_names[i]+
    #                   '_'+'0xfD7813eb692be2516861377E211DDc73D08D043F'+'_'+'10ETH'+'_'+'.txt'
    #                   for i in range(len(wallet_names))]
    wallet_save_paths=['./data/wallet/'+'wallet'+f"{num:08d}"+'.json' for num in range(1,2)]
    arg=[(wallet_save_paths[i],i,f'Account {1}') for i in range(len(wallet_save_paths))]
    start_time=time.time()
    processes = []
    for wallet_save_path,process_id,account_num in arg:
        p = multiprocessing.Process(target=tornadocash_deposit, args=(wallet_save_path,process_id,account_num))
        processes.append(p)
        p.start()
    for p in processes:
        p.join()
    time_coat=time.time()-start_time
    print(f'time cost {time_coat}')

def withdraw_test():
    wallet_save_paths=['./data/wallet/'+'wallet'+f"{num:08d}"+'.json' for num in range(201,202)]
    arg=[(wallet_save_paths[i],i,f'Account {2}',f'Account {1}',0) for i in range(len(wallet_save_paths))]
    start_time=time.time()
    processes = []
    for wallet_save_path,process_id,account_num_withdraw,account_num_deposit, proof_deposit_num  in arg:
        p = multiprocessing.Process(target=tornadocash_withdraw,
                                    args=(wallet_save_path,
                                          process_id,
                                          account_num_withdraw,
                                          account_num_deposit,
                                          proof_deposit_num))
        processes.append(p)
        p.start()
    for p in processes:
        p.join()
    time_coat=time.time()-start_time
    print(f'time cost {time_cost}')



if __name__ == "__main__":
    deposit_test()



# Python 3.9 D:\Tool\Interpreter\python\3_9_13\python.exe
# D:/school/Postgraduate/SYSU/Wujiajing/Program/TornadoCash/TornadoCashTest6


# curl --location 'https://restless-blissful-log.quiknode.pro/441321b204c230224e8c983e64a362f8658bca46/' --header 'Content-Type: application/json' --data '{"method":"eth_blockNumber","params":[],"id":1,"jsonrpc":"2.0"}'




# selenium.common.exceptions.ElementClickInterceptedException: Message: element click intercepted: Element
# <span class="mm-box mm-icon mm-icon--size-sm mm-box--margin-inline-start-1 mm-box--display-inline-block mm-box--color-icon-default" style="mask-image: url(&quot;./images/icons/arrow-down.svg&quot;);"></span>
# is not clickable at point (767, 112). Other element would receive the click:
# <label class="mm-box mm-text mm-label mm-label--html-for mm-form-text-field__label mm-text--body-md mm-text--font-weight-medium mm-box--display-inline-flex mm-box--align-items-center mm-box--color-text-default" for="account-name">...</label>

