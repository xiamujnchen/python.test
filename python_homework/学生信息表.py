"""题目 (4)：使用 f-string 格式化输出学生信息表（简单报表）。

演示 f-string 的对齐（<、>、^）、定宽（:10）、数值格式（:.1f）等常用写法。
"""

STUDENTS = [
    # 姓名, 学号, 语文, 数学, 英语
    ("张三", "2024001", 92, 88, 95),
    ("李四", "2024002", 78, 91, 80),
    ("王五", "2024003", 85, 76, 89),
]


def print_report(students):
    """用 f-string 打印一张对齐的学生成绩报表。"""
    header = f"{'姓名':<6}{'学号':<10}{'语文':>6}{'数学':>6}{'英语':>6}{'总分':>8}{'平均':>8}"
    print(header)
    print("-" * 50)
    for name, sid, chinese, math, english in students:
        total = chinese + math + english
        avg = total / 3
        print(f"{name:<6}{sid:<10}{chinese:>6}{math:>6}{english:>6}{total:>8}{avg:>8.1f}")
    print("-" * 50)


def main():
    print_report(STUDENTS)


if __name__ == "__main__":
    main()
