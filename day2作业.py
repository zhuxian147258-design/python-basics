#chapters、上课的习题
""""
练习案例：成年人判断
chapters、通过input语句获取键盘输入，为变量age赋值（注意转换成数字类型）
2、通过if判断是否是成年人，满足条件则输出提示信息，如下：
欢迎来到兰智数加学院学习！儿童免费，成年人收费。
您已成年，学习需要收费！
祝您学习愉快！
"""
from os import name

"""
age=int(input("欢迎来到兰智数加学院学习！儿童免费，成年人收费。请输入您的年龄："))
if age > 18:
    print("您已成年，学习需要收费！")
else:
    print("祝您学习愉快！")
"""
"""
练习案例：我要买票吗
通过input语句获取键盘输入身高
判断身高是否超过120cm，并通过print语句给出提示信息。
"""
"""
high=float(input("您的身高是："))
if high>120:
    print("您需要买票")
else:
    print("您可以免费进入")
"""
"""
练习：
需求：定义一个数字（chapters~10，随机产生），通过3次判断来猜出数字
要求：
    chapters、数字随机产生，范围控制在1-10
    2、有3次机会猜测数字，通过3层嵌套判断实现
    3、每次猜不中，会提示大了或者小了
提示：可以定义一个num变量内存储随机数字。
import random
num = random.randint(chapters,10)
"""
"""
import random
num = random.randint(chapters,10)
i=int(input("您猜的数字是："))
if i==num:
        print("您第一次就猜对了")
else:
    if i < num:
        print("小了")
    else:
        print("大了")
    i=int(input("您猜的数字是："))
    if i==num:
        print("您第二次就猜对了")
    else :
        if i<num:
            print("小了")
        else:
            print("大了")
        i=int(input("您猜的数字是"))
if i==num:
    print("您第三次猜对了")
else:
    print("您猜错了")
"""
"""
练习：chapters-100的和
使用while循环，累加1到100的和
"""
"""
i=chapters
j=0
while i<=100:
    j=j+i
    i=i+chapters
print(f"1到100的和是{j}")
"""
"""
练习：猜数字案例
需求：设置一个范围1-100的随机整数变量，通过while循环，配合input语句，判断输入的数字是否等于随机数
要求：
    chapters、无限次机会，直到猜中为止
    2、每一次猜不中，会提示大了或小了
    3、猜完数字后，提示猜了几次
"""
"""
import random
num = random.randint(chapters,100)
i=0
j=0
while j!=num:
    i+=chapters
    j=int(input("您猜的数字是："))
    if j<num:
        print("小了")
    else:
        print("大了")
print(f"第{i}次猜中")
"""
"""
练习：数一数有几个a
name = "shujia is a brand of lan zhi"
需求：定义一个字符串变量name，内容："shujia is a brand of lan zhi"
通过for循环，遍历此字符串，统计有多少个a
"""
"""i=0
name = "shujia is a brand of lan zhi"
for x in name:
    if x == "a":
        i+=chapters
print(f"name中一共有{i}个a")
"""
#2、作业
#（chapters）给定变量 a = 5，b = 3，计算 (a + b) * (a - b) / 2 的值
"""
a=5
b=3
print( (a + b) * (a - b) / 2)
"""
#（2）编写一个程序，要求用户输入一个整数，然后判断这个整数是奇数还是偶数，并输出相应的结果。
"""
a=int(input("请输入一个整数"))
if a%2==0:
    print(f"{a}是偶数")
else:
    print(f"{a}是奇数")
"""
"""(3）给定一个学生的成绩，成绩大于等于 90 分为优秀，大于等于 70 分小于 90 分为良好，大于等于 60 分小于 70 分为及格，
小于60 分为不及格，要求根据输入的成绩输出相应的等级。（使用条件判断嵌套）"""
"""
a=float(input("请输入成绩"))
if a>90:
    print(f"这名学生的成绩是优秀")
elif a>70:
    print(f"该学生的成绩是良好")
elif a>60:
    print(f"该学生成绩及格")
else:
    print(f"该学生成绩不及格")
"""
#（4）编写一个程序，让用户输入一个年份，判断该年份是否为闰年，如果是闰年输出“这是闰年”，否则输出“这不是闰年”
'''a=int(input("请输入一个年份"))
if a%100==0 and a%400!=0:
    print(f"{a}是平年")
elif a%4==0:
    print(f"{a}是闰年")
else:
    print(f"{a}是平年")
'''
#（5）编写一个程序，让用户输入一个星期中的某一天（如“星期一”），然后输出对应的工作日
#（星期一到星期五为工作日，星期六和星期日为休息日）。
"""
day = input("请输入星期几（例如：星期一）：")
if day == "星期一" or day == "星期二" or day == "星期三" or day == "星期四" or day == "星期五":
    print("工作日")
else:
    print("休息日")
"""
"""
chapters、打印出m行n列的图形
*****
*****
*****
*****
"""
"""
i=0
m=int(input("行"))
n=int(input("列"))

while i<m:
    print("*"*n)
    i=i+chapters
"""
"""
2、打印出n行的字符三角形
*
     ***
    *****
   *******
   """
"""
i=0
m=int(input("多少行"))
while i<=m:
    print(" "*(m-i),"*"*(2*i-chapters)," "*(m-i))
    i=i+chapters
"""
"""
3、一只小猴买了若干个桃子。
第一天他刚好吃了这些桃子的一半，又贪嘴多吃了一个；
第二天他也刚好吃了剩余桃子的一半，贪嘴多吃了一个；
第三天他又刚好吃了剩下的桃子的一半，并贪嘴多吃了一个。
第四天起来一看，发现桃子只剩下一个了。
请问小猴买了几个桃子？（你别说小猴子还挺爱吃！）
"""
'''
a=chapters
day=4
while day>chapters:
    day=day-chapters
    a=2*(a+chapters)
print(f"小猴买了{a}个桃子")
'''
"""
4、三角形判断
输入三角形的三条边的长度a,b,c
如果三条线段不能组成一个三角形，输出不能组成三角形；
如果是直角三角形，输出直角三角形；
如果是锐角三角形，输出锐角三角形；
如果是钝角三角形，输出钝角三角形；
如果是等腰三角形，输出等腰三角形；
如果是等边三角形，输出等边三角形。
如果这个三角形符合以上多个条件，请分别输出，并用换行符隔开。
"""
"""
a=float(input("请输入a的值"))
b=float(input("请输入b的值"))
c=float(input("请输入c的值"))
big=max(a,b,c)
small=min(a,b,c)
mind=a+b+c-big-small
if big<small+mind and small>big-mind:
    if small**2+mind**2==big**2 :
        if mind==small:
            print("等腰直角三角形")
        else:
            print("直角三角形")
    elif small**2+mind**2<big**2 :
        if mind == small:
            print("等腰钝角三角形")
        else:
            print("钝角三角形")
    else  :
        if mind==small==big:
            print("等边三角形")
        elif small==mind:
            print("等腰锐角三角形")
        else:
            print("锐角三角形")
else:
    print("数据有误，不能构成三角形")
"""
"""
5、综合案例：发工资
某公司，账户余额有1W元，给20名员工发工资。
    chapters、员工编号从1到20，从编号1开始，依次领取工资，每人可领取1000元
    2、领工资时，财务判断员工的绩效分（chapters-10）（随机生成），如果低于5，不发工资，换下一位
    3、如果工资发完了，结束发工资。
提示：
    chapters、continue用于跳过员工，break直接结束发工资
    2、if判断余额，不要忘记发完工资后，余额减少1000
    3、随机数可以使用
        import random
        num = random.randint(chapters,10)

"""
"""a=10000
b=0
import random
while b<20:
    b+=chapters
    num = random.randint(chapters,10)
    if num<5:
        continue
    else:
        a-=1000
    if a < 0:
        break
    else:
        print(f"发完{b}名员工工资，工资剩余{a}")
"""