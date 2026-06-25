"""生成测试文件的脚本"""

import os
import random
import string

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def random_text(length=50):
    return ''.join(random.choices(string.ascii_letters + string.digits + ' ', k=length))


def create_sample_files():
    print("正在生成测试文件...")

    # 1. 创建文本文件
    with open(os.path.join(BASE_DIR, "sample.txt"), "w", encoding="utf-8") as f:
        f.write("这是一个示例文本文件。\n")
        for i in range(10):
            f.write(f"第 {i+1} 行: {random_text()}\n")

    # 2. 创建 CSV 文件
    with open(os.path.join(BASE_DIR, "data.csv"), "w", encoding="utf-8") as f:
        f.write("id,name,age,score\n")
        for i in range(1, 11):
            name = ''.join(random.choices(string.ascii_lowercase, k=5))
            age = random.randint(18, 60)
            score = round(random.uniform(0, 100), 1)
            f.write(f"{i},{name},{age},{score}\n")

    # 3. 创建 JSON 文件
    import json
    data = {
        "title": "测试数据",
        "items": [
            {"id": i, "value": random_text(10), "status": random.choice(["active", "inactive"])}
            for i in range(1, 6)
        ]
    }
    with open(os.path.join(BASE_DIR, "data.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    # 4. 创建子目录和其中的文件
    sub_dir = os.path.join(BASE_DIR, "test_subdir")
    os.makedirs(sub_dir, exist_ok=True)
    for j in range(3):
        with open(os.path.join(sub_dir, f"note_{j+1}.md"), "w", encoding="utf-8") as f:
            f.write(f"# 笔记 {j+1}\n\n这是自动生成的笔记文件。\n")

    print("完成！生成了以下文件：")
    print("  - sample.txt")
    print("  - data.csv")
    print("  - data.json")
    print(f"  - test_subdir/ (内含 3 个 .md 文件)")


if __name__ == "__main__":
    create_sample_files()
