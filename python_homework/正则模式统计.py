"""题目 (5)：编写程序统计文本中符合指定正则模式的字符串数量并输出结果。

数据源：data/05_课程评论.txt。
要点：用 findall 找出所有匹配，再用 collections.Counter 统计频次，
      并按数量从高到低输出。
"""

import re
from collections import Counter
from pathlib import Path

DATA = Path(__file__).parent / "data" / "05_课程评论.txt"

# 待统计的模式：话题标签 / 邮箱 / 手机号 / 文件名 / 正则方法名
PATTERNS = {
    "话题标签": re.compile(r"#[^#\s]+#"),
    "邮箱地址": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "手机号": re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)"),
    "数据文件名": re.compile(r"\d{2}_[\w()]+\.(?:txt|csv|docx)"),
    "re 方法名": re.compile(r"re\.[a-zA-Z]+"),
}


def count_pattern(text, pattern):
    """返回该模式的匹配总数与频次统计。"""
    found = pattern.findall(text)
    return len(found), Counter(found)


def main():
    text = DATA.read_text(encoding="utf-8")

    for name, pattern in PATTERNS.items():
        total, counter = count_pattern(text, pattern)
        print(f"=== {name}：共 {total} 处 ===")
        for item, count in counter.most_common():
            print(f"  {count:>2}  {item}")
        print()


if __name__ == "__main__":
    main()
