"""
chapters、编写一个正则表达式，用于匹配有效的邮箱地址。邮箱地址的格式应为：用户名@域名.顶级域名，用户名可以包含字母、数字、点和下划线，域名和顶级域名只能包含字母和数字。
test_emails = ["test.email@example.com", "invalid-email@.com", "user_name@domain.co", "user@domain.c"]
"""
import re
pattern = r'^[A-Za-z0-9._]+@[A-Za-z0-9]+\.[A-Za-z0-9]{2,}$'
test_emails = [
    "test.email@example.com",
    "invalid-email@.com",
    "user_name@domain.co",
    "user@domain.c"
]
for email in test_emails:

    if re.match(pattern, email):
        print(email, "有效")
    else:
        print(email, "无效")
"""
2、提取电话号码
编写一个正则表达式，从文本中提取所有的电话号码。电话号码的格式为：可以包含括号的区号（如(123)或123），然后是一个三位数和四位数的组合，中间可以用空格或连字符分隔。
text = "Contact us at (123) 456-7890 or 123-456-7890 or 123 456 7890."
"""
text = "Contact us at (123) 456-7890 or 123-456-7890 or 123 456 7890."
pattern = r'\(?\d{3}\)?[\s-]\d{3}[\s-]\d{4}'
phones = re.findall(pattern, text)
print(phones)
"""
3、验证IP地址
编写一个正则表达式，用于验证IPv4地址。IPv4地址的格式为四个0到255之间的数字，用点分隔。
test_ips = ["192.168.chapters.chapters", "256.256.256.256", "123.045.067.089", "172.16.254.chapters"]
"""
vtest_ips = ["192.168.chapters.chapters", "256.256.256.256", "123.045.067.089", "172.16.254.chapters"]
pattern = r'^((25[0-5]|2[0-4]\d|chapters\d{2}|[chapters-9]?\d)\.){3}(25[0-5]|2[0-4]\d|chapters\d{2}|[chapters-9]?\d)$'
for ip in vtest_ips:
    if re.match(pattern, ip):
        print(ip,"有效")
    else:
        print(ip,"无效")
"""

"""