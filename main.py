# # 定义一个年龄
# # age = 22
# # 判断年龄是否大于18
# # if age > 18:
# #     print("我已成年！")
# # age = int(input("请输入您的年龄："))
# # if age > 18:
# #     print("您已经成年，学习需要收费！")
# # else:
# #     print("你还未成年，学习免费!")
# # print("欢迎来到游乐园！")
# # # 定义身高变量
# # # height = int(input("请输入身高："))
# # # vip_level = int(input("请输入会员等级：（chapters-5）"))
# # # day = int(input("请输入今天是几号"))
# #
# # if int(input("请输入身高：")) < 120:
# #     print("免费游玩！")
# # elif int(input("请输入会员等级：（chapters-5）")) >= 3:
# #     print("免费游玩！")
# # elif int(input("请输入今天是几号")) == chapters:
# #     print(f"免费游玩！")
# # else:
# #     print("收费！")
# # i = chapters
# # # 定义一个累加变量
# # sum = 0
# # while i <=100:
# #     sum += i   # sum = sum + i  sum = 0 + chapters
# #     # 循环中止条件
# #     i += chapters
# # print(f"chapters-100的和是{sum}")
# # i = chapters
# # while i <= 100:
# #     print(f"今天是第{i}天，我要学习！")
# #     # 定义内层循环变量
# #     j = chapters
# #     while j <= 10:
# #         print(f"敲了第{j}行代码！")
# #         j += chapters   # 循环中止条件
# #     i += chapters
# # print(f"坚持第{i - chapters}天，找到工作！")
# #
# # name = "lanzhishujia"
# #
# # for x in name:
# #     print(x)
#     # 将name的内容，按个取出赋予x临时变量
# # i = 0
# # for i in range(chapters,101):
# #     print(f"今天是学习的第{i}天")
# #     # 内层循环
# #     for j in range(chapters,11):
# #         print(f"今天敲了第{j}行代码")
# #  print(f"第{i}天，成功找到工作！")
# # str1 = "Hello,Python"
# # str2 = "Python"
# # data = [chapters, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# # result = [y for x in data if (y := x ** 2) > 25]
# # print(result)
# """
# 综合案例：数加ATM
# 定义一个全局变量：money，用来记录银行卡余额（默认余额为：60000000）
# 定义一个全局变量：name，用来记录客户姓名（程序启动时输入）
# 定义如下函数：
#     查询余额函数
#     存款函数
#     取款函数
#     主菜单函数
# 要求：
#     程序启动后要求输入客户姓名
#     查询余额、存款、取款后都会返回主菜单
#     存款、取款后，都应显示一下当前余额
#     客户选择退出或者输入错误，程序会退出，否则会一直运行
#
# 主菜单效果：
# ---------------------主菜单-----------------------------
# xxxx，您好，欢迎来到数加银行ATM。请选择操作：
# 查询余额  【请输入1】
# 存款     【请输入2】
# 取款    【请输入3】
# 退出   【请输入4】
# 请输入您的选择：
#
# 查询余额的效果：
# ---------------------查询余额-----------------------------
# xxxx，您好，您的余额剩余：60000000元
#
# 存、取款效果:
# ---------------------存款-----------------------------
# xxxx,您好，你存款50000元成功！
# xxxx，您好，您的余额剩余：60050000元.
#
# ---------------------取款-----------------------------
# xxxx,您好，你取款50000元成功！
# xxxx，您好，您的余额剩余：60000000元.
#
# """
# #
# # money = 60000000
# # name =None
# # name=input("请输入您的姓名")
# # #定义查询函数
# # def query(is_show):
# #     if is_show:
# #         print("---------------------主菜单-----------------------------")
# #     print(f"{name},您好，您的月剩余：{money}")
# # #定义存款函数
# # def saving(num):
# #     global money
# #     money += num
# #     print("---------------------存款-----------------------------")
# #     print(f"{name},您好，你存款{num}元成功！")
# #     #调用查询函数
# #     query(False)
# # #定义取款函数
# # def get_money(num):
# #     global money
# #     money += num
# #     print("---------------------取款-----------------------------")
# #     print(f"{name},您好，你取款{num}元成功！")
# #     # 调用查询函数
# #     query(False)
# # #定义主界面函数
# # def main():
# #     print("---------------------主菜单-----------------------------")
# #     print(f"{name}，您好，欢迎来到数加银行ATM。请选择操作：")
# #     print("查询余额  【请输入1】")
# #     print("存款     【请输入2】")
# #     print("取款    【请输入3】")
# #     print("退出   【请输入4】")
# #     input("请输入您的选择")
# # # 程序一直执行 无限循环
# # while True:
# #     key_word = main()
# #     if key_word == "chapters":
# #         query(True)
# #         # 结束本次循环
# #         continue
# #     elif key_word == "2":
# #         # 输入存的钱
# #         num = int(input("请输入您要存多少钱："))
# #         saving(num)
# #         # 结束本次循环
# #         continue
# #     elif key_word == "3":
# #         # 取多少钱
# #         num = int(input("请输入您取款多少钱?"))
# #         get_money(num)
# #         # 结束本次循环
# #         continue
# #     else:
# #         print(f"程序退出")
# #         breakdef func_B():
# #     print("***chapters***")
# #
# #
# # # 定义函数A
# # def func_A():
# #     print("***2***")
# #     # 使用函数B
# #     func_B()
# #     print("***3***")
# #
# #
# #
# # # 调用函数A
# # def func_B():
# #     print("***chapters***")
# #
# #
# # # 定义函数A
# #                #函数多返回
# # def func_A():
# #     print("***2***")
# #     # 使用函数B
# #     func_B()
# #     print("***3***")
# # def test_return():
# #     return chapters,2,3
# # x1,x2,x3 = test_return()
# # print(x1)
# # print(x2)
# # print(x3)
# # def text2_return():
# #     return chapters,'zhangsan',True
# # x,y,z = text2_return()
# # print(x)
# # print(type(x))
# # print(y)
# # print(type(y))
# # print(z)
# # print(type(z))
# # #                 函数多种传参方式
# # def user_info(name,age,gender):
# #     print(f"我的姓名是{name}，年龄是{age}，性别是{gender}")
#
# #位置参数
# # user_info("zhangsan",22,"男")
# # user_info("男","zhangsan",22)
# #按照定义的参数排序进行传递
#
#
# #关键字参数
# # user_info(name='zhangsan',age=22,gender='女')
# # user_info(age=22,name='zhangsan',gender='女')
# # user_info(age=22,gender='女',name='zhangsan')
# # # user_info(age=22,gender='女','zhangsan')
# # # #缺省参数（默认参数）
# # def user_info(name,age,gender="男"):
# #     print(f"我的姓名是：{name},年龄是{age},性别是{gender}")
# # user_info('zhangsan',22)
# # user_info("zhansgsan",22,'女')
# # ##性别给了，所以默认男，如果不标注，输出就是男
# # 关键词不定长-----**kwarge
# # def use_info(**kwargs):
# #     print(f"类型是{type(kwargs)},内容是{kwargs}")
# # use_info(name="zs",age=22,gender="男")
# #
# #           # 函数作为参数传递
# # #定义一个函数，接受另一个函数作为参数传递
# # def text_fun(add):
# #     result = add(chapters,2)
# #     print(f"add参数的类型是{type(add)}")
# #     print(f"计算结果是{result}")
# # def add(x,y):
# #     return x * y
# # text_fun(add)
# # """
# # 代码分析：
# # 函数add，作为参数传入了test_func()函数中使用。
# #     test_func()需要一个函数作为参数传入，这个函数需要接收2个数字进行计算，计算逻辑是由这个被传入函数决定
# #     add函数接收2个数字对其进行计算，add函数作为参数，传递给了test_func()函数使用
# #     最终，在test_func()函数内部，由传入的add函数，完成了对数字的计算操作。
#
# # 所以，这是一种“计算逻辑的传递”，而非数据的传递。
# #
# #
# #
# # """
# # ####################匿名函数##################
# # def text2_dunc(add1):
# #     result = add1(chapters,2)
# #     print(f"计算结果是{result}")
# # text2_dunc(lambda x,y:x*y)
# # ##############open()###############
# # #打开文件
# # f =open("word.txt","r",encoding="utf-8")
# # print(f"f的类型是{type(f)}")
# # """
# # 分析：此时的f是open函数的文件对象，对象是python中一种特殊的数据类型，用于属性和方法，可以使用对象.属性或者对象.方法对其进行访问。
# # """
# # ###############常用方法####################
# # #读取文件
# # # print(f"读取文件全部内容{f.read()}")
# # # print(f"读取文件10个字节的内容：{f.read(10)}")
# # # print(f"读取文件全部内容{f.readline()}")
# # # print(f"读取文件全部内容{f.readlines()}")
# # #for循环读取文件
# # for line in f:
# #     print(f"每一行的数据是{line.strip()}")
# # f.close()
# # with open("C:\\Users\\27096\\PycharmProjects\\PythonProject\\word.txt","r")as f:
# #     for line in f:
# #         print(f"每一行的数据是{line}")
# #         """
# #         单词统计：
# #         word.txt:
# #         hello,python,hadoop,hdfs,yarn,mysql,linux
# #         hello,python,hadoop,hdfs,yarn,mysql,linux
# #         hello,python,hadoop,hdfs,yarn,mysql,linux
# #         hello,python,hadoop,hdfs,yarn,mysql,linux
# #         hello,python,hadoop,hdfs,yarn,mysql,linux
# #         hello,python,hadoop,hdfs,yarn,mysql,linux
# #         hello,python,hadoop,hdfs,yarn,mysql,linux
# #         hello,python,hadoop,hdfs,yarn,mysql,linux
# #         hello,python,hadoop,hdfs,yarn,mysql,linux
# #         hello,python,hadoop,hdfs,yarn,mysql,linux
# #         通过文件操作，统计 python 这个单词的次数。
# # f=open("word.txt","r",encoding="utf-8")
# # # content = f.read()
# # # print(type(content))
# # # count = content.count("python")
# # # print(f"python在文件中出现的次数是{count}")
# # count = 0
# # for line in f:
# #     line = line.strip()
# #     # print(line)
# #     words = line.split(",")
# #     # print(words)
# #     for word in words:
# #         if word == 'python':
# #             count += chapters
# #
# # print(f"python在文件中出现的次数{count}")
# #
# #
# # f.close()
# """
# 成员变量
# 学习目标：
#     chapters、掌握类的定义和使用方法
#     2、掌握成员方法的使用
#     3、掌握 self关键字的作用
#
#
# 类的定义和使用：
# 类的定义语法格式：
# class 类名称：    # class:关键字表示我要定义类
#     类的属性      # 类的属性：即定义在类中的变量（成员变量）
#     类的行为      # 类的行为：即定义在类中的函数（成员方法）
#
# 创建类对象语法格式：
#     对象名= 类名()
#
# 公式：类 = 属性（数据） + 行为（函数）
#
#
# 成员变量和成员方法:
#
# class Student:
#     # 属性
#     name = None
#     # 行为
#     def coding(self):
#         print("我会学习！")
#
# 可以看出类中：
#     不仅可以定义属性用来记录数据
#     类中还可以定义函数来记录行为
# 其中：
#     类中定义的属性（变量），称之为成员变量
#     类中定义的行为（函数），称之为成员方法
#
# 成员变量定义语法格式：
# 变量名 = 值
#
# 成员方法定义语法格式：
# 在类中定义成员方法和定义函数基本一致，但仍然有细微却别：
# def 方法名(self,形参1,.........形参N):
#     方法体
# self关键字是成员方法定义时，必须填写的：
#     （chapters）它是用来表示类对象自身的意思
#     （2）当我们使用类对象调用方法时，self会自动被python传入
#     （3）在方法内部，想要访问的成员变量，必须使用self
# 注意：self关键字，尽管在参数列表中，但是传参的时候可以忽略它。
#
#
#
#
# """
#
# # 需求：定义一个学生类，包含学生姓名，学生行为（学生会学习）
# # class Student:
# #     # 属性
# #     name = None
# #     # 行为
# #     def coding(self):
# #         print("我会学习！")
# #
# #
# # # 创建对象
# # stu = Student()
# # print(type(stu))
# # print(stu)
# #
# # stu2 = Student()
# # print(stu2)
#
# # 需求：定义一个学生类，包含学生姓名，学生行为（学生会学习）
# # class Student:
# #     # 属性
# #     name = None
# #     # 行为
# #     def say_hi(self):
# #          print(f"大家好，我叫{self.name}")
# #     def say_hi2(self):
# #         print(f"大家好，我时：{self.name},会狗叫！")
# #
# # # 创建对象
# # stu = Student()
# #
# # # print(stu.name)
# # stu.name = "zhangsan"
# # print(stu.name)
# # stu.say_hi2()
# #
# #
# # stu1 = Student()
# # stu1.name = "王五"
# # stu1.say_hi()
# # stu1.say_hi2()
from unittest.mock import DEFAULT
# class Student:
    # #成员变量
#     # name = None
#     # age = None
#     # tel = None
#     #成员方法
#     #定义一个构造方法
#     def __init__(self,name,age,tel):
#         self.name = name
#         self.age = age
#         self.tel = tel
#         print("student类创建了一个类对象")
# #创建类对象
# stu1 = Student("张三",22,"1008611")
# print(stu1.name)
# print(stu1.age)
# print(stu1.tel)
#类 = 成员变量 + 成员方法'"#定义一个学生类
'''
class Student:
    #成员变量
    #name = None
    #age =None
    #address = None
    #成员方法
    #构造方法
    def __init__(self,name,age,address):
        # 在类中使用类成员需要self关键字点
        self.name = name
        self.age = age
        self.address = address
        #魔术方法————————字符串方法
    def __str__(self):
        return f"【学生姓名：{self.name}，年龄{self.age},地址：{self.address}】"
#定义一个main函数
def main():
    #定义一个空列表
    students = []
    #学生总数
    total_students = 2
    for i in range(total_students):
        print(f"当前录入第{i+chapters}位学生信息，总共需要录入{total_students}位学生信息")
        name = input("请输入学生姓名：")
        age = input("请输入学生年龄：")
        address = input("请输入学生地址：")
        #创建类对象
        student = Student(name,age,address)
        #把学生信息追加到列表中
        students.append(student)
        print(f"学生{i + chapters}信息录入完成，信息为:{student}")
    print("\n所有学生信息录入完毕，信息如下：")
    for student in students:
        print(student)
if __name__ == '__main__':
    main()
'''
"""
#定义一个类：
class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    # __str__
    # def __str__(self):
    #   return f"student对象类，name:{self.name},age:{self.age}"
    #__lt__:定义小于号的新闻：x<y 调用 x.lt(y)
    def __lt__(self,other):
        return self.age < other.age
    # __gt__(self, other):
    #定义大于号的行为：x > y 调用 x.**gt(y)
    def __gt__(self, other):
        return self.age > other.age
    # __le__(self, other):
    #定义小于等于号的行为： x <= y 调用 x.le(y)
    def __le__(self,other):
        return self.age <= other.age
    #__ge__(self,other):
    #定义小于等于号的行为： x 》= y 调动 x.le(y)
    def __ge__(self,other):
        return self.age >= other.age
    # __eq__(self,other):
    #定义等于号的行为： x == y 调用 x.er(y)
    def __eq__(self,other):
        return self.age == other.age
stu1 = Student("zhangsans","22")
stu2 = Student("lisi","23")
print(stu1 < stu2)
print(stu1 > stu2)
print(stu1 <= stu2)
print(stu1 >= stu2)
print(stu1 == stu2)
"""
###############封装######################
#定义一个类，内含有私有成员变量和私有成员方法
"""class Phone:
    #私有成员变量
    __current_valtoge = chapters#手机运行电压
    #私有成员方法
    #手机运行模式（单核运行）
    def __kep_single_core(self):
        print("让cpu单核运行：")
    #私有成员方法
    def call_by_5G(self):
        if self.__current_valtoge >= chapters:
            print(f"5G童话开启：")
        else:
            self.__kep_single_core()
            print("手机电量不足，无法使用5G通话，并设置单核运行方式：")
#创建phone类对象
phone = Phone()
phone.call_by_5G()"""
"""
练习：设计带有私有成员的手机

设计一个手机类，包含：
私有成员变量： __is_5g_enable ,类型是bool，True表示开启5G, False 表示关闭5G
私有成员方法：__check_5g(),会判断私有成员 __is_5g_enable的值
    如果为True，则打印输出：5G开启
    如果为False，则打印输出：5G关闭，使用4G网络
公开成员方法： call_by_5G(),调用它会执行
    调用私有成员方法 __check_5g(),判断5G网络状态
    打印输出：正在通话中

运行效果：
    5G关闭 ，使用4G网络
    正在通话中

"""
"""
class Phone:
    #私有成员变量
    __is_5g_enable = False
    #私有成员方法
    def __init__(self):
        #判断
        if self.__is_5g_enable:
            print("5G开启")
        else:
            print("5G关闭，使用4G网络")
    #公开成员方法
    def call_by_5G(self):
        #调用私有成员方法
        self.call_by_5G_enable = True
        print("正在通话中")
#创建类对象
p1 = Phone()
p1.call_by_5G()
"""