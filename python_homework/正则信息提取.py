"""题目 (2)：从混合文本中提取所有数字、英文单词或日期。

数据源：data/02_混合文本(1).txt。
要点：先单独提取三种写法的日期（2024-03-05 / 2024/4/8 / 2024年4月8日），
      再在剥掉日期的文本里提取数字，避免日期里的数字被重复统计。
"""

import re
from pathlib import Path

DATA = Path(__file__).parent / "data" / "02_混合文本(1).txt"

# 日期：4 位年 + (- 或 / 分隔的月日 | 中文 年/月/日)，月日允许 1~2 位
DATE_RE = r"[0-9]{4}(?:[-/][0-9]{1,2}[-/][0-9]{1,2}|年[0-9]{1,2}月[0-9]{1,2}日)"
# 数字：整数或小数
NUMBER_RE = r"[0-9]+(?:\.[0-9]+)?"
# 英文单词：允许内部连字符，如 ACM-ICPC、Python Cookbook
WORD_RE = r"[A-Za-z]+(?:-[A-Za-z]+)*"


def extract_dates(text):
    """提取所有日期，保留原文写法。"""
    return re.findall(DATE_RE, text)


def extract_numbers(text):
    """提取数字（含小数）；先剔除日期，避免日期中的数字被重复计入。"""
    return re.findall(NUMBER_RE, re.sub(DATE_RE, "", text))


def extract_words(text):
    """提取英文单词（保留连字符形式）。"""
    return re.findall(WORD_RE, text)


def main():
    text = DATA.read_text(encoding="utf-8")
    dates = extract_dates(text)
    numbers = extract_numbers(text)
    words = extract_words(text)

    print("=== 日期 ===")
    print("、".join(dates))
    print(f"共 {len(dates)} 处\n")

    print("=== 数字 ===")
    print("、".join(numbers))
    print(f"共 {len(numbers)} 处\n")

    print("=== 英文单词 ===")
    print("、".join(words))
    print(f"共 {len(words)} 处")


if __name__ == "__main__":
    main()
