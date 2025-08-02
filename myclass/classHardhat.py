import re
import time
import os
from web3 import Web3, HTTPProvider
import json
from web3.exceptions import TransactionNotFound
from eth_account import Account
from mnemonic import Mnemonic
import random
from filelock import FileLock
import secrets
# import platform
# import fcntl
# import msvcrt





class Hardhat:
    def __init__(self,rpc_url = "http://127.0.0.1:8545" ):
        """
        初始化Hardhat类，连接到以太坊节点。
        :param rpc_url: 以太坊节点的RPC URL
        """
        self.rpc_url=rpc_url
        self.accounts=[]
        self.chain_id = 1
        self.wallet_random={}
        self.web3= Web3(Web3.HTTPProvider(self.rpc_url))
        self.initialize()



    def initialize(self):
        self.connect()
        # web3 = Web3(Web3.HTTPProvider(self.rpc_url))
        self.accounts=self.web3.eth.accounts
        self.chain_id = self.web3.eth.chain_id
        if '../data/wallet_random.json' in os.listdir():
            with open('../data/wallet_random.json', 'r') as file:
                self.wallet_random = json.load(file)
        #链上基础信息
        chain_id = self.web3.eth.chain_id
        # print(chain_id)
        block_number = self.web3.eth.block_number
        # print('block number : ',block_number)

    def create_wallet(self,wallet_save_path,account_num=3):
        # 生成助记词
        mnemo = Mnemonic("english")
        mnemonic_phrase = mnemo.generate(strength=128)
        mnemonic_list = mnemonic_phrase.split()
        # 启用相关功能（如果需要）
        Account.enable_unaudited_hdwallet_features()
        # 直接从助记词生成账户（无需手动调用 derive_child_key，更简洁且适配性更好）
        account = Account.from_mnemonic(mnemonic_phrase, account_path="m/44'/60'/0'/0/0")
        # print("地址:", account.address)
        # print("私钥:", account.key.hex())
        wallet = {'password': 'W19823764w!', "mnemonic": {}, "account": {}}
        for mnemonic_i in range(12):
            wallet['mnemonic'][f'{mnemonic_i + 1}'] = mnemonic_list[mnemonic_i]
        for account_i in range(account_num):
            # 调整 account_path 最后的索引
            account_path = f"m/44'/60'/0'/0/{account_i}"
            account = Account.from_mnemonic(mnemonic_phrase, account_path=account_path)
            if account_i==0:
                faucet_amount=random.uniform(0.1, 1000)
                self.faucet([account.address],amount=faucet_amount)
            else:faucet_amount=0
            wallet['account'][f'Account {account_i + 1}'] ={
                'address': account.address,
                'private_key': account.key.hex(),
                'balance': self.web3.to_wei(faucet_amount, 'ether') if account_i==0 else 0,
                'activity': {'deposit': [], 'withdraw': []}}
        # print('wallet :',wallet)
        # 保存钱包信息到JSON文件
        with FileLock(wallet_save_path + '.lock'):
            with open(wallet_save_path, 'w') as file:
                json.dump(wallet, file, indent=4)
        # with open(wallet_save_path, 'w') as file:
        #     json.dump(wallet, file, indent=4)

    def add_account(self,wallet_save_path,account_amount=0, faucet_amount=[]):
        with open(wallet_save_path, 'r') as file:
            wallet = json.load(file)
        account_list = []
        for account_amount_i in range(account_amount):
            private_key = secrets.token_hex(32)
            address=Account.from_key(private_key).address
            if len(faucet_amount)>0:self.faucet([address], amount=faucet_amount[account_amount_i])
            account_data={
                'address': address,
                'private_key': private_key,
                "balance": 0 if len(faucet_amount)==0 else self.web3.to_wei(faucet_amount[account_amount_i], 'ether'),
                "activity": {
                    "deposit": [],
                    "withdraw": []
                    }
            }
            wallet['account'][f'Account {len(wallet["account"])+1}'] = account_data
            account_list.append(account_data)

        # 保存钱包信息到JSON文件
        with open(wallet_save_path, 'w') as file:
            json.dump(wallet, file, indent=4)
        return account_list


    def connect(self):
        for i in range(3):
            try:
                self.web3 = Web3(Web3.HTTPProvider(self.rpc_url))
                assert self.web3.is_connected()
                return 1
            except Exception as e:
                print(f"连接失败，第{i+1}次重试...")
                if i==2:
                    print(f"未能连接")
                    return 0
                time.sleep(3)

    def faucet(self,recipients,amount=10):
        recipients = [Web3.to_checksum_address(recipient) for recipient in recipients]
        self.connect()
        # web3 = Web3(Web3.HTTPProvider(self.rpc_url))
        amount = self.web3.to_wei(amount, 'ether')
        # # 获取发送账户（Hardhat 生成的第一个账户）
        # for sender_i in range(len(self.web3.eth.accounts)):
        #     if self.web3.eth.get_balance(self.web3.eth.accounts[sender_i]) > amount:
        #         sender = self.web3.eth.accounts[sender_i]
        #         print('baclance :',self.web3.eth.get_balance(self.web3.eth.accounts[sender_i]))
        #         break
        #     if sender_i == len(self.web3.eth.accounts):
        #         print('no enough balance')
        #         return 0

        sender = '0x24b2e8E6426Df3823aB00A009ae8737a4cbA55a9'
        # sender='0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266'
        # 获取当前的 gas 价格
        gas_price = self.web3.eth.gas_price
        for recipient in recipients:
            # print('before chunking:',recipient)
            recipient = Web3.to_checksum_address(recipient)
            # print('after chunking:', recipient)
            balance_before_faucet = self.get_balance([recipient])[0]
            # 构造交易
            transaction = {
                'from': sender,
                'to': recipient,
                'value': amount,
                # 'gas': 21000,  # 基础的 gas 限制，用于简单的以太币转账
                # 'gasPrice': 500000000000,
                'gasPrice': gas_price,
                # 'nonce': self.web3.eth.get_transaction_count(sender),
                'chainId': self.chain_id
            }
            # 自动估算gas并增加20%缓冲
            estimated_gas = self.web3.eth.estimate_gas(transaction)
            transaction['gas'] = int(estimated_gas * 1.2)

            # 直接发送交易
            tx_hash = self.web3.eth.send_transaction(transaction)
            # 获取交易回执
            tx_receipt = self.web3.eth.wait_for_transaction_receipt(tx_hash)
            # 查询交易状态
            def wait_event_complete(timeout):
                for i in range(timeout):
                    time.sleep(1)
                    if self.get_balance([recipient])[0] - balance_before_faucet == amount:
                        # print('faucet succeed')
                        return 1
                return 0
            if wait_event_complete(10) == 0:
                print('faucet failed')
                return 0
            else:
                # print('faucet succeed')
                # print('gasprice:',self.get_transaction(tx_hash.hex())['gasPrice'])
                # print(f"当前区块号: {self.web3.eth.block_number}")
                return 1
                pass
            # print(f"Transaction Hash: {tx_hash.hex()}")
            # # print(f"Transaction Receipt: {tx_receipt}")




    def create_account(self,num=1):
        self.connect()
        account={}
        for i in range(num):
            new_account = self.web3.eth.account.create()
            address = new_account.address
            private_key = new_account.key.hex()  # 私钥以十六进制字符串表示
            # self.wallet_random[address] = private_key
            account[f'Account {i + 1}'] = {'address': address, 'private_key': private_key}
            # self.faucet([address], amount=100)
            # print(f"新地址: {address}")
            # print(f"私钥: {private_key}")
        return account

    def get_balance(self,addresses):
        self.connect()
        # web3 = Web3(Web3.HTTPProvider(self.rpc_url))
        balance_list=[]
        for address in addresses:
            balance = self.web3.eth.get_balance(address)
            balance_list.append(balance)
            balance_in_ether_recipient = self.web3.from_wei(balance, 'ether')
            # print(f"地址 {address} 的余额是: {balance_in_ether_recipient} ETH")
        return balance_list

    def get_contract(self,contract_abi,contract_address):
        self.connect()
        # web3 = Web3(Web3.HTTPProvider(self.rpc_url))
        # 假设已经获取到合约的 ABI 和地址
        contract_abi = json.load(open('./data/ABI/tornadocash_1_ABI.json'))
        contract_address = '0x47CE0C6eD5B0Ce3d3A51fdb1C52DC66a7c3c2936'  # 替换为实际的合约地址

        # 创建合约实例
        contract = self.web3.eth.contract(address=contract_address, abi=contract_abi)

        # 假设合约中有一个名为 levels 的视图函数
        result = contract.functions.currentRootIndex().call()
        print("函数返回值currentRootIndex:", result)

        # result = contract.functions.verifier().call()
        # print("函数返回值verifier:", result)
        result = contract.functions.nextIndex().call()
        print("函数返回值nextIndex:", result)

        balance = self.web3.eth.get_balance(contract_address)
        balance_contract_address = self.web3.from_wei(balance, 'ether')
        print(f"地址 contract_address 的余额是: {balance_contract_address} ETH")


    def get_transaction(self,transaction_hash):
        self.connect()
        try:
            # 查询交易详细信息
            transaction = self.web3.eth.get_transaction(transaction_hash)
            # 获取区块的时间戳
            block_number = transaction['blockNumber']
            block = self.web3.eth.get_block(block_number)
            timestamp = block['timestamp']
            # print(f"交易时间戳: {timestamp}")
            transction_dic={}
            transction_dic['hash']='0x'+transaction['hash'].hex()
            transction_dic['from']=transaction['from']
            transction_dic['to']=transaction['to']
            transction_dic['value']=transaction['value']
            transction_dic['gas']=transaction['gas']
            transction_dic['gasPrice']=transaction['gasPrice']
            transction_dic['nonce']=transaction['nonce']
            transction_dic['input']='0x'+transaction['input'].hex()
            transction_dic['timestamp']=timestamp
            transction_dic['blockNumber']=transaction['blockNumber']
            transction_dic['maxFeePerGas']=transaction['maxFeePerGas']
            transction_dic['maxPriorityFeePerGas']=transaction['maxPriorityFeePerGas']
            transction_dic['baseFeePerGas']=self.web3.eth.get_block(transaction['blockNumber'])['baseFeePerGas']

            return transction_dic
        except Exception as e:
            print(f"查询交易信息时出现错误: {e}")
            raise e



    def test(self,amount):
        self.connect()
        # web3 = Web3(Web3.HTTPProvider(self.rpc_url))
        print('balance:',self.web3.eth.get_balance(self.web3.eth.accounts[0]))
        print('num of accounts:',len(self.web3.eth.accounts))
        for sender_i in range(len(self.web3.eth.accounts)):
            print(self.web3.eth.accounts[sender_i])
            print(type(self.web3.eth.get_balance(self.web3.eth.accounts[sender_i])))
            if int(self.web3.eth.get_balance(self.web3.eth.accounts[sender_i])) > self.web3.to_wei(amount, 'ether'):
                sender = self.web3.eth.accounts[sender_i]
                print('the oeder of sender is:',sender_i,'the address is:',sender)
                break
            if sender_i==len(self.web3.eth.accounts):
                print('no enough balance')
                return 0


    def test2(self):
        self.connect()
        # 使用web3生成一个私钥和对应的地址
        private_key = self.web3.eth.account.create().key.hex()  # 生成私钥
        address = self.web3.eth.account.from_key(private_key).address  # 生成地址
        print(f"私钥: 0x{private_key}")
        print(f"地址: 0x{address}")






# HH=Hardhat(rpc_url = "http://127.0.0.1:8545" )
#print(HH.get_balance(['0x9a0Bf5a937710593e457b013b59E51F04B16a261']))
# HH.faucet(['0xa68509D288878fd683Ba2966E1e0370FA323D76E'],amount=1)
# HH.get_balance(['0xFa51f938468b427f0eCbdCc339E12f74A6e71D7e'])
# wallet_save_path='../data/wallet/'+'wallet'+f"{202:08d}"+'.json'
# HH.create_wallet(wallet_save_path=wallet_save_path)


# HH=Hardhat(rpc_url = "http://127.0.0.1:8545" )
# print(HH.get_transaction('0xf8b874e7311692ed24ee911db64567b4a421894cf69e349903472d7ad1edc15d'))
# print(HH.get_transaction('0x9dbedab10fa384d235557f5a6bb8dade42c86356a68b66015e4970f2db04c817'))
# print(HH.get_transaction('0xbaa9e23b45036036e9a69a4cf621a148fde6d881cda77cb1f0582c647a21321e'))
# print(HH.get_transaction('0x7c90bf05845446ae7c6b8c96f44acfd64183b7161c587b672f61bf5dd9991544'))
# print(HH.get_transaction('0x13e912eee2cad257e3a4d3d82bd2c6bc5cc1930d05bf3a3880ff215960ef170c'))



# HH=Hardhat(rpc_url = "http://172.16.108.234:18545" )
# print(f"当前 Gas Price: {Web3(Web3.HTTPProvider('http://172.16.108.234:18545')).eth.gas_price} wei")
# print(f"当前 base Gas Price: {Web3(Web3.HTTPProvider('http://172.16.108.234:18545')).eth.get_block(22013082)['baseFeePerGas']} wei")
# print(HH.get_transaction('0xcc4468436acd1f8ee9ae0a5d6bade4d35d403367094edcc67015638922a4cf09'))
# print(f"当前 base Gas Price: {Web3(Web3.HTTPProvider('http://172.16.108.234:18545')).eth.get_block(17453074)['baseFeePerGas']} wei")
# print(HH.get_transaction('0x1e337c6caff31308e4eaeca51904c79389f90c312b4ef71448bba183513c69b9'))
# print(f"当前 base Gas Price: {Web3(Web3.HTTPProvider('http://172.16.108.234:18545')).eth.get_block(17428967)['baseFeePerGas']} wei")
# print(HH.get_transaction('0x1a39d3cb066988cfa8330b0edd0afb06d48a2a4408b4346c8c49b28fba8c7afc'))
# print(f"当前 base Gas Price: {Web3(Web3.HTTPProvider('http://172.16.108.234:18545')).eth.get_block(17375496)['baseFeePerGas']} wei")
# print(HH.get_transaction('0xf1a4e89afcdfea38da75b8834c4ce539daed8fcba3228b9f39bb40a6885123b6'))
# print(f"当前 base Gas Price: {Web3(Web3.HTTPProvider('http://172.16.108.234:18545')).eth.get_block(16613161)['baseFeePerGas']} wei")
# print(HH.get_transaction('0x6a334abda674ec5430d0b734d7ba0f706dae5ce287cf0f4122436d720800620d'))



# HH=Hardhat(rpc_url = "http://172.16.108.234:18545" )
# print(f"当前 Gas Price: {Web3(Web3.HTTPProvider('http://172.16.108.234:18545')).eth.gas_price} wei")
# print(f"当前 base Gas Price: {Web3(Web3.HTTPProvider('http://172.16.108.234:18545')).eth.get_block(22013082)['baseFeePerGas']} wei")
# print(HH.get_transaction('0xbb8041b1fa71623d607bfe50baae547f371cbcadd0890e0982f53311a2f8fb05'))
# print(f"当前 base Gas Price: {Web3(Web3.HTTPProvider('http://172.16.108.234:18545')).eth.get_block(17453074)['baseFeePerGas']} wei")
# print(HH.get_transaction('0x373feadeaebedd8044364eb24f44c50c821f6764bdf0b312314ff499b0183061'))

# HH.faucet(['0x47CE0C6eD5B0Ce3d3A51fdb1C52DC66a7c3c2936'])














