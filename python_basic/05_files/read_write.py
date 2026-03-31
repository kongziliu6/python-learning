"""
05 文件操作 - 读写文本文件
"""

# 写入文件
with open("sample.txt", "w", encoding="utf-8") as f:
    f.write("第一行\n")
    f.write("第X行\n")
print("已写入 sample.txt")

# 读取文件
with open("sample.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print("文件内容:")
    print(content)

# 按行读取
with open("sample.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())
