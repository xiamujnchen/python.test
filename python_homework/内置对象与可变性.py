"""实验三：运算符、表达式与内置对象（二）

创建数字/字符串/列表/元组/字典/集合并查看类型；练习列表增删改查切片排序、
元组解包、字典键值访问、集合交并差；使用常用内置函数；观察可变与不可变对象的差异。
"""


def create_and_type():
    """创建各类对象并查看类型。"""
    objs = [123, 3.14, "hello", [1, 2, 3], (1, 2), {"a": 1}, {1, 2}]
    for o in objs:
        print(type(o).__name__, "->", o)


def list_dict_set():
    """列表、元组、字典、集合的常用操作。"""
    lst = [3, 1, 4, 1, 5]
    lst.append(9)
    lst.remove(1)
    print("列表:", lst, " 切片:", lst[1:3], " 排序:", sorted(lst))
    x, y = (10, 20)
    print("元组解包:", x, y)
    d = {"name": "张三", "age": 20}
    print("字典:", d, " name=", d["name"], " keys=", list(d.keys()))
    s1, s2 = {1, 2, 3}, {3, 4, 5}
    print("集合交并差:", s1 & s2, s1 | s2, s1 - s2)


def builtins_and_mutability():
    """常用内置函数与可变/不可变对象对比。"""
    data = [5, 2, 8, 1]
    print("len/max/min/sum:", len(data), max(data), min(data), sum(data))
    print("reversed:", list(reversed(data)), " enumerate:", list(enumerate(data)))
    print("zip:", list(zip([1, 2], ["a", "b"])))
    a = [1, 2]          # 可变对象
    b = a
    b.append(3)
    print("可变对象 a,b:", a, b, " 同一对象:", a is b)
    s = "abc"           # 不可变对象
    t = s
    t += "d"
    print("不可变对象 s,t:", s, t, " 同一对象:", s is t)


def main():
    create_and_type()
    list_dict_set()
    builtins_and_mutability()


if __name__ == "__main__":
    main()
