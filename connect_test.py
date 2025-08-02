from web3 import Web3





def connect_test():
    # 连接到本地运行的 Foundry 测试链
    w3 = Web3(Web3.HTTPProvider("http://localhost:8545"))

    # 验证连接
    if w3.is_connected():
        print(f"已连接到链 ID: {w3.eth.chain_id}")
        print(f"当前区块号: {w3.eth.block_number}")
        print(f"当前 Gas Price: {w3.eth.gas_price} wei")
    else:
        print("连接失败")

def test02():

    w3 = Web3(Web3.HTTPProvider('http://127.0.0.1:8545'))

    # 指定区块号
    block_number = 22013082
    try:
        # 获取区块信息，包括所有交易哈希
        block = w3.eth.get_block(block_number, full_transactions=True)
        
        # 检查区块是否存在
        if not block:
            print(f"区块 {block_number} 不存在")
        else:
            print(f"成功获取区块 {block_number}，包含 {len(block.transactions)} 笔交易")
            
            # 遍历区块中的每笔交易
            for tx in block.transactions:
                # 仅处理 EIP-1559 类型的交易（有 maxPriorityFeePerGas 字段）
                if "maxPriorityFeePerGas" in tx:
                    tx_hash = tx["hash"].hex()
                    priority_fee = tx["maxPriorityFeePerGas"]
                    priority_fee_gwei = w3.from_wei(priority_fee, "gwei")
                    
                    print(f"交易哈希: {tx_hash[:10]}...")
                    print(f"Max Priority Fee: {priority_fee_gwei} Gwei")
                    print("-" * 40)
                else:
                    print(f"交易 {tx['hash'].hex()[:10]}... 是 Legacy 类型，不包含 maxPriorityFeePerGas")
            
            print(f"区块 {block_number} 的 Base Fee: {w3.from_wei(block['baseFeePerGas'], 'gwei')} Gwei")

    except Exception as e:
        print(f"查询出错: {e}")


if __name__ == "__main__":
    connect_test()


