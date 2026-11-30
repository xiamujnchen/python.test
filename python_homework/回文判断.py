"""题目 (2)：判断一个字符串是否为回文，并输出判断结果。

回文：正着读和倒着读一样的字符串，例如 "level"、"上海自来水来自海上"。
这里忽略大小写和标点、空格，只比较字母和数字。
"""


def is_palindrome(text):
    """忽略大小写和空白/标点，只保留字母和数字后判断是否回文。"""
    cleaned = [ch.lower() for ch in text if ch.isalnum()]
    return cleaned == cleaned[::-1]


def main():
    text = input("请输入一个字符串：")
    if is_palindrome(text):
        print(f"“{text}” 是回文。")
    else:
        print(f"“{text}” 不是回文。")


if __name__ == "__main__":
    main()
