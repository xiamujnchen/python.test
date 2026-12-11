"""实验一：Python 安装与开发环境搭建

验证 Python 解释器版本、pip 可用性，演示脚本方式与交互式等价的
字符串输出，并用 f-string 打印环境信息，验证第三方包可正常导入。
"""

import sys
import platform


def show_environment():
    """打印解释器版本、平台与可执行文件位置。"""
    print("=" * 40)
    print("Hello, Python!")
    print("=" * 40)
    print("Python 版本：", sys.version.split()[0])
    print("解释器路径：", sys.executable)
    print("操作系统：", platform.system(), platform.release(), platform.machine())


def show_pip():
    """调用 pip 模块查看版本，验证包管理器可用。"""
    import subprocess
    result = subprocess.run(
        [sys.executable, "-m", "pip", "--version"],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    print("pip：", result.stdout.strip().splitlines()[0])


def verify_third_party():
    """尝试导入第三方包 numpy，验证安装成功。"""
    try:
        import numpy as np
        print("第三方包验证：numpy", np.__version__, "导入成功")
    except ImportError:
        print("第三方包验证：numpy 未安装（本环境可选）")


def main():
    show_environment()
    show_pip()
    verify_third_party()
    name = "Python 学习者"
    print(f"问候：你好，{name}！Python {sys.version_info.major}.{sys.version_info.minor} 已就绪。")


if __name__ == "__main__":
    main()
