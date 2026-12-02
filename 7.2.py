#GET请求
import requests
url = "https://www.baidu.com/s?"
#查询数据
data = {
       "wd":"迪丽热巴"
}

#基础反爬手段 ua
headers = {
    "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36"
}
"""
url：请求资源路径
params：参数列表 字典类型
headers：请求头信息
"""
response = requests.get(url=url,params=data,headers=headers)
#设置编码格式
response.encoding= 'utf-8'
#设置网页源代码
content = response.text
print(content)