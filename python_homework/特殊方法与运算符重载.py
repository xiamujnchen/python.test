# -*- coding: utf-8 -*-
"""
实验十 面向对象程序设计 - 任务4
实现 __str__()、__len__() 及简单运算符重载。
通过图书类演示特殊方法如何定制对象行为。
"""


class Book:
    """图书类：演示特殊方法与运算符重载"""

    def __init__(self, title, author, price, pages):
        """构造方法：初始化书名、作者、价格、页数"""
        self.title = title
        self.author = author
        self.price = price
        self.pages = pages

    def __str__(self):
        """特殊方法：定义 print(obj) 时的输出内容"""
        return f"《{self.title}》 作者：{self.author}，价格：{self.price} 元，{self.pages} 页"

    def __len__(self):
        """特殊方法：定义 len(obj) 的返回值（这里返回页数）"""
        return self.pages

    def __add__(self, other):
        """运算符重载：两本书相加返回总价格"""
        return self.price + other.price

    def __lt__(self, other):
        """运算符重载：按价格比较大小"""
        return self.price < other.price


def main():
    """主函数：测试特殊方法与运算符重载"""
    print("===== 特殊方法与运算符重载测试 =====")
    b1 = Book("Python 程序设计", "张三", 58, 320)
    b2 = Book("算法导论", "李四", 99, 780)

    # __str__()：直接打印对象
    print("--- __str__() 打印对象 ---")
    print(b1)
    print(b2)

    # __len__()：len() 函数
    print("\n--- __len__() 获取页数 ---")
    print(f"《{b1.title}》页数：{len(b1)}")

    # __add__()：+ 运算符
    print("\n--- __add__() 运算符重载 ---")
    print(f"两本书总价：{b1 + b2} 元")

    # __lt__()：比较运算符
    print("\n--- __lt__() 比较运算符重载 ---")
    print(f"《{b1.title}》比《{b2.title}》便宜吗？{b1 < b2}")


if __name__ == "__main__":
    main()
