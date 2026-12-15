import os
import subprocess
from pathlib import Path

# 自动获取项目根目录
PROJECT_PATH = Path(__file__).resolve().parents[3]

# 排除不需要统计的目录
EXCLUDED_DIRS = {
    ".git",
    "uv-cache-git",
    "__pycache__"
}


def count_files():
    """统计项目文件数量"""
    py_count = 0
    md_count = 0
    other_count = 0

    for root, dirs, files in os.walk(PROJECT_PATH):
        dirs[:] = [
            d for d in dirs
            if d not in EXCLUDED_DIRS
        ]

        for file in files:
            if file.endswith(".py"):
                py_count += 1
            elif file.endswith(".md"):
                md_count += 1
            else:
                other_count += 1

    return py_count, md_count, other_count


def show_directory():
    """显示项目目录结构"""
    print("\n========== 项目目录结构 ==========")

    for root, dirs, files in os.walk(PROJECT_PATH):
        dirs[:] = [
            d for d in dirs
            if d not in EXCLUDED_DIRS
        ]

        level = len(Path(root).relative_to(PROJECT_PATH).parts)
        indent = "    " * level

        print(f"{indent}{Path(root).name}/")

        for file in files:
            print(f"{indent}    {file}")


def check_git():
    """检查 Git 状态"""
    print("\n========== Git 仓库状态 ==========")

    try:
        branch = subprocess.check_output(
            ["git", "branch", "--show-current"],
            cwd=PROJECT_PATH,
            text=True
        ).strip()

        status = subprocess.check_output(
            ["git", "status", "--short"],
            cwd=PROJECT_PATH,
            text=True
        ).strip()

        print("当前分支：", branch or "未创建分支")
        print("工作区状态：")

        print(status if status else "工作区干净")

    except FileNotFoundError:
        print("未找到 Git，请检查是否安装。")

    except subprocess.CalledProcessError as e:
        print("Git 检查失败：", e)


def main():
    print("========== Python 项目检查工具 ==========")
    print("项目路径：", PROJECT_PATH)

    py, md, other = count_files()

    print("\n========== 文件统计 ==========")
    print("Python 文件：", py)
    print("Markdown 文件：", md)
    print("其他文件：", other)
    print("文件总数：", py + md + other)

    show_directory()
    check_git()

    print("\n项目检查完成！")


if __name__ == "__main__":
    main()