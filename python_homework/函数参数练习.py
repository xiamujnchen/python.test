"""任务2：练习默认参数、关键字参数、可变参数 *args 与 **kwargs。

演示四种参数形式的定义与调用方法。
"""


def greet(name, greeting="你好"):
    """默认参数：greeting 不传时使用默认值。"""
    return f"{greeting}，{name}！"


def introduce(name, age, city):
    """关键字参数：调用时用 形参名=值 指定，顺序可任意。"""
    return f"我叫{name}，{age}岁，来自{city}。"


def total(*nums):
    """可变位置参数 *args：接收任意多个位置实参并求和。"""
    return sum(nums)


def build_profile(**info):
    """可变关键字参数 **kwargs：接收任意多个 键=值 实参。"""
    return info


def main():
    print(greet("小明"))
    print(greet("小红", greeting="早上好"))
    print(introduce(city="北京", name="小刚", age=20))
    print("总和:", total(1, 2, 3, 4, 5))
    print("档案:", build_profile(name="小丽", age=18, hobby="读书"))


if __name__ == "__main__":
    main()
