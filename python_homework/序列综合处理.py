"""实验四：Python 序列（一）

任务：
1. 由两个整数列表 lstA、lstB 构造字典（以 lstA 元素为键、lstB 元素为值，取较短长度）
2. 输入列表，输出降序排列的新列表
3. 输入列表，输出所有整数连乘结果
4. 输入两个各含 2 个整数的坐标列表，输出两点曼哈顿距离
"""

from functools import reduce


def build_dict(lst_a, lst_b):
    """以 lstA 元素为键、lstB 元素为值构造字典，长度取较短者。"""
    n = min(len(lst_a), len(lst_b))
    return {lst_a[i]: lst_b[i] for i in range(n)}


def descending(lst):
    """返回降序排列的新列表。"""
    return sorted(lst, reverse=True)


def product(lst):
    """返回列表中所有整数的连乘结果。"""
    return reduce(lambda x, y: x * y, lst)


def manhattan(p1, p2):
    """返回两点之间的曼哈顿距离。"""
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])


def main():
    lst_a, lst_b = [1, 2, 3, 4], [10, 20, 30]
    print("任务1 构造字典:", build_dict(lst_a, lst_b))
    nums = [3, 1, 4, 1, 5]
    print("任务2 降序列表:", descending(nums))
    print("任务3 连乘结果:", product([2, 3, 4, 5]))
    print("任务4 曼哈顿距离:", manhattan([1, 2], [4, 6]))


if __name__ == "__main__":
    main()
