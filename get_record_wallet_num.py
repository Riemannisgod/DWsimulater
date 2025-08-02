import os
import json




def check_wallet_for_deposits(wallet_data: dict,deposit=1) -> bool:
    """
    检查钱包数据中是否存在存款记录

    参数:
        wallet_data (dict): 钱包 JSON 解析后的字典数据

    返回:
        bool: 如果任意账户存在存款记录返回 True，否则返回 False
    """
    accounts = wallet_data.get('account', {})

    for account_name, account_data in accounts.items():
        activity = account_data.get('activity', {})
        deposits = activity.get('deposit', [])
        withdraws = activity.get('withdraw', [])
        if deposit:
            if len(deposits) > 0:
                # print(f"在账户 '{account_name}' 中找到 {len(deposits)} 条存款记录")
                return True
        else:
            if len(withdraws) > 0:
                # print(f"在账户 '{account_name}' 中找到 {len(deposits)} 条存款记录")
                return True
    # print("钱包中未找到任何存款记录")
    return False

def get_deposit_wallet_num():
    record_wallet_num=0
    # 从文件加载钱包数据（示例）
    # 读取‘./wallet/’文件夹下所有尾缀为json的文件
    wallet_list=os.listdir('./data/wallet/')
    wallet_list=[i for i in wallet_list if i.endswith('.json')]
    for wallet_path in wallet_list:
        with open(os.path.join('./data/wallet/', wallet_path), 'r') as f:
            wallet_data = json.load(f)
        has_deposits = check_wallet_for_deposits(wallet_data)
        # print(f"检查结果: {'有存款记录' if has_deposits else '无存款记录'}")
        if has_deposits:
            record_wallet_num+=1
    print(f'有存款记录的钱包数量为: {record_wallet_num}')

def get_withdraw_wallet_num():
    record_wallet_num=0
    # 从文件加载钱包数据（示例）
    # 读取‘./wallet/’文件夹下所有尾缀为json的文件
    wallet_list=os.listdir('./data/wallet/')
    wallet_list=[i for i in wallet_list if i.endswith('.json')]
    for wallet_path in wallet_list:
        with open(os.path.join('./data/wallet/', wallet_path), 'r') as f:
            wallet_data = json.load(f)
        has_withdraws = check_wallet_for_deposits(wallet_data,deposit=0)
        # print(f"检查结果: {'有存款记录' if has_deposits else '无存款记录'}")
        if has_withdraws:
            record_wallet_num+=1
    print(f'有取款记录的钱包数量为: {record_wallet_num}')




# 示例用法
if __name__ == "__main__":
    # get_deposit_wallet_num()
    get_withdraw_wallet_num()




