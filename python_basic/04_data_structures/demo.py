"""
04 数据结构 - 列表、字典、元组、集合
"""

# 列表 list - 有序、可重复、可修改
nums = [1, 2, 3, 4, 5]
nums.append(6)
print("列表:", nums)
print("第一个:", nums[0], "最后一个:", nums[-1])

# 字典 dict - 键值对
person = {"name": "张三", "age": 20, "city": "北京"}
print("字典:", person)
print("姓名:", person["name"])
person["age"] = 21

# 元组 tuple - 有序、不可修改
point = (10, 20)
print("元组:", point)

# 集合 set - 无序、不重复
tags = {"python", "学习", "编程", "python"}
print("集合:", tags)
