"""题目 (3)：对输入的字符串进行指定子串的查找、替换和分割连接。
"""


def main():
    text = input("请输入原始字符串：")
    sub = input("请输入要查找/替换的子串：")

    # 查找
    count = text.count(sub)
    first = text.find(sub)
    print(f"子串“{sub}”共出现 {count} 次，首次出现位置：{first}")

    # 替换
    new = input(f"请输入替换“{sub}”的新内容：")
    print("替换后：", text.replace(sub, new))

    # 分割与连接
    sep = input("请输入分割符（如空格或逗号）：")
    parts = text.split(sep)
    print("分割结果：", parts)
    print("用“-”重新连接：", "-".join(parts))


if __name__ == "__main__":
    main()
