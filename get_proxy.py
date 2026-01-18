#!/usr/bin/env Python
# -*- coding: utf-8 -*-

"""
使用requests请求代理服务器
请求http和https网页均适用
"""

import requests

def get_proxy():
    # 提取代理API接口，获取1个代理IP
    api_url = "https://dps.kdlapi.com/api/getdps/?secret_id=ognjlp5dq9pe6n487vji&signature=eowt191fcvdy7lepm3zodu02sm7bgnxo&num=1&pt=1&sep=1"

    # 获取API接口返回的代理IP
    proxy_ip = requests.get(api_url).text
    print(proxy_ip)
    # 用户名密码认证(私密代理/独享代理)
    username = "d2333903153"
    password = "8x8i2qfv"
    proxies = {
        "http": "HTTP://%(user)s:%(pwd)s@%(proxy)s/" % {"user": username, "pwd": password, "proxy": proxy_ip},
        "https": "HTTP://%(user)s:%(pwd)s@%(proxy)s/" % {"user": username, "pwd": password, "proxy": proxy_ip}
    }
    # 白名单方式（需提前设置白名单）
    # proxies = {
    #     "http": "http://%(proxy)s/" % {"proxy": proxy_ip},
    #     "https": "http://%(proxy)s/" % {"proxy": proxy_ip}
    # }

    # 要访问的目标网页
    # target_url = "https://dev.kdlapi.com/testproxy"
    # target_url = "https://www.baidu.com"
    target_url = "https://bj.lianjia.com/zufang/pg6rco31/#contentList"
    headers = {
        'Accept': 'image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control': 'no-cache',
        'Connection': 'keep-alive',
        'Pragma': 'no-cache',
        'Sec-Fetch-Dest': 'image',
        'Sec-Fetch-Mode': 'no-cors',
        'Sec-Fetch-Site': 'same-site',
        'sec-ch-ua': '"Microsoft Edge";v="131", "Chromium";v="131", "Not_A Brand";v="24"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        "cookie": "lianjia_uuid=2c749508-155a-4ead-8510-7464da12f86f; Hm_lvt_46bf127ac9b856df503ec2dbf942b67e=1735627228; HMACCOUNT=46D275A68A85FAE8; _jzqc=1; crosSdkDT2019DeviceId=-d08p8o-8pbec2-s5upm7ztjh6lydi-uulq5zchj; _ga=GA1.2.1470663261.1735627253; _gid=GA1.2.1828399411.1735627253; _ga_654P0WDKYN=GS1.2.1735627254.1.0.1735627254.0.0.0; _ga_6F76ZVFRYC=GS1.2.1735627258.1.0.1735627258.0.0.0; _ga_RCTBRFLNVS=GS1.2.1735627266.1.0.1735627266.0.0.0; ftkrc_=e86054e9-5792-4c8e-9ad1-e165d9d54d52; lfrc_=38818ed2-0682-4f60-a449-9eeb31c12580; login_ucid=2000000461200420; lianjia_token=2.00138d51954591605d022078a4f412c27b; lianjia_token_secure=2.00138d51954591605d022078a4f412c27b; security_ticket=kgauIX5852Lg3gF4zmR/j4KDsaDr0D8p9rz6pKFbfnuzyFzbpY3CfSEH3i3uTPiwzmklLizzzEg82PAHzYmtxYk+CU2UVdqeGRUlBY4A5NI4CZFXUkGwn+gC08KaTAKeRdrsE8eRM1FC+tqZuV7Tz5C8bJf8D3+xPBSeelgcTbc=; select_city=110000; lianjia_ssid=7b2dcc0e-4be3-4782-a351-cb30f7f2eda8; Hm_lpvt_46bf127ac9b856df503ec2dbf942b67e=1735718930; _jzqa=1.3029798254220410400.1735627230.1735631079.1735718930.3; _jzqx=1.1735627230.1735718930.3.jzqsr=cn%2Ebing%2Ecom|jzqct=/.jzqsr=cn%2Ebing%2Ecom|jzqct=/; _jzqckmp=1; sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%221941b71cc8b61a-0ad3fae11a79a8-4c657b58-1474560-1941b71cc8c13b0%22%2C%22%24device_id%22%3A%221941b71cc8b61a-0ad3fae11a79a8-4c657b58-1474560-1941b71cc8c13b0%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E8%87%AA%E7%84%B6%E6%90%9C%E7%B4%A2%E6%B5%81%E9%87%8F%22%2C%22%24latest_referrer%22%3A%22https%3A%2F%2Fcn.bing.com%2F%22%2C%22%24latest_referrer_host%22%3A%22cn.bing.com%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC%22%7D%7D; _ga_KJTRWRHDL1=GS1.2.1735718941.3.0.1735718941.0.0.0; _ga_QJN1VP0CMS=GS1.2.1735718941.3.0.1735718941.0.0.0; hip=qDu6bzi8Ji5kwY4m_0dWaO8IfTUZ03fEW_hKw-f90MqE181egzIW_JkulNT0sIss3o_gsqjtCIhGd2D-2QD_MjYj9PpyVkxspWEFJRJAeBlWhAx9Oa7X2B7v04zBZzVvqZVdX-jc2fTTmKMpnF-sp4s0oInIrHkQ2TAuYyCCULUcTPPv49yv68ANfA%3D%3D"
    }
    #
    # # 使用代理IP发送请求
    # response = requests.get(target_url, proxies=proxies, headers=headers, timeout=5)
    #
    # # 获取页面内容
    # if response.status_code == 200:
    #     response.encoding = 'utf-8'
    #     print(response.text)

    return proxies

if __name__ == '__main__':
    get_proxy()