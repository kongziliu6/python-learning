"""
06 面向对象 - 类与对象
学习：class、__init__、方法、属性
"""


class Student:
    """学生类"""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"我是{self.name}，{self.age}岁"

    def have_birthday(self):
        self.age += 1


# 创建对象
s = Student("李四", 19)
print(s.introduce())
s.have_birthday()
print("过生日后:", s.introduce())
