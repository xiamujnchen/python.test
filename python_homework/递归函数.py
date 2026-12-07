"""任务3：编写递归函数完成阶乘或汉诺塔问题。

递归函数需有明确的终止条件，并在每一步向终止条件逼近。
"""


def factorial(n):
    """递归求阶乘：n! = n * (n-1)!，终止条件 n<=1。"""
    if n < 0:
        raise ValueError("n 不能为负数")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def hanoi(n, source, auxiliary, target):
    """递归打印汉诺塔移动步骤：把 n 个盘从 source 移到 target。"""
    if n == 0:
        return
    hanoi(n - 1, source, target, auxiliary)  # 上面 n-1 个先移到辅助柱
    print(f"移动 {n} 号盘：{source} -> {target}")
    hanoi(n - 1, auxiliary, source, target)  # 再把 n-1 个从辅助柱移到目标柱


def main():
    print("5! =", factorial(5))
    print("--- 3 个盘的汉诺塔 ---")
    hanoi(3, "A", "B", "C")


if __name__ == "__main__":
    main()
