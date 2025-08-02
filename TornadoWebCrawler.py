# import requests
# import json
#
# # headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)"
# #                          " Chrome/134.0.0.0 Safari/537.36",
# #            "cookies" : 'BIDUPSID=ED08A8E8AFE1EE87EE6457F71598E269; PSTM=1737170664; BD_UPN=12314753; BAIDUID=72C259414910F4612E09009A29894F7C:FG=1; H_WISE_SIDS_BFESS=60278_61027_60853_61555_61693_61736_61782_61786_61834_61881_61901_61986; MAWEBCUID=web_pFItkISiPmVoMgILwVFQKEpgGYMGfZhxWwIIgpASmhDRudqSMX; BDORZ=B490B5EBF6F3CD402E515D22BCDA1598; H_PS_PSSID=60278_61027_62231_62325_62337_62346_62427_62474_62496_62457_62454_62453_62450_62590_62638_62673_62619; H_WISE_SIDS=60278_61027_62231_62325_62337_62346_62427_62474_62496_62457_62454_62453_62450_62590_62638_62673_62619; BAIDUID_BFESS=72C259414910F4612E09009A29894F7C:FG=1; BD_CK_SAM=1; PSINO=7; delPer=0; log_guid=60899cf3406967eb9fcf6c0fd8811ce2; log_first_time=1742629641698; log_last_time=1742629641698; COOKIE_SESSION=17425_0_8_9_7_20_0_0_8_6_1_1_313870_0_0_0_1742527037_0_1742629641%7C9%2335703_3_1737206382%7C2; BA_HECTOR=0l0la58k2kal85a081a12l2k0asj401jtsqoa23; ZFY=oZ4Nd9AXgaThFDhEcksKt:AtwqD6VNDX1AId3aOa7Swc:C; H_PS_645EC=026cme05mgxG3FBexCYK4GSLUs0On6662gYtXsyLzw0XNKf%2FLerpEshIcFc; BDSVRTM=359'
# # }
#
#
# headers = {
#     # "accept":"*/*",
#     # "accept-encoding":"gzip, deflate, br, zstd",
#     # "accept-language":"zh-CN,zh;q=0.9,zh-TW;q=0.8,en;q=0.7",
#     # "connection":"keep-alive",
#     # "host":"play.modujx12.com",
#     # "origin":"https://jiexi.modujx01.com",
#     # "referer":"https://jiexi.modujx01.com/",
#     # "sec-ch-ua":"Chromium";v="134", "Not:A-Brand";v="24", "Google Chrome";v="134",
#     # "sec-ch-ua-mobile":"?0",
#     # "sec-ch-ua-platform":"Windows",
#     # "sec-fetch-dest":"empty",
#     # "sec-fetch-mode":"cors",
#     # "sec-fetch-site":"cross-site",
#     "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36"
# }
#
#
#
# url = 'https://play.modujx12.com/20240704/jwrqpuBZ/2000kb/hls/LVaY6c6j.jpg'
#
# data = {
# "ie": 'utf-8',
# "f": 8,
# "rsv_bp": 1,
# "rsv_idx": 1,
# "tn": "baidu",
# "wd": "中山大学",
# "fenlei": 256,
# "oq": '%E5%8C%BA%E5%9D%97%E9%93%BE',
# "rsv_pq": "dd1cb3a901538b8d",
# "rsv_t": '9819rJmgfi8dOpFwIE0fvCODeAVzhUZInCRGEOWtVhl1gBaQ3koXSRPJtTc',
# "rqlang": "cn",
# "rsv_enter": 1,
# "rsv_dl": "tb",
# "rsv_btype": "t",
# "inputT": 1654,
# "rsv_sug3": 93,
# "rsv_sug1": 38,
# "rsv_sug7": 101,
# "rsv_sug2": 0,
# "rsv_sug4": 2573,
# "rsv_sug": 1
# }
#
# res = requests.get(url, headers=headers)
# # res = requests.post(url, headers=headers, data=data)
# # print(res.status_code)
#
# # response = requests.get(url,timeout=0.00001, headers=headers, data=data)
# # print(response.status_code)
#
# with open('./response/LVaY6c6j.ts','wb') as f:
#     f.write(res.content)
# #
# # print(res.status_code)
#
# # # 返回的是json字符串 需要在进行转换为字典
# # data = json.loads(res.content.decode('UTF-8'))
# # # print(type(data))
# # print(data)
# # print(data['content']['out'])