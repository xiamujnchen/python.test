"""任务4：使用 lambda 配合 map()、filter()、reduce() 处理列表。

map 做映射、filter 做筛选、reduce 做累积计算。
"""

from functools import reduce

NUMS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


def main():
    # map：对每个元素求平方
    squares = list(map(lambda x: x * x, NUMS))
    print("平方:", squares)

    # filter：筛选偶数
    evens = list(filter(lambda x: x % 2 == 0, NUMS))
    print("偶数:", evens)

    # reduce：累积求和
    total = reduce(lambda a, b: a + b, NUMS)
    print("求和:", total)

    # reduce 配合 lambda 求最大值
    maximum = reduce(lambda a, b: a if a > b else b, NUMS)
    print("最大值:", maximum)


if __name__ == "__main__":
    main()
