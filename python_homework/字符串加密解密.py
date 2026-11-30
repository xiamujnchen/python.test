"""题目 (5)：综合小程序——字符串加密/解密（凯撒密码）。

思路：把每个英文字母按固定位数偏移，实现加密；反向偏移即可解密。
非字母字符（数字、空格、标点、中文）原样保留。
"""


def caesar(text, shift):
    """对英文字母做凯撒位移，shift 为正表示加密，为负表示解密。"""
    result = []
    for ch in text:
        if "a" <= ch <= "z":
            result.append(chr((ord(ch) - ord("a") + shift) % 26 + ord("a")))
        elif "A" <= ch <= "Z":
            result.append(chr((ord(ch) - ord("A") + shift) % 26 + ord("A")))
        else:
            result.append(ch)  # 其他字符不变
    return "".join(result)


def main():
    print("=== 凯撒密码加密/解密小程序 ===")
    text = input("请输入要处理的字符串：")
    shift = int(input("请输入偏移位数（如 3）："))

    encrypted = caesar(text, shift)
    decrypted = caesar(encrypted, -shift)

    print(f"加密结果：{encrypted}")
    print(f"解密还原：{decrypted}")


if __name__ == "__main__":
    main()
