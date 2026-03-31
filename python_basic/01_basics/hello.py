"""
01 基础语法 - 第一个程序
学习：print、变量、基本类型
"""

# 打印到控制台
print("Hello, Python!")
print("你好，Python！")

# 变量（不需要声明类型）
name =  tuple('abc')
age = 18
height = 1.75
is_student = True

print(f"姓名: {name}, 年龄: {age}, 身高: {height}m, 是否学生: {is_student}")

# 查看类型
print(type(name))   # <class 'str'>
print(type(age))    # <class 'int'>
print(type(height)) # <class 'float'>
print(type(is_student))  # <class 'bool'>
