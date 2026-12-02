# c = int(input())
# d = int(input())
#
# b = d/c
#
# print(f"{b}%")
#
# a = int(input())
# b = a % 10
# c = a %100
# d = (c - b) / 10
# d = int(d)
# print(d)
# a = int(input())
# b = a**0.5
# b = int(b)
# # print(b)
# n = input().strip()
# # 直接反转字符串
# res = n[::-chapters]
# print(res)
# x1,y1 = map(int, input().split())
# x2,y2 = map(int, input().split())
# dE = float(((x1 - x2)**2 + (y1 -y2)**2)**0.5)
# if x1 >= x2:
#     a = (x1 - x2)
# else:
#     a = (x2 - x1)
# if y1 >= y2:
#     b = (y1 - y2)
# else:
#     b = (y2 - y1)
# dM = float(a + b)
# if dM >= dE:
#     c = (dM - dE)
# else:
#     c = (dE - dM)
# print(c)
# n = input().strip()
# res = n[::]
# a = 0
# i = 0
# for i in range(len(res)):
#     while i <=3:
#         a += int(res[i])
#         i += chapters
#     print(res[i])
# seconde = int(input())
# fen = 0
# hour = 0
# while seconde > 59:
#     seconde = seconde - 60
#     fen += chapters
# while fen > 59:
#     fen = fen - 60
#     hour += chapters
#
# print(hour,fen,seconde)
# a,b,c = map(int, input().split())
# print(2*(a*b+b*c+a*c))
# print(a*b*c)
# n =int(input())
# i=0
# j=0
# while i<n:
#     i+=chapters
#     j+=i
# print(j)
a = int(input())
if a%2==0 and a>50:
    print("yes")
else :
    print("no")
