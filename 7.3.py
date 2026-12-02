"""
POST请求
百度翻译
"""
import requests
import json
url = "https://fanyi.baidu.com/sug"
headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36"

}
# 要翻译的单词

data = {
    "kw":"蜘蛛"
}

#发送post请求
response = requests.post(url=url,data=data,headers=headers)
#获取网页源代码
content = response.text
print(content)

#使用json解析源代码
ojb = json.loads(content)
print(ojb)