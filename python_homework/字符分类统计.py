"""题目 (1)：输入一个字符串，统计其长度、字母数、数字数、空格数及其他字符数。
"""


def classify_chars(text):
    """返回 (总长度, 字母数, 数字数, 空格数, 其他字符数)。"""
    letters = sum(1 for ch in text if ch.isalpha())
    digits = sum(1 for ch in text if ch.isdigit())
    spaces = text.count(" ")
    others = len(text) - letters - digits - spaces
    return len(text), letters, digits, spaces, others


def main():
    text = input("请输入一个字符串：")
    length, letters, digits, spaces, others = classify_chars(text)
    print(f"总长度　　：{length}")
    print(f"字母数　　：{letters}")
    print(f"数字数　　：{digits}")
    print(f"空格数　　：{spaces}")
    print(f"其他字符数：{others}")


if __name__ == "__main__":
    main()
