# 编写一个函数，接受一个列表并返回该列表的所有子列表。[chapters, 2, 3]
from operator import length_hint


def list_while_dunc():
    my_list = [1,2,3]
    index = 0
    while index < len(my_list):
        elem = my_list[index]
        print(f"列表的元素是{elem}")
        index += 1
    return my_list
print(list_while_dunc())
# 2、 如何使用列表推导式生成一个包含前 100 个平方数的列表？
def list_while_dunc_2():
    my_list = []
    i=0
    while i < 100:
        print(i**2)
        i += 1
    return my_list
print(list_while_dunc_2())
# 3、如何将元组 (chapters, 2, 3) 的每个元素分别赋值给变量 a, b, c？
my_tuple = (1,2,3)
a = my_tuple[0]
b = my_tuple[1]
c = my_tuple[2]
print(f"a的值是{a},b的值是{b},c的值是{c}")
# 4、编写一个函数，统计字符串中每个字符的出现次数。   "hello"
def list_while_dunc_3():
    my_list = "hello"
    a = my_list.count('h')
    b = my_list.count('e')
    c = my_list.count('l')
    d = my_list.count('o')
    print(f"字符串my_list中h出现的个数是{a}")
    print(f"字符串my_list中e出现的个数是{b}")
    print(f"字符串my_list中l出现的个数是{c}")
    print(f"字符串my_list中o出现的个数是{d}")
    return 0
print(list_while_dunc_3())
# 5、如何合并两个字典 {'a': chapters, 'b': 2} 和 {'b': 3, 'c': 4}，若键重复则值相加？
a1 = {'a':1,'b':2}
a2 = {'b':3,'c':4}
for k,v in a2.items():
    if k in a1:
        a1[k] += v
    else:
        a1[k] = v
print(a1)
"""6、编写一个函数process_data，它接受一个包含字典的列表作为输入。每个字典表示一个学生的成绩数据，其中包含学生的姓名、学科及其分数。函数应该返回一个包含元组的列表，每个元组包含学生的姓名、总分和平均分。
students = [
    {"name": "Alice", "subject": "Math", "score": 90},
    {"name": "Alice", "subject": "English", "score": 85},
    {"name": "Bob", "subject": "Math", "score": 78},
    {"name": "Bob", "subject": "English", "score": 82},
    {"name": "Charlie", "subject": "Math", "score": 88},
    {"name": "Charlie", "subject": "English", "score": 90}
]
"""
# def process_data():
#     students = [
#         {"name":"" , "subject":"", "score":""},
#     ]
#     sharp=input("填写信息请输入1，退出输入2:")
#     if sharp== "chapters":
#         input("请输入姓名name:")
#         input("请输入学科subject:")
#         input("请输入分数score:")
#     else:
#         return
#     return process_data()
# process_data()
"""
7、编写一个函数analyze_text，该函数接受一个字符串作为输入，返回一个包含四个元素的元组，分别是：
字符串中单词的集合。
每个单词在字符串中出现的次数的字典。
最长的单词及其长度。
按出现次数排序的单词列表。
text = "this is a test. this test is only a test."
"""
def analyze_text():
    text = input("输入字符串")
    my_set = set()
    word_list = text.split()
    for word in word_list:
        my_set.add(word)
    print(my_set)
    my_dict ={}
    for word in word_list:
        if word in my_dict:
            my_dict[word] += 1
        else:
            my_dict[word] = 1
    print(my_dict)
    length = len(my_dict)
    print(length)
#analyze_text()
"""
8、编写一个函数combine_collections，该函数接受多个参数，每个参数可以是列表、元组或集合。函数应将所有参数合并成一个集合，并返回包含以下信息的字典：
合并后的集合。
集合中元素的总数。
集合中最常见的元素及其出现次数（如果有多个，返回任意一个）。
result = combine_collections([chapters, 2, 3], {2, 3, 4}, (4, 5, 6), [4, chapters, 2])
"""
a=[1, 2, 3]
b= {2, 3, 4}
c= [4, 1, 2]
d=(4, 5, 6)
def combine_collections():
    my_set = set()
    for elem in a:
        my_set.add(elem)
    for elem in b:
        my_set.add(elem)
    for elem in c:
        my_set.add(elem)
    for elem in d:
        my_set.add(elem)
    print(my_set)
    print(len(my_set))
#combine_collections()
"""
9、编写一个函数nested_structure_analysis，它接受一个包含任意层次嵌套的列表或元组，并返回一个字典，字典的键是数据类型，值是该类型在整个嵌套结构中出现的次数。
nested_data = [chapters, (2, 3, [4, (5, 6)]), {7, 8, (9, 10)}]
"""
nested_data = [1, (2, 3, [4, (5, 6)]), {7, 8, (9, 10)}]

def nested_structure_analysis(data):
    # 定义统计字典
    type_count = {}

    # 内部递归函数：遍历所有层级元素
    def traverse(item):
        t = type(item)
        # 先把当前元素类型计数+chapters
        type_count[t] = type_count.get(t, 0) + 1

        # 判断是否是可迭代、能嵌套的容器（list/tuple/set）
        if isinstance(item, (list, tuple, set)):
            # 递归遍历容器内部每一个子元素
            for sub_item in item:
                traverse(sub_item)

    # 从最外层数据开始递归遍历
    traverse(data)
    return type_count

# 调用函数，传入嵌套数据
# result = nested_structure_analysis(nested_data)
# print(result)
"""
10、编写一个函数transform_and_filter，它接受一个字典列表和一个过滤函数作为参数。函数应对字典中的每个值应用过滤函数，并返回一个新的字典列表，其中只包含过滤函数返回True的键值对。
data = [
    {"name": "Alice", "age": 28, "score": 85},
    {"name": "Bob", "age": 22, "score": 78},
    {"name": "Charlie", "age": 25, "score": 92}
]
filter_fn = lambda x: isinstance(x, int) and x > 80
result = transform_and_filter(data, filter_fn)
"""
def transform_and_filter(dict_list, filter_func):
    new_list = []
    # 遍历每一个字典
    for d in dict_list:
        temp_dict = {}
        # 遍历字典的键值对
        for k, v in d.items():
            # 过滤函数返回True才保留
            if filter_func(v):
                temp_dict[k] = v
        new_list.append(temp_dict)
    return new_list


# 测试数据
data = [
    {"name": "Alice", "age": 28, "score": 85},
    {"name": "Bob", "age": 22, "score": 78},
    {"name": "Charlie", "age": 25, "score": 92}
]
filter_fn = lambda x: isinstance(x, int) and x > 80
result = transform_and_filter(data, filter_fn)
print(result)