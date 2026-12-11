# -*- coding: utf-8 -*-
"""
实验十三 异常结构与程序调试、测试 - 任务1
编写除零、类型转换、文件不存在等异常捕获程序。
演示 try / except 捕获常见内置异常。
"""


def divide(a, b):
    """除法运算，捕获除零异常"""
    try:
        result = a / b
    except ZeroDivisionError:
        return "错误：除数不能为零"
    return result


def to_int(text):
    """字符串转整数，捕获类型转换异常"""
    try:
        return int(text)
    except ValueError:
        return "错误：无法转换为整数"


def read_missing_file(path):
    """读取文件，捕获文件不存在异常"""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "错误：文件不存在"


def main():
    """主函数：演示三种常见异常的捕获"""
    print("===== 常见异常捕获 =====")
    print("除零：", divide(10, 2))
    print("除零：", divide(10, 0))
    print("转换：", to_int("123"))
    print("转换：", to_int("abc"))
    print("读文件：", read_missing_file("不存在的路径.txt"))


if __name__ == "__main__":
    main()
