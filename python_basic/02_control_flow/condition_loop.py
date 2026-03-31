"""
02 控制流 - 条件与循环
学习：if/elif/else、for、while
"""

# 条件判断
score = '85'
if score >= '90':
    print("优秀")
elif score >= '60':
    print("及格")
else:
    print("不及格")

# for 循环 - 遍历序列
fruits = [1, 2, 3]
for fruit in fruits:
    print(f"我喜欢 {fruit}")

# range 生成数字序列
for i in range(5):      # 0, 1, 2, 3, 4
    print(i, end=" ")
print()

# while 循环
count = 0
while count < 3:
    print(f"计数: {count}")
    count += 1
