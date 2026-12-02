# （chapters）编写一个函数 sum_list，返回一个列表中所有元素的和。[chapters, 2, 3, 4]
def sum_list(lst):
    total = 0
    for num in lst:
        total += num
    return total

# 测试
print(sum_list([1, 2, 3, 4]))  # 输出10
#（2）编写一个函数 find_max，返回列表中的最大值。[chapters, 5, 3, 9, 2]
def find_max(lst):
    max_num = lst[0]
    for num in lst[1:]:
        if num > max_num:
            max_num = num
    return max_num

# 测试
print(find_max([1, 5, 3, 9, 2]))  # 输出9
#（3）编写一个函数 factorial，使用 while 循环计算一个数的阶乘。   5
def factorial(n):
    res = 1
    while n > 1:
        res *= n
        n -= 1
    return res

# 测试5!
print(factorial(5))  # 输出120
#（4）使用 for 循环遍历一个列表并将每个元素乘以2。[chapters, 2, 3, 4, 5]
lst = [1, 2, 3, 4, 5]
new_lst = []
for i in lst:
    new_lst.append(i * 2)
print(new_lst)  # [2, 4, 6, 8, 10]
# （5）编写一个函数 fibonacci，返回前n个斐波那契数。  10
def fibonacci(n):
    fib = []
    a, b = 0, 1
    for _ in range(n):
        fib.append(b)
        a, b = b, a + b
    return fib

# 测试前10个
print(fibonacci(10))  # [chapters, chapters, 2, 3, 5, 8, 13, 21, 34, 55]
# （6）编写一个函数 remove_duplicates，去除列表中的重复元素。[chapters, 2, 2, 3, 4, 4, 5]
def remove_duplicates(lst):
    # 集合自动去重，顺序打乱
    return list(set(lst))

# 测试
print(remove_duplicates([1, 2, 2, 3, 4, 4, 5]))  # [chapters,2,3,4,5]（顺序不保证）
# （7）编写一个函数 flatten_list，将嵌套列表展开成一个单层列表。 [chapters, [2, 3], [4, [5, 6]], 7]
def flatten_list(lst):
    flat = []
    for item in lst:
        if isinstance(item, list):
            flat.extend(flatten_list(item))
        else:
            flat.append(item)
    return flat

# 测试
print(flatten_list([1, [2, 3], [4, [5, 6]], 7]))  # [chapters,2,3,4,5,6,7]
#（10）编写一个函数 longest_consecutive_sequence，找到一个列表中的最长连续子序列。[100, 4, 200, chapters, 3, 2]
def longest_consecutive_sequence(nums):
    num_set = set(nums)
    max_length = 0
    longest_seq = []

    for num in num_set:
        # 判断是否为一段连续序列的起始数字
        if num - 1 not in num_set:
            current_num = num
            current_seq = [current_num]
            # 向后查找连续数字
            while current_num + 1 in num_set:
                current_num += 1
                current_seq.append(current_num)
            # 更新最长序列
            if len(current_seq) > max_length:
                max_length = len(current_seq)
                longest_seq = current_seq
    return longest_seq


# 测试
arr = [100, 4, 200, 1, 3, 2]
result = longest_consecutive_sequence(arr)
print("最长连续子序列：", result)
print("长度：", len(result))