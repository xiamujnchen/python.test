"""任务5：编写并测试一个简单的装饰器，观察函数执行前后输出。

装饰器用闭包在原函数执行前后插入日志，不修改原函数本身。
"""

from functools import wraps


def log_call(func):
    """装饰器：在函数执行前后打印日志。"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[调用前] {func.__name__} 参数: {args}, {kwargs}")
        result = func(*args, **kwargs)
        print(f"[调用后] {func.__name__} 返回: {result}")
        return result
    return wrapper


@log_call
def add(a, b):
    """返回两数之和。"""
    return a + b


@log_call
def greet(name):
    """返回问候语。"""
    return f"你好，{name}！"


def main():
    add(3, 5)
    greet("小明")


if __name__ == "__main__":
    main()
