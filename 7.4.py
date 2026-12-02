"""
用于代理

本机ip地址
183.162.107.251  --->  203.10.99.34

"""
import requests
#url地址
url = "https://cn.bing.com/search?"
# 请求头
headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36"
}

# 查询参数 ：迪丽热巴
params = {
    "q":"python"
}
#代理配置
#站大爷
#快代理
proxier ={
    "https": "101.37.23.47:21056"
}
# 发送请求
try:
    response = requests.request("GET", url, headers=headers, params=params, proxies=proxier)
    response.encoding = "utf-8"
    print(f"状态码：{response.status_code}")
    print(response.text[:500])
except requests.exceptions.ProxyError:
    print(f"代理不可用！")
except requests.exceptions.ConnectionError:
    print("链接代理超时")
except Exception as e :
    print(f"其他异常{e}")