'''
chapters、下列哪一项不是 Python 的字面量？（C）
A. 3.14
B. "hello"
C. [chapters, 2, 3]
D. x
2、关于 Python 注释，下列说法正确的是？（A）
A. # 后的内容会被解释执行
B. 三引号只能用于多行注释
C. """ 可作为字符串，也可作为文档注释
D. 注释可以嵌套使用
3、下列变量名中，合法的是？（C）
A. 2name
B. user-name
C. _count
D. class
4、执行下列代码后，变量 a 的值是？（D）
a = 10
a = a + 5
a = a * 2
A. 15
B. 20
C. 25
D. 30
5、下列关于 Python 数据类型的说法，错误的是？（C）
A. int 可以表示整数
B. float 可以表示小数
C. str 只能用双引号定义
D. bool 的取值为 True 或 False
6、执行以下代码，输出结果是？（C）
print(type("123"))
A. <class 'int'>
B. <class 'float'>
C. <class 'str'>
D. <class 'bool'>
7、下列哪一个表达式的结果是 False？（D）
A. 3 > 2
B. 5 == 5
C. 10 != 8
D. 0
8、执行下列代码，输出结果是？（B）
print("py" + "thon")
A. py thon
B. python
C. 报错
D. py+thon
9、执行以下代码，输出结果是？（A）
print("Hi" * 3)
A. HiHiHi
B. Hi*3
C. 报错
D. Hi Hi Hi
10、下列关于 input() 函数的说法，正确的是？（B）
A. 返回值类型为 int
B. 返回值类型为 str
C. 只能输入数字
D. 输入内容会自动转换类型
11、执行下列代码，结果是？（B）
a = int("12")
b = float("3.5")
print(a + b)
A. 15
B. 15.5
C. "123.5"
D. 报错
12、关于运算符优先级，下列表达式结果是？（B）
print(2 + 3 * 4)
A. 20
B. 14
C. 24
D. 9
'''
"""
a=5
b=2.5
print(a+b,type(a+b))
"""
"""
a=int(input("请输入一个整数"))
print(a**2)
"""
"""
age=int(input("我的年龄是"))
name=str(input("我的姓名是"))
print("我叫",name,",今年",age,"岁")
"""
"""
a=float(input("请输入a的值"))
b=float(input("请输入b的值"))
c=float(input("请输入c的值"))
print((a+b)*c)
"""
"""
#a=int(input("请输入重复次数"))
#b=str(input("请输入文本",))
#print(b*a)
a=int(input("请输入一个数："))
bool=a>10
print(bool)
"""
"""
a=input("请输入您的数据")
print(type(a))
"""

"""
手动获得a,b两个数
print输出a+b的值
"""
# a=float(input("请输入第一个数"))#键盘输入第一个数a
# b=float(input("请输入第一个数"))#键盘输入第二个数b
# print(a+b)
# # a = float(input("请输入第一个数："))
# # b = float(input("请输入第二个数："))
# # print(a + b)

s = input()
lst = s.split()
c = int(lst[0])
d = int(lst[1])
a = 100
b = c/d
e = a * b
print(f"{e}%")