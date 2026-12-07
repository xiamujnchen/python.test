"""任务1：定义函数实现求最大值、素数判断、阶乘、斐波那契数列。

涵盖几个基础自定义函数：任意个数值求最大值、素数判定、
递归求阶乘、生成斐波那契数列。
"""


def max_value(*nums):
    """返回任意个数值参数中的最大值；无参数时返回 None。"""
    if not nums:
        return None
    best = nums[0]
    for n in nums[1:]:
        if n > best:
            best = n
    return best


def is_prime(n):
    """判断正整数 n 是否为素数，只检查到 sqrt(n)。"""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def factorial(n):
    """递归求 n 的阶乘；n 必须是非负整数。"""
    if not isinstance(n, int) or n < 0:
        raise ValueError("n 必须是非负整数")
    return 1 if n <= 1 else n * factorial(n - 1)


def fibonacci(count):
    """生成前 count 项斐波那契数列（0, 1, 1, 2, 3, ...）。"""
    seq = []
    a, b = 0, 1
    for _ in range(count):
        seq.append(a)
        a, b = b, a + b
    return seq


def main():
    print("最大值:", max_value(3, 9, 2, 17, 8))
    for n in (1, 2, 9, 17, 25):
        print(f"{n} 是素数吗?", is_prime(n))
    print("5! =", factorial(5))
    print("前 10 项斐波那契:", fibonacci(10))


if __name__ == "__main__":
    main()
