# -*- coding: utf-8 -*-
"""
实验十二 文件操作（二） - 任务2
将列表/字典保存为 JSON 文件，再读取恢复为 Python 对象。
演示 json 模块的 dump / load 及中文编码处理。
"""

import json
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
FILE_PATH = os.path.join(DATA_DIR, "task12_2_数据.json")


def save_json(path, data):
    """把 Python 对象序列化为 JSON 文件（ensure_ascii=False 保留中文）"""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_json(path):
    """从 JSON 文件恢复为 Python 对象"""
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def main():
    """主函数：保存列表+字典，再读回验证"""
    print("===== 列表字典存 JSON =====")
    os.makedirs(DATA_DIR, exist_ok=True)

    data = {
        "姓名": "张三",
        "年龄": 20,
        "课程": ["语文", "数学", "英语"],
        "成绩": {"语文": 88, "数学": 92, "英语": 79},
    }
    save_json(FILE_PATH, data)
    print("已保存到 JSON 文件。")

    restored = load_json(FILE_PATH)
    print("--- 从 JSON 恢复的数据 ---")
    print(f"姓名：{restored['姓名']}，年龄：{restored['年龄']}")
    print(f"课程：{restored['课程']}")
    print(f"成绩：{restored['成绩']}")
    print(f"类型校验：{type(restored).__name__} / {type(restored['课程']).__name__}")


if __name__ == "__main__":
    main()
