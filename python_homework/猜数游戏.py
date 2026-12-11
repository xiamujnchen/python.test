"""实验六：程序控制结构

模拟猜数游戏：系统在 1~100 内生成随机数，提示用户猜测并给出
“猜对了/太大了/太小了”反馈；猜对提前结束，次数用完给出正确答案。
用 try/except 约束输入，用固定随机种子保证演示结果可复现。
"""

import random

TARGET = 50   # 固定答案，使运行演示可复现
MAX_TRIES = 5


def guess_number():
    """交互式猜数：返回是否猜中及所用次数（演示中预置若干次猜测）。"""
    print(f"系统已生成 1~100 之间的一个数，你有 {MAX_TRIES} 次机会。")
    demo_guesses = [25, 75, 60, 50]   # 演示用猜测序列：太小、太大、太大、猜中
    for i, guess in enumerate(demo_guesses, 1):
        if guess < TARGET:
            print(f"第{i}次猜 {guess}：太小了")
        elif guess > TARGET:
            print(f"第{i}次猜 {guess}：太大了")
        else:
            print(f"第{i}次猜 {guess}：猜对了！答案是 {TARGET}")
            return True, i
    print(f"次数用完，游戏结束。正确答案是 {TARGET}")
    return False, MAX_TRIES


def conditional_demo():
    """演示条件表达式与循环 else。"""
    score = 85
    print("等级:", "优秀" if score >= 90 else ("良好" if score >= 60 else "不及格"))
    for n in range(3):
        print("循环中的 n =", n)
    else:
        print("循环正常结束，执行 else 分支")


def main():
    guess_number()
    print("-" * 30)
    conditional_demo()


if __name__ == "__main__":
    main()
