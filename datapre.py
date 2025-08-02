
import os
import json
import csv
import time
from datetime import datetime


def clean_wallet_data():
    wallet_dir = './data/wallet6/'
    wallet_list = os.listdir(wallet_dir)
    
    for wallet_file in wallet_list:
        if not wallet_file.endswith('.json'):
            os.remove(os.path.join(wallet_dir, wallet_file))
            # print(f"已删除非JSON文件: {wallet_file}")

    print("清理完成，所有非JSON文件已删除。")           




def process_wallet_file(file_path, index_counter):
    """处理单个钱包文件，返回交易记录列表和新的索引值"""
    transactions = []
    with open(file_path, 'r') as f:
        wallet_data = json.load(f)

    # # 遍历每个账户直到找到有一个账户的deposit记录为空，withdraw为空，并且balance不为0的账户，那么这个账户的address就是from地址
    # for account_name, account_data in wallet_data["account"].items():
    #     if (account_data["activity"]["deposit"] == []
    #             and account_data["activity"]["withdraw"] == []
    #             and account_data["balance"] != 0):
    #         from_address = account_data["address"]
    #         break
    #     else:
    #         print(f'wallet {file_path} canot find withdraw sender')
    #         return 0

    # 遍历每个账户
    for account_name, account_data in wallet_data["account"].items():
        address = account_data["address"]
        activities = account_data["activity"]

        # 处理存款记录
        for deposit in activities["deposit"]:
            transactions.append({
                "Index": index_counter,
                "Txhash": deposit.get("hash", ""),
                "UnixTimestamp": deposit.get("timestamp", 0),
                "DateTime": datetime.fromtimestamp(deposit.get("timestamp", 0)).strftime("%Y-%m-%d %H:%M:%S"),
                "From": deposit.get("from", ""),
                "To": deposit.get("to", ""),
                # Value_IN要使用ETH为单位
                "Value_IN": deposit.get("value", 0) / 1e18,
                # "Value_IN": deposit.get("value", 0),
                "Value_OUT": 0,
                "Method": "Deposit",
                "GasPrice": float(deposit.get("gasPrice", 0))
            })
            index_counter += 1

        # 处理取款记录
        for withdraw in activities["withdraw"]:
            transactions.append({
                "Index": index_counter,
                "Txhash": withdraw.get("hash", ""),
                "UnixTimestamp": withdraw.get("timestamp", 0),
                "DateTime": datetime.fromtimestamp(withdraw.get("timestamp", 0)).strftime("%Y-%m-%d %H:%M:%S"),
                # "From": address,
                "From": withdraw.get("from", ""),
                "To":withdraw.get("to", ""),
                "Value_IN":withdraw.get("value", 0) / 1e18,
                "Value_OUT":0 ,
                "Method": "Withdraw",
                "GasPrice": float(withdraw.get("gasPrice", 0))
            })
            index_counter += 1

    return transactions, index_counter


def process_all_wallet_file():
    wallet_folder = "./data/wallet6"  # 钱包文件夹路径
    output_csv = "../../mixbroker/MixBroker/Dataset/Graph/ETH_made.csv"  # 输出 CSV 路径
    index_counter = 0  # 交易索引计数器
    all_transactions = []
    # 定义 CSV 表头
    CSV_HEADER = [
        "Index", "Txhash", "UnixTimestamp", "DateTime",
        "From", "To", "Value_IN", "Value_OUT", "Method", "GasPrice"
    ]
    # 遍历文件夹中的所有 JSON 文件
    for filename in os.listdir(wallet_folder):
        if filename.endswith(".json"):
            file_path = os.path.join(wallet_folder, filename)
            # print(f"Processing {file_path}...")
            transactions, index_counter = process_wallet_file(file_path, index_counter)
            all_transactions.extend(transactions)

    # 写入 CSV 文件
    with open(output_csv, 'w', newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=CSV_HEADER)
        writer.writeheader()
        for tx in all_transactions:
            writer.writerow(tx)

    print(f"成功汇总 {len(all_transactions)} 条交易记录到 {output_csv}")


def get_address_pairs():
    CSV_HEADER =['','Sender','Receiver']
    wallet_folder = "./data/wallet6"  # 钱包文件夹路径
    output_csv = "../../mixbroker/MixBroker/Dataset/Graph/ens_edge_made.csv"  # 输出 CSV 路径
    all_transactions = []
    for filename in os.listdir(wallet_folder):
        if filename.endswith(".json"):
            file_path = os.path.join(wallet_folder, filename)
            with open(file_path, 'r') as f:
                wallet_data = json.load(f)
            deposit,withdraw='',''
            # 遍历钱包的账户直到找到一个deposit不为空的账户
            for account_name, account_data in wallet_data["account"].items():
                if account_data["activity"]["deposit"] != []:
                    deposit=account_data["address"]
                    break
            for account_name, account_data in wallet_data["account"].items():
                if account_data["activity"]["withdraw"] != []:
                    withdraw=account_data["address"]
                    break
            if deposit!='' and withdraw!='':
                all_transactions.append({'Sender':deposit,'Receiver':withdraw})
    with open(output_csv, 'w', newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=CSV_HEADER)
        writer.writeheader()
        for idx, tx in enumerate(all_transactions):
            # 在每行数据前添加索引（从0开始）
            row_data = {'': idx, 'Sender': tx['Sender'], 'Receiver': tx['Receiver']}
            writer.writerow(row_data)
    print(f"成功汇总 {len(all_transactions)} 条交易记录到 {output_csv}")



if __name__ == "__main__":
    # clean_wallet_data()
    process_all_wallet_file()
    # get_address_pairs()









