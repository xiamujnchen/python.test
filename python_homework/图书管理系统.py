# -*- coding: utf-8 -*-
"""
实验十 面向对象程序设计 - 任务5
综合设计一个小型面向对象程序：图书管理系统。
包含 Book 类和 Library 类，实现添加、借阅、归还、查询、统计等功能。
"""


class Book:
    """图书类：描述一本书的基本信息和借阅状态"""

    def __init__(self, isbn, title, author):
        """构造方法：初始化书号、书名、作者，默认未借出"""
        self.isbn = isbn
        self.title = title
        self.author = author
        self.borrowed = False

    def __str__(self):
        """特殊方法：返回图书的字符串描述"""
        state = "已借出" if self.borrowed else "可借阅"
        return f"[{self.isbn}]《{self.title}》 {self.author}（{state}）"


class Library:
    """图书馆类：管理多本图书"""

    def __init__(self, name):
        """构造方法：初始化图书馆名称与图书列表"""
        self.name = name
        self.books = []

    def add_book(self, book):
        """添加图书：将一本书加入图书馆"""
        self.books.append(book)
        print(f"已添加：{book.title}")

    def find_book(self, title):
        """查询图书：按书名查找，返回图书对象或 None"""
        for book in self.books:
            if book.title == title:
                return book
        return None

    def borrow_book(self, title):
        """借书：将指定图书状态改为已借出"""
        book = self.find_book(title)
        if book is None:
            print(f"借书失败：没有找到《{title}》")
        elif book.borrowed:
            print(f"借书失败：《{title}》已被借出")
        else:
            book.borrowed = True
            print(f"借书成功：《{title}》")

    def return_book(self, title):
        """还书：将指定图书状态改为可借阅"""
        book = self.find_book(title)
        if book is None:
            print(f"还书失败：没有找到《{title}》")
        elif not book.borrowed:
            print(f"还书失败：《{title}》未被借出")
        else:
            book.borrowed = False
            print(f"还书成功：《{title}》")

    def list_all(self):
        """显示所有图书"""
        print(f"\n--- {self.name} 全部图书 ---")
        for book in self.books:
            print(book)

    def count_available(self):
        """统计可借阅图书数量"""
        return sum(1 for book in self.books if not book.borrowed)


def main():
    """主函数：演示图书管理系统的各项功能"""
    print("===== 图书管理系统 =====")
    lib = Library("阳光图书馆")

    # 添加图书
    lib.add_book(Book("B001", "Python 程序设计", "张三"))
    lib.add_book(Book("B002", "算法导论", "李四"))
    lib.add_book(Book("B003", "数据结构", "王五"))

    # 显示所有图书
    lib.list_all()

    # 借书与还书
    print("\n--- 借阅与归还 ---")
    lib.borrow_book("Python 程序设计")
    lib.borrow_book("Python 程序设计")  # 重复借阅
    lib.return_book("Python 程序设计")

    # 显示结果与统计
    lib.list_all()
    print(f"\n可借阅图书：{lib.count_available()} 本 / 共 {len(lib.books)} 本")


if __name__ == "__main__":
    main()
