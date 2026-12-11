"""实验二：运算符、表达式与内置对象（一）

演示算术、比较、逻辑、位运算；计算两个数的和差积商整除余数幂；
验证运算符优先级；用 type()/isinstance()/int()/float()/round() 观察类型转换；
演示条件表达式 value1 if condition else value2。
"""

a, b = 13, 5


def arithmetic_ops():
    """算术运算符演示。"""
    print("a =", a, ", b =", b)
    print("加:", a + b, " 减:", a - b, " 乘:", a * b, " 除:", a / b)
    print("整除:", a // b, " 取余:", a % b, " 幂:", a ** b)


def compare_logic_bit():
    """比较、逻辑、位运算符演示。"""
    print("比较:", a > b, a < b, a == b, a != b, a >= b, a <= b)
    print("逻辑:", a > 0 and b > 0, a > 3 or b > 10, not (a == b))
    print("位运算: &", a & b, "|", a | b, "^", a ^ b, "~", ~a, "<<", a << 1, ">>", a >> 2)


def priority_and_types():
    """运算符优先级与内置类型转换。"""
    print("优先级: 2+3*4 =", 2 + 3 * 4, ", (2+3)*4 =", (2 + 3) * 4)
    print("type(3) =", type(3).__name__, ", type(3.0) =", type(3.0).__name__)
    print("isinstance(3, int) =", isinstance(3, int))
    print("int('42') =", int("42"), ", float('3.5') =", float("3.5"), ", round(3.14159, 2) =", round(3.14159, 2))
    print("条件表达式:", "偶数" if a % 2 == 0 else "奇数")


def main():
    arithmetic_ops()
    compare_logic_bit()
    priority_and_types()


if __name__ == "__main__":
    main()
