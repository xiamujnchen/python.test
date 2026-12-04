r"""题目 (3)：使用 re.sub() 完成敏感词替换或空白压缩。

数据源：data/03_违规留言.txt。
要点：敏感词统一替换为「***」；空白压缩把连续空格/制表符/全角空格压成单个空格。
      注意这里按行处理，避免 \s+ 把换行也吃掉导致行结构丢失。
"""

import re
from pathlib import Path

DATA = Path(__file__).parent / "data" / "03_违规留言.txt"

# 常见违规敏感词
SENSITIVE_WORDS = ["广告", "加微信", "微信", "代考", "代写", "兼职刷单",
                   "点击链接", "免费领取", "QQ", "优惠券"]
SENSITIVE_RE = re.compile("|".join(re.escape(w) for w in SENSITIVE_WORDS))
# 连续空白（空格、制表符、全角空格 U+3000），不含换行
SPACE_RE = re.compile(r"[ \t\u3000]+")


def mask_sensitive(text):
    """把所有敏感词替换为等长的星号。"""
    return SENSITIVE_RE.sub(lambda m: "*" * len(m.group()), text)


def compress_space(text):
    """逐行压缩连续空白为单个空格，并去掉行首行尾空白。"""
    lines = text.splitlines()
    cleaned = [SPACE_RE.sub(" ", line).strip() for line in lines]
    return "\n".join(line for line in cleaned if line)


def main():
    text = DATA.read_text(encoding="utf-8")

    print("=== 敏感词替换后 ===")
    masked = mask_sensitive(text)
    print(masked)

    print("\n=== 空白压缩后 ===")
    print(compress_space(text))

    print("\n=== 两项都处理后 ===")
    print(compress_space(masked))


if __name__ == "__main__":
    main()
