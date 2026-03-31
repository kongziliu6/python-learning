"""
03 函数 - 定义与调用
学习：def、参数、返回值
"""


def greet(name):
    """打招呼函数"""
    return f"你好，{name}！"


def add(a, b):
    """两数相加"""
    return a + b


def introduce(name, age=18):
    """带默认参数的函数"""
    return f"我是{name}，今年{age}岁"


# 调用
print(greet("小明"))
print(add(3, 5))
print(introduce("小红"))
print(introduce("小刚", 20))
