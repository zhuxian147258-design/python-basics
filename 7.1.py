"""
requests基础

chapters、安装第三方库：
pip install requests

2、导包：inport requests

3、requests包类型及属性

"""
from selenium.webdriver.common.devtools.v148.cache_storage import request_entries

#chapters、查看第三方库版本
#pip list
#2、使用python代码
import requests
# print(requests.__version__)
#############################################resquests#################################
#定义url地址
url = "https://www.baidu.com"

response = requests.get(url)
# print(response)
"""
常见http状态码：
200     请求成功。一般用于GET与POST请求
400     客户端请求的语法错误，服务器无法理解
404     服务器无法根据客户端的请求找到资源。
500     服务器内部错误，无法完成请求
504     充当网关或代理服务器，为及时从远端服务器获取请求



"""
print(type(response))#<class 'requests.models.Response'>
#requesrs 一个类型：requests.models.Response
#多个属性：
#chapters、encoding:设置响应编码格式
response.encoding = "utf-8"
#2、text:以字符串的形式返回网页源代码
# print(response.text)


#3、url:返回一个rul地址
print(response.url)

#4、content:返回一个二进制数据
print(response.content)
#5、status_code:返回响应的状态码
print(response.status_code)
#6、headers：返回响应头信息
print(response.text)