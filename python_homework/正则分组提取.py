"""题目 (4)：使用分组提取 URL、日期等结构化信息。

数据源：data/04_访问日志.txt（每行：日期 时间 IP 方法 URL 状态码 耗时）。
要点：用一个带命名分组的正则一次性拆出 7 个字段，
      再对 URL 用分组拆出协议、主机、路径、查询参数。
"""

import re
from pathlib import Path

DATA = Path(__file__).parent / "data" / "04_访问日志.txt"

# 命名分组：日期 / 时间 / IP / 方法 / URL / 状态码 / 耗时
LOG_RE = re.compile(
    r"(?P<date>\d{4}-\d{2}-\d{2})\s+"
    r"(?P<time>\d{2}:\d{2}:\d{2})\s+"
    r"(?P<ip>\d{1,3}(?:\.\d{1,3}){3})\s+"
    r"(?P<method>[A-Z]+)\s+"
    r"(?P<url>\S+)\s+"
    r"(?P<status>\d{3})\s+"
    r"(?P<cost>\d+\.\d+)"
)

# URL 分组：协议 / 域名(可含端口) / 路径 / 查询串
URL_RE = re.compile(
    r"(?P<scheme>https?)://(?P<host>[^/\s]+)"
    r"(?P<path>/[^\s?]*)?(?:\?(?P<query>\S*))?"
)


def parse_log(line):
    """解析一行日志，返回字段字典；不匹配返回 None。"""
    m = LOG_RE.match(line.strip())
    return m.groupdict() if m else None


def split_url(url):
    """把 URL 拆成协议、主机、路径、查询参数四部分。"""
    m = URL_RE.match(url)
    return m.groupdict() if m else None


def main():
    lines = DATA.read_text(encoding="utf-8").splitlines()
    ok = 0
    print("=== 逐行解析 ===")
    for line in lines:
        fields = parse_log(line)
        if not fields:
            print(f"无法解析：{line}")
            continue
        ok += 1
        print(f"{fields['date']} {fields['time']} | {fields['ip']:<14} "
              f"{fields['method']:<6} {fields['status']} {fields['cost']}s | {fields['url']}")

    print(f"\n成功解析 {ok}/{len(lines)} 行")

    print("\n=== URL 结构拆解（前 3 条） ===")
    for line in lines[:3]:
        fields = parse_log(line)
        if fields:
            parts = split_url(fields["url"])
            print(f"{fields['url']}\n  -> {parts}")


if __name__ == "__main__":
    main()
