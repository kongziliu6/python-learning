# Python 学习项目

一个适合自学的 Python 项目，包含基础学习与 Pandas 功能学习两部分内容。

## 环境要求

- Python 3.8+
- 推荐使用虚拟环境

## 快速开始

```bash
# 创建虚拟环境（推荐）
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# macOS/Linux:
# source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 运行 Python 基础示例
python python_basic\01_basics\hello.py

# 运行 Pandas 示例
python pandas\basic\01_series_dataframe.py
python pandas\quant\02_quant_data_engineering.py
```

## 项目结构

```
python-learning/
├── python_basic/
│   ├── 01_basics/          # 基础语法：变量、类型、运算符
│   ├── 02_control_flow/    # 条件与循环
│   ├── 03_functions/       # 函数定义与调用
│   ├── 04_data_structures/ # 列表、字典、集合、元组
│   ├── 05_files/           # 文件读写
│   ├── 06_oop/             # 面向对象编程
│   ├── exercises/          # 练习题
│   └── sample.txt          # 你的原始学习记录
├── pandas/                 # Pandas 功能学习
│   ├── README.md
│   ├── basic/              # Pandas 基础学习（含量化高频操作）
│   ├── quant/              # 量化实战案例
│   └── outputs/            # Pandas 脚本输出结果
├── requirements.txt
└── README.md
```

## 学习建议

1. 先在 `python_basic/` 中按目录顺序从 01 到 06 依次学习
2. 先运行示例代码，再修改并观察结果
3. 在 `python_basic/exercises/` 中完成对应练习
4. 完成基础后，进入 `pandas/` 学习数据分析常用功能
5. 遇到报错先看错误信息，再查文档或搜索

## 参考资源

- [Python 官方文档](https://docs.python.org/zh-cn/3/)
- [菜鸟教程 - Python3](https://www.runoob.com/python3/python3-tutorial.html)
