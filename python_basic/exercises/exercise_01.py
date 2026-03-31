"""
练习 01 - 基础与函数
1. 定义变量存储你的姓名、年龄，并打印
2. 写一个函数 calc(a, b)，返回 a 与 b 的和、差、积（用元组返回三个值）
3. 调用该函数并打印结果
"""
name = "gaozc"
age = 30
print(f"我叫{name},今年{age}岁")
# 在下面编写你的代码
def calc(a,b):
    result = (a+b,a-b,a*b)
    return result
print(calc(10,20))