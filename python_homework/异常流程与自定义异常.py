# -*- coding: utf-8 -*-
"""
实验十三 异常结构与程序调试、测试 - 任务2
使用 try/except/else/finally 观察执行流程，使用 raise 抛出自定义异常。
演示完整的异常处理流程与自定义异常类。
"""


class ScoreError(Exception):
    """自定义异常：分数不合法"""

    def __init__(self, score):
        self.score = score
        super().__init__(f"分数 {score} 不合法，应在 0-100 之间")


def check_score(score):
    """检查分数合法性，不合法则抛出自定义异常"""
    if not 0 <= score <= 100:
        raise ScoreError(score)
    return score


def divide_with_flow(a, b):
    """演示 try/except/else/finally 的完整流程"""
    try:
        result = a / b
    except ZeroDivisionError:
        print("  except：捕获到除零异常")
        return
    else:
        print(f"  else：无异常，结果 = {result}")
    finally:
        print("  finally：无论是否异常都会执行")


def main():
    """主函数：观察异常流程与自定义异常"""
    print("===== 异常流程与自定义异常 =====")

    print("--- 正常情况 ---")
    divide_with_flow(10, 2)
    print("--- 异常情况 ---")
    divide_with_flow(10, 0)

    print("\n--- 自定义异常 ---")
    for score in [88, 150]:
        try:
            print(f"分数 {score}：合法，{check_score(score)}")
        except ScoreError as e:
            print(f"分数 {score}：{e}")


if __name__ == "__main__":
    main()
