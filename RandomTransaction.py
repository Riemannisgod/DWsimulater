import os
import random
import numpy as np
from scipy.stats import powerlaw
import time
import json
from datetime import datetime, timedelta
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.date import DateTrigger
import multiprocessing
from multiprocessing import Semaphore
from web3 import Web3
from pyvirtualdisplay import Display
from myclass.classBrowser import Browser
from myclass.classMetaMask import MetaMask
from myclass.classTornadoCash import TornadoCash
from myclass.classHardhat import Hardhat



# 执行单个存款交易
def execute_single_wallet_deposit(pid,tx_data,tx_num):
    try:    
        # display = Display(visible=0, size=(1920, 1080))
        # display.start()

        print(f'[pid {pid}] starting wallet{tx_num:08d} {tx_data["tx_type"]} ')
        wallet_path = os.path.join('./data/wallet', f'wallet{tx_num:08d}.json')
        # process_id = multiprocessing.current_process().pid % 1000
        with open(wallet_path, 'r') as f:
            wallet_data = json.load(f)
        print(f'[pid {pid}] wallet_data load')
        HH = Hardhat(rpc_url="http://127.0.0.1:8545")
        # HH = Hardhat(rpc_url="http://127.0.0.1:8546")
        accounts = list(wallet_data['account'].keys())
        sender_name = random.choice(accounts)
        # sender_name ='Account 1'
        sender_address = wallet_data['account'][sender_name]['address']
        sender_checksum = Web3.to_checksum_address(sender_address)

        # 获取当前账户余额
        balance = wallet_data['account'][sender_name]['balance']
        # 如果是 deposit，需要判断是否能支付 gas + 存款金额
        if tx_data['tx_type'] == 'deposit':
            required_balance = HH.web3.to_wei(tx_data['amount'], 'ether') *2
            if balance < required_balance:
                # 如果余额不足，先空投资金
                faucet_amount=HH.web3.from_wei(required_balance,'ether')
                HH.faucet([sender_checksum], amount=faucet_amount)
                # print(f'{tx_num} : 钱包{wallet_path} 账户 {sender_name} 要存款{tx_data["amount"]}余额不足，已向 {sender_checksum} 发送 {faucet_amount} ETH')


        # 创建浏览器实例并开始操作
        ChromeBrowser = Browser(linuxsys=True,process_id= tx_num)
        # print(f'[pid {pid}] created browser')

        ChromeBrowser.open_url('chrome-extension://nkbihfbeogaeaoehlefnkodbefgpgknn/home.html')
        # print(f'[pid {pid}] opened MetaMask')
        time.sleep(5)
        # print('当前窗口标题:', ChromeBrowser.driver.title)
        ChromeBrowser.open_url('https://ipfs.io/ipfs/bafybeib4rg5gx7plrvzasrrqa3tcb3tnzm2goxhteaxsbem6hjpzsgihbu/')
        # print(f'[pid {pid}] opened Tornado.cash')
        ChromeBrowser.wait_for_page_title('Tornado.cash')
        # print(f'[pid {pid}] waited for Tornado.cash title')

        #print(f'wallet{tx_num:08d} :open done')
        metamask = MetaMask(ChromeBrowser,Hardhat=HH,  wallet_path=wallet_path)
        TCweb = TornadoCash(ChromeBrowser,
                            URL='https://ipfs.io/ipfs/bafybeib4rg5gx7plrvzasrrqa3tcb3tnzm2goxhteaxsbem6hjpzsgihbu/',
                            title='Tornado.cash',
                            METAMASK=metamask,
                            Hardhat=HH,
                            process_id=tx_num)
        #print(f'wallet{tx_num:08d} :class done')

        # metamask.wallet = wallet_data

        ChromeBrowser.switch_tab('MetaMask')
        # print(f'[pid {pid}] switching to MetaMask')

        metamask.login_wallet(new_password='W19823764w!', wallet_path=wallet_path)
        # print(f'[pid {pid}] logged in to MetaMask')
        time.sleep(9999)
        metamask.switch_account(account_name=sender_name)
        # print(f'[pid {pid}] switched to account {sender_name}')

        metamask.change_rpc(rpc_address=ChromeBrowser.rpc_http)
        # print(f'[pid {pid}] changed MetaMask RPC to {ChromeBrowser.rpc_http}')

        #print(f'wallet{tx_num:08d} :metamask.wallet done')
        
        ChromeBrowser.switch_tab('Tornado.cash')
        # print(f'[pid {pid}] switching to Tornado.cash')

        TCweb.initialize()
        # print(f'[pid {pid}] initialized Tornado.cash')

        TCweb.connect(pid=pid)
        # print(f'[pid {pid}] connected to Tornado.cash')

        #print(f'wallet{tx_num:08d} :connect done')
        TCweb.change_rpc(rpc_address=ChromeBrowser.rpc_http)
        # print(f'[pid {pid}] changed Tornado.cash RPC to {ChromeBrowser.rpc_http}')

        amount = tx_data['amount']
        TCweb.deposit(token_type='ETH', amount=amount, account_num=sender_name)
        # print(f'[pid {pid}] deposited {amount} ETH from {sender_name} to Tornado.cash')

        #print(f"[tx_num {tx_num}] deposit 交易完成")


        ChromeBrowser.driver.quit()
        # if display:display.stop()
    except Exception as e:
        print(f"进程 {pid} 处理交易 {tx_num} 时出错: {str(e)}")
        raise  # 可选：重新抛出异常以便上层处理
    finally:
        # 确保资源被正确释放
        # if display:display.stop()
        pass


def execute_single_deposit(pid,tx_data,tx_num):
    try:    
        display = Display(visible=0, size=(1920, 1080))
        display.start()

        print(f'[pid {pid}] starting wallet{tx_num:08d} deposit ')
        wallet_path = os.path.join('./data/wallet', f'wallet{tx_num:08d}.json')

        with open(wallet_path, 'r') as f:
            wallet_data = json.load(f)
        # print(f'[pid {pid}] pos 1 wallet_data:',wallet_data)
        HH = Hardhat(rpc_url="http://127.0.0.1:8545")            

        if len(wallet_data['account'])< tx_data['account_num']:
            # 为钱包创建新的账户
            HH.add_account(wallet_save_path=wallet_path, account_amount=tx_data['account_num']-len(wallet_data['account']))
            # print(f'[pid {pid}] pos 2 wallet_data:',wallet_data)
            with open(wallet_path, 'r') as f:
                wallet_data = json.load(f)
                # print(f'[pid {pid}] pos 3 wallet_data:',wallet_data)

        # print(f'[pid {pid}] pos 4 wallet_data:',wallet_data)
        sender_name = 'Account ' + str(tx_data['account_num'])
        sender_checksum = Web3.to_checksum_address(wallet_data['account'][sender_name]['address'])
        # 获取当前账户余额
        balance = wallet_data['account'][sender_name]['balance']
        # 如果是 deposit，需要判断是否能支付 gas + 存款金额
        required_balance = HH.web3.to_wei(tx_data['amount'], 'ether') *2
        if balance < required_balance:# 如果余额不足，先空投资金
            # print(f'[pid {pid}] pos 5 wallet_data:',wallet_data)
            faucet_amount=HH.web3.from_wei(required_balance,'ether')
            # print(f'[pid {pid}] pos 6 wallet_data:',wallet_data)
            HH.faucet([sender_checksum], amount=faucet_amount)
            # print(f'[pid {pid}] pos 7 wallet_data:',wallet_data)
            wallet_data['account'][sender_name]['balance']= balance+required_balance
            # print(f'[pid {pid}] pos 8 wallet_data:',wallet_data)
            with open(wallet_path, 'w') as f:json.dump(wallet_data, f, indent=4)
            # print(f'[pid {pid}] pos 9 wallet_data:',wallet_data)
            # print(f'{tx_num} : 钱包{wallet_path} 账户 {sender_name} 要存款{tx_data["amount"]}余额不足，已向 {sender_checksum} 发送 {faucet_amount} ETH')

        # 创建浏览器实例并开始操作
        ChromeBrowser = Browser(linuxsys=True,process_id= tx_num)
        # print(f'[pid {pid}] created browser')

        ChromeBrowser.open_url('chrome-extension://nkbihfbeogaeaoehlefnkodbefgpgknn/home.html')
        # print(f'[pid {pid}] opened MetaMask')
        time.sleep(5)
        # print('当前窗口标题:', ChromeBrowser.driver.title)
        ChromeBrowser.open_url('https://ipfs.io/ipfs/bafybeib4rg5gx7plrvzasrrqa3tcb3tnzm2goxhteaxsbem6hjpzsgihbu/')
        # print(f'[pid {pid}] opened Tornado.cash')
        ChromeBrowser.wait_for_page_title('Tornado.cash')
        # print(f'[pid {pid}] waited for Tornado.cash title')

        #print(f'wallet{tx_num:08d} :open done')
        metamask = MetaMask(ChromeBrowser,Hardhat=HH,  wallet_path=wallet_path)
        TCweb = TornadoCash(ChromeBrowser,
                            URL='https://ipfs.io/ipfs/bafybeib4rg5gx7plrvzasrrqa3tcb3tnzm2goxhteaxsbem6hjpzsgihbu/',
                            title='Tornado.cash',
                            METAMASK=metamask,
                            Hardhat=HH,
                            process_id=tx_num)
        # print(f'wallet{tx_num:08d} :class done')
        
        ChromeBrowser.switch_tab('MetaMask')
        metamask.login_wallet(new_password='W19823764w!', pid=pid, wallet_path=wallet_path) 
        # print(f'wallet{tx_num:08d} :login done')
        # time.sleep(9999)
        metamask.switch_account(account_name=sender_name)

        # metamask.wallet = wallet_data
        metamask.change_rpc(rpc_address=ChromeBrowser.rpc_http)
        # print(f'[pid {pid}] changed MetaMask RPC to {ChromeBrowser.rpc_http}')

        #print(f'wallet{tx_num:08d} :metamask.wallet done')
        
        ChromeBrowser.switch_tab('Tornado.cash')
        # print(f'[pid {pid}] switching to Tornado.cash')

        TCweb.initialize()
        # print(f'[pid {pid}] initialized Tornado.cash')

        TCweb.connect(pid=pid)
        # print(f'[pid {pid}] connected to Tornado.cash')

        #print(f'wallet{tx_num:08d} :connect done')
        TCweb.change_rpc(rpc_address=ChromeBrowser.rpc_http)
        # print(f'[pid {pid}] changed Tornado.cash RPC to {ChromeBrowser.rpc_http}')

        amount = tx_data['amount']
        # print('pos 5 wallet_data:',metamask.wallet)
        TCweb.deposit(token_type='ETH', amount=amount, account_num=sender_name)
        # print('pos 6 wallet_data:',metamask.wallet)
        # print(f'[pid {pid}] deposited {amount} ETH from {sender_name} to Tornado.cash')

        #print(f"[tx_num {tx_num}] deposit 交易完成")
        ChromeBrowser.driver.quit()
        if display:display.stop()
    except Exception as e:
        print(f"进程 {pid} 处理交易 {tx_num} 时出错: {str(e)}")
        raise  # 可选：重新抛出异常以便上层处理
    finally:
        # 确保资源被正确释放
        if display:display.stop()
        pass




# 在所有钱包里随机查找
def execute_single_withdraw(pid,tx_data,tx_num,tx_list):
    try:
        display = Display(visible=0, size=(1920, 1080))
        display.start()
        print(f'[pid {pid}] starting {tx_num:08d} withdraw')
        HH = Hardhat(rpc_url="http://127.0.0.1:8545")

        random_tx_list = tx_list.copy()
        random.shuffle(random_tx_list)
        wallet_find=False
        for tx_num_random in random_tx_list:
            deposit_found ,withdraw_serder_found,withdraw_found= False,False,False
            wallet_path = os.path.join('./data/wallet', f'wallet{tx_num_random:08d}.json')
            with open(wallet_path, 'r') as f:
                wallet_data = json.load(f)

            
            # 随机遍历所有账户直到找到有deposit记录并且未被withdraw的
            accounts = list(wallet_data['account'].keys())

            # 遍历所有账户，直到找到有存款记录且未被提现的
            for account_name in accounts:
                account_name_deposit=account_name
                if wallet_data['account'][account_name]['activity']['deposit']:
                    for deposit_i in range(len(wallet_data['account'][account_name]['activity']['deposit'])):
                        if not wallet_data['account'][account_name]['activity']['deposit'][deposit_i]['withdrawed']:
                            account_name_deposit=account_name
                            proof_deposit_num=deposit_i
                            deposit_found = True
                            # print(f'[从 wallet{tx_num:08d} 的 {account_name_deposit} 中找到第 {proof_deposit_num} 个未被提现的存款凭证')
                            break
                if deposit_found:
                    # print('account_name_deposit:',account_name_deposit)
                    break

            # 遍历所有账户，直到找到有一个有钱但是没有activity的账户
            for account_name in accounts:
                account_name_withdraw_serder=account_name
                # print(f'reading wallet{tx_num:08d} account {account_name}')
                if (wallet_data['account'][account_name]['balance']>10
                        and not wallet_data['account'][account_name]['activity']['deposit']
                        and not wallet_data['account'][account_name]['activity']['withdraw'] ):
                    withdraw_serder_found = True
                    break
            if not withdraw_serder_found:
                # 为钱包创建一个新的账户
                HH.add_account(wallet_path,account_amount=1, faucet_amount=[10])
                # 读取获取钱包中新增的账户的地址,即账户数字最大的那个账户
                with open(wallet_path, 'r') as f:
                    wallet_data = json.load(f)
                # 获取新增的账户的地址,即账户数字最大的那个账户,也就是最后一个账户
                account_name_withdraw_serder =f'Account {len(wallet_data["account"])}'
                withdraw_serder_found = True
                # print(f'create new withdraw_serder account  for wallet{tx_num:08d} ')
            # print('account_name_withdraw_serder:',account_name_withdraw_serder)
            # 遍历所有账户，直到找到有一个空的账户
            for account_name in accounts:
                account_name_recipient = account_name
                if wallet_data['account'][account_name]['balance']==0:
                    account_name_recipient=account_name
                    withdraw_found = True
                    break
            if not withdraw_found:
                # 为钱包创建一个新的账户
                HH.add_account(wallet_path,account_amount=1)
                # 读取获取钱包中新增的账户的地址,即账户数字最大的那个账户
                with open(wallet_path, 'r') as f:
                    wallet_data = json.load(f)
                # 获取新增的账户的地址,即账户数字最大的那个账户,也就是最后一个账户
                account_name_recipient = wallet_data['account'][f'Account {len(wallet_data["account"])}']['address']
                withdraw_found = True
                # print(f'create new withdraw_recipient account  for wallet{tx_num:08d} ')
            # print('account_name_recipient:',account_name_recipient)
            if not (deposit_found and withdraw_serder_found and withdraw_found):
                continue
            else:
                wallet_find=True
                print(f"""[pid {pid}] 找到 wallet{tx_num_random:08d} 的 {account_name_deposit} 中第 {proof_deposit_num} 个未被提现的存款凭证,  account_name_withdraw_serder:{account_name_withdraw_serder}, account_name_recipient:{account_name_recipient}""")
                break
        
        if not wallet_find:raise TimeoutError(f"[pid {pid}]  wallet{tx_num:08d} No unclaimed deposit found in wallet")
        # time.sleep(9999)
        # 创建浏览器实例并开始操作
        ChromeBrowser = Browser(linuxsys=True,process_id= tx_num)
        print(f'[pid {pid}] opened Chrome browser')

        ChromeBrowser.open_url('chrome-extension://nkbihfbeogaeaoehlefnkodbefgpgknn/home.html')
        print(f'[pid {pid}] opened MetaMask')

        ChromeBrowser.open_url('https://ipfs.io/ipfs/bafybeib4rg5gx7plrvzasrrqa3tcb3tnzm2goxhteaxsbem6hjpzsgihbu/')
        print(f'[pid {pid}] opened Tornado.cash')


        # HH = Hardhat(rpc_url="http://127.0.0.1:8545")
        metamask = MetaMask(ChromeBrowser,Hardhat=HH,  wallet_path=wallet_path)
        print(f'[pid {pid}] initialized MetaMask')

        TCweb = TornadoCash(ChromeBrowser,
                            URL='https://ipfs.io/ipfs/bafybeib4rg5gx7plrvzasrrqa3tcb3tnzm2goxhteaxsbem6hjpzsgihbu/',
                            title='Tornado.cash',
                            METAMASK=metamask,
                            Hardhat=HH,
                            process_id=tx_num)
        ChromeBrowser.wait_for_page_title('Tornado.cash')
        print(f'[pid {pid}] waited for Tornado.cash title')

        ChromeBrowser.switch_tab('MetaMask')
        print(f'[pid {pid}] switched to MetaMask')

        metamask.login_wallet(new_password='W19823764w!', pid=pid, wallet_path=wallet_path)
        print(f'[pid {pid}] logged into MetaMask')

        metamask.switch_account(account_name=account_name_withdraw_serder)
        print(f'[pid {pid}] switched to account {account_name_withdraw_serder}')

        metamask.change_rpc(rpc_address=ChromeBrowser.rpc_http)
        print(f'[pid {pid}] changed MetaMask RPC to {ChromeBrowser.rpc_http}')

        # time.sleep(99999)
        ChromeBrowser.switch_tab('Tornado.cash')
        print(f'[pid {pid}] switched to Tornado.cash')


        TCweb.initialize()
        print(f'[pid {pid}] initialized Tornado.cash')

        TCweb.connect(pid=pid)
        print(f'[pid {pid}] connected to Tornado.cash')

        TCweb.change_rpc(rpc_address=ChromeBrowser.rpc_http)
        print(f'[pid {pid}] changed Tornado.cash RPC to {ChromeBrowser.rpc_http}')

        # time.sleep(9999)
        TCweb.withdraw(account_name_recipient=account_name_recipient,
                    account_name_sender=account_name_withdraw_serder,
                    account_name_deposit=account_name_deposit,
                    proof_deposit_num=proof_deposit_num)

        print(f"[pid {pid}] withdraw 交易完成")

        ChromeBrowser.driver.quit()
        print(f"""[pid {pid}] within withdraw completed wallet{tx_num_random:08d} 的 {account_name_deposit} 中第 {proof_deposit_num} 个未被提现的存款凭证""")

        if display:display.stop()
    except Exception as e:
        print(f"进程 {pid} 处理交易 {tx_num} 时出错: {str(e)}")
        raise  # 可选：重新抛出异常以便上层处理
    finally:
        # 确保资源被正确释放
        if display:display.stop()



# 按序控制存取款
def execute_sort_transaction(pid,tx_list):
    for tx_num in tx_list:
        try:
            start_time = time.time()
            wallet_path = os.path.join('./data/wallet', f'wallet{tx_num:08d}.json')
            if not os.path.exists(wallet_path):
                print(f'{wallet_path} do not exist')
                continue
            tx_data={'amount':random.choice(['0.1', '1', '10', '100']),
                    'tx_type': 'deposit' if np.random.rand() > 0.5 else 'withdraw'  # 随机分配交易类型
                    }
            # execute_single_deposit(pid,tx_data,tx_num,pre_deposit_num=10000)
            execute_single_withdraw(pid,tx_data,tx_num,pre_deposit_num=10000)
            print(f"Process {pid} completed wallet {tx_num} in {time.time() - start_time:.2f} seconds")
        except Exception as e:
            print(f"Process {pid} failed: {str(e)}")
            # raise  # 确保异常传播到进程池
        finally:
            pass
            # print(f'process {pid} finished')


# 
def execute_transaction(pid,tx_list):
    tx_i=0
    while tx_i < len(tx_list):
        try:
            time.sleep(1)  # 确保每个交易之间有间隔,错误进程防止过于频繁
            tx_num = tx_list[tx_i]
            start_time = time.time()
            wallet_path = os.path.join('./data/wallet', f'wallet{tx_num:08d}.json')
            if not os.path.exists(wallet_path):
                print(f'{wallet_path} do not exist')
                continue
            tx_data={'amount':random.choice(['0.1', '1', '10', '100']),
                     'account_num': 1,
                     'tx_type':random.choice(['deposit', 'withdraw'])}
            if tx_num < 100:
                tx_data['tx_type']='withdraw'  # 前1000个交易强制为deposit
            if tx_data['tx_type'] == 'deposit':
                tx_i= tx_i + 1    #如果是 deposit交易，tx_i加1
                if random.random()<0:  # 10%的概率进行多账户存款
                    # 设置一个2-10的随机整数
                    print(f'[pid {pid}] 开始进行多账户存款')
                    deposit_acc_num=random.randint(2, 5)
                    # print('deposit_acc_num:',deposit_acc_num)
                    for deposit_acc_i in range(deposit_acc_num):
                        deposit_num=random.randint(2, 10)
                        # print('deposit_num:',deposit_num)
                        for deposit_num_i in range(deposit_num):
                            tx_data=({'amount':random.choice(['0.1', '1', '10', '100']),'account_num': deposit_acc_i+1})
                            # print(tx_data)
                            execute_single_deposit(pid,tx_data,tx_num)
                            print(f'[pid {pid}] completed deposit deposit_acc_num:{deposit_acc_i} deposit_num{deposit_num_i}')
                else:
                    execute_single_deposit(pid,tx_data,tx_num)
                print(f"Process {pid} completed [deposit] tx_num {tx_num} in {time.time() - start_time:.2f} seconds")
            else:
                execute_single_withdraw(pid,tx_data,tx_num,tx_list=tx_list[:tx_i])
                print(f"Process {pid} completed [withdraw] tx_num {tx_num} in {time.time() - start_time:.2f} seconds")

            # print(f"Process {pid} completed tx_num {tx_num} in {time.time() - start_time:.2f} seconds")
        
        except Exception as e:
            print(f"Process {pid} failed: {str(e)}")
            # raise  # 确保异常传播到进程池
        finally:
            pass
            # print(f'process {pid} finished')



def test():
    max_workers = 1  # 信号量允许的最大进程数
    wallet_num=10_000
    args=[(i,[]) for i in range(max_workers)]
    # 遍历所有钱包路径，根据索引分配给对应的进程
    for idx in range(0,wallet_num):
        process_id = idx % max_workers
        # 将path插入arg[process_id]元组中的元素，即列表中
        args[process_id][1].append(idx)

    # 使用进程池控制并发
    with multiprocessing.Pool(processes=max_workers) as pool:
        results = []
        for pid, arg in args:
            result = pool.apply_async(execute_transaction, (pid,arg))
            results.append(result)
        # 等待所有任务完成
        for r in results:
            r.get()

if __name__ == "__main__":
    # print('start test')
    # time.sleep(59999)
    test()
    # execute_single_deposit(0,{'account_num':5},5)
