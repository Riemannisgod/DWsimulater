import time
from myclass.classHardhat import Hardhat
import multiprocessing
from web3 import Web3



def create_account(process_id,wallet_list):
    w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

    HH = Hardhat(rpc_url="http://127.0.0.1:8545")
    # HH = Hardhat(rpc_url="http://127.0.0.1:8546")
    # wallet_list=['./data/wallet/'+'wallet'+f"{num:08d}"+'.json' for num in range(1,100_000)]
    print(f'processid: {process_id} , totlal wallet number:',len(wallet_list))
    # 按照wallet_list的顺序给钱包充钱
    for wallet_path in wallet_list:
        # time.sleep(10)
        HH.create_wallet(wallet_path)
        print('creating wallet:',wallet_path)
        print(f"baseFeePerGas: {w3.eth.get_block('latest')['baseFeePerGas']}")
        # 输出当前交易的gasprice
        # print('gasprice :',w3.eth.gas_price)
        # print(f"当前 base Gas Price: {Web3(Web3.HTTPProvider('http://172.16.108.234:18545')).eth.get_block('latest')['baseFeePerGas']} wei")


def test():
    processe_num=10
    wallet_num=10_000
    wallet_save_paths=['./data/wallet/'+'wallet'+f"{num:08d}"+'.json' for num in range(0,wallet_num)]
    arg=[(i,[]) for i in range(processe_num)]
    # 遍历所有钱包路径，根据索引分配给对应的进程
    for idx, path in enumerate(wallet_save_paths):
        process_id = idx % processe_num
        # 将path插入arg[process_id]元组中的第二个元素，即列表中
        arg[process_id][1].append(path)

    start_time=time.time()
    processes = []
    for process_id,wallet_save_path in arg:
        p = multiprocessing.Process(target=create_account, args=(process_id,wallet_save_path))
        processes.append(p)
        p.start()
    for p in processes:
        p.join()
    time_coat=time.time()-start_time
    print(f'time cost {time_coat}')





if __name__ == "__main__":
    test()


# 产生了2,544 个文件文之后就断开连接了    block 20002778  20002785



