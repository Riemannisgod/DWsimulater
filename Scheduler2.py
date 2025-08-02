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

class TransactionPlanner:
    def __init__(self, total_transactions, duration_days,
                 time_distribution='normal',
                 amount_distribution='uniform',
                 min_amount=0.1,
                 max_amount=10,
                 min_interval=300):
        """
        交易计划生成
        :param time_distribution: 时间分布类型 (normal/powerlaw/uniform)
        :param amount_distribution: 金额分布类型 (uniform/normal/powerlaw)
        :param min_interval: 最小交易间隔（秒）
        """
        self.total_transactions = total_transactions
        self.duration_seconds = duration_days * 86400
        self.time_distribution = time_distribution
        self.amount_distribution = amount_distribution
        self.min_amount = min_amount
        self.max_amount = max_amount
        self.min_interval = min_interval

    def generate_timestamps(self):
        """生成符合时间分布的时间序列"""
        # 时间生成逻辑
        if self.time_distribution == 'normal':
            mu = self.duration_seconds / 2
            sigma = self.duration_seconds / 6
            raw_times = np.random.normal(mu, sigma, self.total_transactions)
        elif self.time_distribution == 'powerlaw':
            raw_times = powerlaw.rvs(2, size=self.total_transactions) * self.duration_seconds
        elif self.time_distribution == 'random':
            raw_times = np.random.randint(0, 600000, self.total_transactions)
        else:
            raw_times = np.linspace(0, self.duration_seconds, self.total_transactions)

        # 时间边界处理
        # raw_times = np.clip(raw_times, 0, self.duration_seconds)
        raw_times.sort()

        # 强制最小间隔
        adjusted_times = []
        last_time = -np.inf
        for t in raw_times:
            if t - last_time < self.min_interval:
                t = last_time + self.min_interval
            adjusted_times.append(t)
            last_time = t
        # return np.array(adjusted_times)
        return np.array(raw_times)
    def generate_amounts(self):
        """生成符合金额分布的数值"""
        if self.amount_distribution == 'normal':
            mu = (self.min_amount + self.max_amount) / 2
            sigma = (self.max_amount - self.min_amount) / 6
            raw_amounts = np.random.normal(mu, sigma, self.total_transactions)
        elif self.amount_distribution == 'powerlaw':
            raw_amounts = powerlaw.rvs(2, size=self.total_transactions) * (
                        self.max_amount - self.min_amount) + self.min_amount
        elif self.amount_distribution == 'random':
            raw_amounts = random.choices(['0.1', '1', '10', '100'], weights=[9861, 12656, 14273, 8680],
                                              k=self.total_transactions)
        else:
            raw_amounts = np.random.uniform(self.min_amount, self.max_amount, self.total_transactions)
        return raw_amounts
        # # 金额边界处理
        # return np.clip(raw_amounts, self.min_amount, self.max_amount).round(2)

    def generate_schedule(self):
        """生成完整交易计划"""
        timestamps = self.generate_timestamps()
        amounts = self.generate_amounts()

        schedule = []
        start_time = datetime.now()
        for ts, amt in zip(timestamps, amounts):
            execute_time = start_time + timedelta(seconds=int(ts))
            schedule.append({
                'execute_time': execute_time,
                'amount': amt,
                'tx_type': 'deposit' if np.random.rand() > 0.5 else 'withdraw'  # 随机分配交易类型
            })
        return schedule

def execute_single_transaction_0(tx_data,tx_num,semaphore,pre_deposit_num=20000):

    # 获取信号量（如果已满则阻塞）
    semaphore.acquire()
    try:
        if tx_num<pre_deposit_num:
            tx_data['tx_type']='deposit'
        print(f'starting {tx_num}')
        wallet_path = os.path.join('./data/wallet', f'wallet{tx_num+1:08d}.json')
        # process_id = multiprocessing.current_process().pid % 1000
        with open(wallet_path, 'r') as f:
            wallet_data = json.load(f)

        #HH = Hardhat(rpc_url="http://127.0.0.1:8545")
        HH = Hardhat(rpc_url="http://127.0.0.1:8546")
        accounts = list(wallet_data['account'].keys())
        sender_name = random.choice(accounts)
        # sender_name ='Account 1'
        sender_address = wallet_data['account'][sender_name]['address']
        sender_checksum = Web3.to_checksum_address(sender_address)

        # 获取当前账户余额
        balance = wallet_data['account'][sender_name]['balance']
        # 如果是 deposit，需要判断是否能支付 gas + 存款金额
        if tx_data['tx_type'] == 'deposit':
            required_balance = HH.web3.to_wei(tx_data['amount'], 'ether') *1.1
            if balance < required_balance:
                # 如果余额不足，先空投资金
                faucet_amount=HH.web3.from_wei(required_balance,'ether')
                HH.faucet([sender_checksum], amount=faucet_amount)
                print(f'{tx_num} : 钱包{wallet_path} 账户 {sender_name} 要存款{tx_data["amount"]}余额不足，已向 {sender_checksum} 发送 {faucet_amount} ETH')
        else:# 从第一个钱包开始找，直到找到有一个未被提现的存款凭证并且有一个空的账户
            deposit_found ,withdraw_found= False,False
            # 生成一个将(0,tx_num)之间的序列随机排列的列表
            random_sequence = list(range(1,tx_num))
            random.shuffle(random_sequence)
            # 遍历这个随机序列
            for i in random_sequence:
                wallet_path = os.path.join('./data/wallet', f'wallet{random_sequence[i]:08d}.json')
                # process_id = multiprocessing.current_process().pid % 1000
                with open(wallet_path, 'r') as f:
                    wallet_data = json.load(f)
                # 随机遍历所有账户知道找到有deposit记录并且未被withdraw的
                accounts = list(wallet_data['account'].keys())
                # 将账户列表随机打乱
                random.shuffle(accounts)
                # 遍历所有账户，直到找到有存款记录且未被提现的
                for account_name in accounts:
                    account_name_deposit=account_name
                    if wallet_data['account'][account_name]['activity']['deposit']:
                        for deposit_i in range(len(wallet_data['account'][account_name]['activity']['deposit'])):
                            if not wallet_data['account'][account_name]['activity']['deposit'][deposit_i]['withdrawed']:
                                account_name_deposit=account_name
                                proof_deposit_num=deposit_i
                                deposit_found = True
                                break
                    if deposit_found:break
                # 遍历所有账户，直到找到有一个空的账户
                for account_name in accounts:
                    account_name_withdraw = account_name
                    if wallet_data['account'][account_name]['balance']==0:
                        account_name_withdraw=account_name
                        withdraw_found = True
                        break
                if deposit_found and withdraw_found:break
            if not (deposit_found and withdraw_found):
                print("[Error] No unclaimed deposit found for withdrawal.")
                return 0

        # 创建浏览器实例并开始操作
        ChromeBrowser = Browser(linuxsys=False,process_id= tx_num)
        ChromeBrowser.open_url('chrome-extension://nkbihfbeogaeaoehlefnkodbefgpgknn/home.html')
        ChromeBrowser.open_url('https://ipfs.io/ipfs/bafybeib4rg5gx7plrvzasrrqa3tcb3tnzm2goxhteaxsbem6hjpzsgihbu/')

        # HH = Hardhat(rpc_url="http://127.0.0.1:8545")
        metamask = MetaMask(ChromeBrowser,Hardhat=HH,  wallet_path=wallet_path)
        TCweb = TornadoCash(ChromeBrowser,
                            URL='https://ipfs.io/ipfs/bafybeib4rg5gx7plrvzasrrqa3tcb3tnzm2goxhteaxsbem6hjpzsgihbu/',
                            title='Tornado.cash',
                            METAMASK=metamask,
                            Hardhat=HH,
                            process_id=tx_num)
        # print(f'process {tx_num} :class done')

        # metamask.wallet = wallet_data

        ChromeBrowser.switch_tab('MetaMask')
        metamask.login_wallet(new_password='W19823764w!', wallet_path=wallet_path)
        metamask.switch_account(account_name=sender_name)
        metamask.change_rpc(rpc_address=ChromeBrowser.rpc_http)

        ChromeBrowser.switch_tab('Tornado.cash')
        TCweb.initialize()
        TCweb.connect()
        TCweb.change_rpc(rpc_address=ChromeBrowser.rpc_http)

        if tx_data['tx_type'] == 'deposit':
            amount = tx_data['amount']
            TCweb.deposit(token_type='ETH', amount=amount, account_num=sender_name)
            print(f"[tx_num {tx_num}] deposit 交易完成")
        else:
            TCweb.withdraw(account_num_withdraw=account_name_withdraw,
                           account_num_deposit=account_name_deposit,
                           proof_deposit_num=proof_deposit_num)
            print(f"[tx_num {tx_num}] withdraw 交易完成")

        ChromeBrowser.driver.quit()
    finally:
        # 释放信号量
        semaphore.release()
        # print("已释放信号量")
def execute_single_transaction(tx_data,tx_num,pre_deposit_num=200):

    # # 获取信号量（如果已满则阻塞）
    # semaphore.acquire()
    # try:
    display = Display(visible=0, size=(1920, 1080))
    display.start()
    
    if tx_num<pre_deposit_num:
        tx_data['tx_type']='deposit'
    
    wallet_path = os.path.join('./data/wallet', f'wallet{tx_num+1:08d}.json')
    if not os.path.exists(wallet_path):
        print(f'{wallet_path} do not exist')
        return 0
    print(f'starting {tx_num}')
    # process_id = multiprocessing.current_process().pid % 1000
    with open(wallet_path, 'r') as f:
        wallet_data = json.load(f)

    #HH = Hardhat(rpc_url="http://127.0.0.1:8545")
    HH = Hardhat(rpc_url="http://127.0.0.1:8546")
    accounts = list(wallet_data['account'].keys())
    sender_name = random.choice(accounts)
    # sender_name ='Account 1'
    sender_address = wallet_data['account'][sender_name]['address']
    sender_checksum = Web3.to_checksum_address(sender_address)

    # 获取当前账户余额
    balance = wallet_data['account'][sender_name]['balance']
    # 如果是 deposit，需要判断是否能支付 gas + 存款金额
    if tx_data['tx_type'] == 'deposit':
        required_balance = HH.web3.to_wei(tx_data['amount'], 'ether') *1.1
        if balance < required_balance:
            # 如果余额不足，先空投资金
            faucet_amount=HH.web3.from_wei(required_balance,'ether')
            HH.faucet([sender_checksum], amount=faucet_amount)
            #print(f'{tx_num} : 钱包{wallet_path} 账户 {sender_name} 要存款{tx_data["amount"]}余额不足，已向 {sender_checksum} 发送 {faucet_amount} ETH')
    else:# 从第一个钱包开始找，直到找到有一个未被提现的存款凭证并且有一个空的账户
        deposit_found ,withdraw_found= False,False
        # 生成一个将(0,tx_num)之间的序列随机排列的列表
        random_sequence = list(range(1,tx_num))
        random.shuffle(random_sequence)
        # 遍历这个随机序列
        for i in random_sequence:
            wallet_path = os.path.join('./data/wallet', f'wallet{random_sequence[i]:08d}.json')
            # process_id = multiprocessing.current_process().pid % 1000
            with open(wallet_path, 'r') as f:
                wallet_data = json.load(f)
            # 随机遍历所有账户知道找到有deposit记录并且未被withdraw的
            accounts = list(wallet_data['account'].keys())
            # 将账户列表随机打乱
            random.shuffle(accounts)
            # 遍历所有账户，直到找到有存款记录且未被提现的
            for account_name in accounts:
                account_name_deposit=account_name
                if wallet_data['account'][account_name]['activity']['deposit']:
                    for deposit_i in range(len(wallet_data['account'][account_name]['activity']['deposit'])):
                        if not wallet_data['account'][account_name]['activity']['deposit'][deposit_i]['withdrawed']:
                            account_name_deposit=account_name
                            proof_deposit_num=deposit_i
                            deposit_found = True
                            break
                if deposit_found:break
            # 遍历所有账户，直到找到有一个空的账户
            for account_name in accounts:
                account_name_withdraw = account_name
                if wallet_data['account'][account_name]['balance']==0:
                    account_name_withdraw=account_name
                    withdraw_found = True
                    break
            if deposit_found and withdraw_found:break
        if not (deposit_found and withdraw_found):
            print("[Error] No unclaimed deposit found for withdrawal.")
            return 0

    # 创建浏览器实例并开始操作
    ChromeBrowser = Browser(linuxsys=True,process_id= tx_num)

    ChromeBrowser.open_url('chrome-extension://nkbihfbeogaeaoehlefnkodbefgpgknn/home.html')
    ChromeBrowser.open_url('https://ipfs.io/ipfs/bafybeib4rg5gx7plrvzasrrqa3tcb3tnzm2goxhteaxsbem6hjpzsgihbu/')

    # HH = Hardhat(rpc_url="http://127.0.0.1:8546")
    metamask = MetaMask(ChromeBrowser,Hardhat=HH,  wallet_path=wallet_path)
    TCweb = TornadoCash(ChromeBrowser,
                        URL='https://ipfs.io/ipfs/bafybeib4rg5gx7plrvzasrrqa3tcb3tnzm2goxhteaxsbem6hjpzsgihbu/',
                        title='Tornado.cash',
                        METAMASK=metamask,
                        Hardhat=HH,
                        process_id=tx_num)
    # print(f'process {tx_num} :class done')

    # metamask.wallet = wallet_data

    ChromeBrowser.switch_tab('MetaMask')
    metamask.login_wallet(new_password='W19823764w!', wallet_path=wallet_path)
    metamask.switch_account(account_name=sender_name)
    metamask.change_rpc(rpc_address=ChromeBrowser.rpc_http)

    ChromeBrowser.switch_tab('Tornado.cash')
    TCweb.initialize()
    TCweb.connect()
    TCweb.change_rpc(rpc_address=ChromeBrowser.rpc_http)

    if tx_data['tx_type'] == 'deposit':
        amount = tx_data['amount']
        TCweb.deposit(token_type='ETH', amount=amount, account_num=sender_name)
        print(f"[tx_num {tx_num}] deposit 交易完成")
    else:
        TCweb.withdraw(account_num_withdraw=account_name_withdraw,
                       account_num_deposit=account_name_deposit,
                       proof_deposit_num=proof_deposit_num)
        print(f"[tx_num {tx_num}] withdraw 交易完成")

    ChromeBrowser.driver.quit()
    # finally:
    #     # 释放信号量
    #     semaphore.release()
    #     # print("已释放信号量")


def test():
    max_workers = 5  # 信号量允许的最大进程数
    max_workers_pool = 60  # 进程池允许的最大进程数
    #semaphore = Semaphore(max_workers)
    # HH = Hardhat(rpc_url="http://127.0.0.1:8545")  # 启动本地 Hardhat 节点
    """TransactionPlanner
       :param: 
           total_transactions: 交易次数
           duration_days: 持续时间(天为单位)
           time_distribution: 时间分布类型 (uniform均匀分布/normal正态分布/powerlaw幂律分布)
           amount_distribution: 金额分布类型 (uniform/normal/powerlaw)
           min_interval: 最小交易间隔（秒）
           min_amount: 最小金额
           max_amount: 最大金额
       """
    """TransactionExecutor
          :param: 
              wallet_path:登录钱包密码+助记词
              proof_dir:交易信息保存地址
              vir_net:虚拟网络
              token_type:代币类型
              num_pool：最大并行线程数
              hardhat:hardhat实例用于充钱
          """
    planner = TransactionPlanner(
        total_transactions=100_000,
        duration_days=1/1440,
        time_distribution='random', # 时间分布使用幂律
        amount_distribution='random', # 金额正态分布
        min_interval=60,
        min_amount=0.1,
        max_amount=20
    )

    schedule = planner.generate_schedule()
    # print('get schedule')
    # # 保存这个schedule到文件里
    # with open('schedule.json', 'w') as f:
    #     json.dump(schedule, f)

    # 查看前十个schedule中的计划时间距离现在的时间
    for i in range(10):
        print(schedule[i]['execute_time'] - datetime.now())
    # processes = []
    # for idx, tx in enumerate(schedule):
    #     while tx['execute_time'] > datetime.now():
    #         time.sleep(1)  # 等待直到计划时间
    #     # print(f'startting {idx}')
    #     p = multiprocessing.Process(target=execute_single_transaction, args=(tx,idx,semaphore))
    #     processes.append(p)
    #     p.start()
    # for p in processes:
    #     p.join()

    # 使用进程池控制并发
    with multiprocessing.Pool(processes=max_workers_pool) as pool:
        results = []
        for idx, tx in enumerate(schedule):
            # # 计算需要等待的时间
            # wait_seconds = (tx['execute_time'] - datetime.now()).total_seconds()
            # if wait_seconds > 0:
            #     time.sleep(wait_seconds)  # 等待到执行时间
            while tx['execute_time'] > datetime.now():
                time.sleep(1)  # 等待直到计划时间
            # 提交任务到进程池（不累积所有进程对象）
            print(f'tx {idx} started')
            result = pool.apply_async(execute_single_transaction, (tx, idx))
            results.append(result)

            # 定期检查已完成的任务，释放资源
            if idx % (max_workers*2) == 0:
                for r in results:
                    if r.ready():
                        r.get()  # 获取结果并释放资源
                results = [r for r in results if not r.ready()]

        # 等待所有任务完成
        for r in results:
            r.get()














if __name__ == "__main__":
    test()