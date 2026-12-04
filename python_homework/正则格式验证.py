"""题目 (1)：使用正则表达式验证手机号、邮箱、身份证号等常见格式。

数据源：data/01_待验证清单.csv（列：序号, 类型, 取值）。
要点：一律用 fullmatch 做「整个字符串」校验；用 [0-9] 而不是 \\d，
      因为 Python 的 \\d 默认能匹配全角数字（如 1381234567８），会造成误判。
"""

import csv
import re
from pathlib import Path

DATA = Path(__file__).parent / "data" / "01_待验证清单.csv"

# 手机号：1 开头，第二位 3-9，共 11 位 ASCII 数字
PHONE_RE = r"1[3-9][0-9]{9}"

# 邮箱：用户名和域名各段都只能以字母/数字开头结尾，避免首尾点、连续点；
#       顶级域至少 2 位字母，可挡住 abc@qq.c
EMAIL_RE = (
    r"[A-Za-z0-9_]+(?:[._-][A-Za-z0-9_]+)*"   # 用户名
    r"@"
    r"[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*"          # 域名主体
    r"(?:\.[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*)*"  # 中间可有若干个 .段
    r"\.[A-Za-z]{2,}"                          # 顶级域
)

# 身份证：6 位地区码 + 8 位出生日期 + 3 位顺序码 + 1 位校验位(数字或大写 X)。
#         出生日期用分支限制月份 01-12、日期 01-31，可挡住 19981307 这类非法月份。
ID_RE = (
    r"[1-9][0-9]{5}"                    # 地区码
    r"(?:19|20)[0-9]{2}"                # 年份 19xx / 20xx
    r"(?:0[1-9]|1[0-2])"                # 月份
    r"(?:0[1-9]|[12][0-9]|3[01])"       # 日期
    r"[0-9]{3}"                         # 顺序码
    r"[0-9X]"                           # 校验位
)

VALIDATORS = {"手机号": PHONE_RE, "邮箱": EMAIL_RE, "身份证号": ID_RE}


def is_valid(kind, value):
    """按类型选用对应正则，用 fullmatch 判断取值是否完全匹配。"""
    pattern = VALIDATORS.get(kind)
    return bool(pattern and re.fullmatch(pattern, value))


def main():
    print("=== 格式验证结果 ===")
    stats = {}
    with DATA.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            kind = row["类型"]
            ok = is_valid(kind, row["取值"])
            total, passed = stats.get(kind, (0, 0))
            stats[kind] = (total + 1, passed + ok)
            flag = "合法" if ok else "非法"
            print(f"{row['序号']:>2}. [{kind}] {row['取值']:<24} -> {flag}")

    print("\n=== 各类通过率 ===")
    for kind, (total, passed) in stats.items():
        print(f"{kind}: {passed}/{total}")


if __name__ == "__main__":
    main()
