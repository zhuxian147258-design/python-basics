"""
解析器---Xpath

https://www.dytt8899.com/
体验正则表达式

"""
import re

import requests
url = "https://www.dytt8899.com/"

#发送get请求
response = requests.get(url)

#设置编码格式
response.encoding = 'gb2312'
# 获取网页源代码
# print(response.text)
