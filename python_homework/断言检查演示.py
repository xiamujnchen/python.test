# -*- coding: utf-8 -*-
"""
实验十三 异常结构与程序调试、测试 - 任务3
使用 assert 进行简单断言检查。
演示断言在调试期验证假设、提前发现问题的作用。
"""


def add(a, b):
    """加法函数，用断言检查输入类型"""
    assert isinstance(a, (int, float)), "a 必须是数字"
    assert isinstance(b, (int, float)), "b 必须是数字"
    return a + b


def get_average(values):
    """求平均值，用断言确保列表非空"""
    assert len(values) > 0, "列表不能为空"
    return sum(values) / len(values)


def check_pass(score):
    """判断是否及格，用断言确保分数范围合法"""
    assert 0 <= score <= 100, "分数必须在 0-100 之间"
    return score >= 60


def main():
    """主函数：演示断言通过的情况，并捕捉断言失败"""
    print("===== 断言检查演示 =====")

    print("加法：", add(3, 5))
    print("平均值：", get_average([80, 90, 100]))
    print("是否及格：", check_pass(75))

    # 故意触发断言失败，用 try/except 捕获演示
    print("\n--- 故意触发断言失败 ---")
    try:
        get_average([])
    except AssertionError as e:
        print(f"捕获到断言错误：{e}")

    try:
        check_pass(120)
    except AssertionError as e:
        print(f"捕获到断言错误：{e}")


if __name__ == "__main__":
    main()
