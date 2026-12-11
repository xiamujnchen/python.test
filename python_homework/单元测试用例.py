# -*- coding: utf-8 -*-
"""
实验十三 异常结构与程序调试、测试 - 任务5
使用 unittest 为函数编写至少 3 个测试用例并运行测试。
被测函数：加法、阶乘、判断素数。
运行方式：python 单元测试用例.py
"""

import unittest


def add(a, b):
    """加法函数"""
    return a + b


def factorial(n):
    """阶乘函数（递归）"""
    if n < 0:
        raise ValueError("n 不能为负数")
    return 1 if n in (0, 1) else n * factorial(n - 1)


def is_prime(n):
    """判断素数"""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


class TestFunctions(unittest.TestCase):
    """测试用例类：为三个函数编写多个测试"""

    def test_add(self):
        """测试加法：正数、负数、零"""
        self.assertEqual(add(1, 2), 3)
        self.assertEqual(add(-1, 1), 0)
        self.assertEqual(add(0, 0), 0)

    def test_factorial(self):
        """测试阶乘：0、5，以及负数抛异常"""
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial(5), 120)
        with self.assertRaises(ValueError):
            factorial(-1)

    def test_is_prime(self):
        """测试素数判断：素数、非素数、边界值"""
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(17))
        self.assertFalse(is_prime(1))
        self.assertFalse(is_prime(18))


if __name__ == "__main__":
    print("===== 单元测试用例 =====")
    unittest.main(verbosity=2)
