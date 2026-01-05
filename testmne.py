import os
import subprocess
import json

# === 配置区域 ===
# EDF 所在目录
EDF_DIR = r"C:\Users\jiang\Documents\测试数据11.16\数据"

# gpt2ref.exe 的路径：
# 1）如果脚本和 gpt2ref.exe 放在同一个目录里，用下面这一行就行：
GPT_EXE = r"C:\Users\jiang\Downloads\gpt2ref\gpt2ref\dist\gpt2ref\gpt2ref.exe"
# 2）否则改成绝对路径，例如：
# GPT_EXE = r"C:\Users\jiang\Downloads\gpt2ref\gpt2ref.exe"

# 输出的大 JSON 文件名（会保存在 EDF_DIR 目录下）
OUTPUT_JSON = "gpt2ref_results.json"


def main():
    results = {}

    for root, dirs, files in os.walk(EDF_DIR):
        for name in files:
            if not name.lower().endswith(".edf"):
                continue

            full_path = os.path.join(root, name)
            # 相对路径做 key，方便区分子目录
            rel_path = os.path.relpath(full_path, EDF_DIR)

            print(f"运行: {rel_path}")

            # 调用: gpt2ref.exe CBA "文件路径"
            proc = subprocess.run(
                [GPT_EXE, "CBA", full_path],
                capture_output=True,
                text=True,        # 用系统默认编码（在简体中文 Windows 下一般是 gbk）
                errors="ignore",  # 避免编码错误直接抛异常
            )

            if proc.returncode != 0:
                # 如果出错，把错误信息也收进去，方便排查
                output = {
                    "ok": False,
                    "returncode": proc.returncode,
                    "stdout": proc.stdout.strip(),
                    "stderr": proc.stderr.strip(),
                }
            else:
                # 正常情况：把模型原始输出保存为字符串
                output = {
                    "ok": True,
                    "stdout": proc.stdout.strip(),
                }

            results[rel_path] = output

    out_path = os.path.join(EDF_DIR, OUTPUT_JSON)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print(f"\n完成，结果已保存到: {out_path}")


if __name__ == "__main__":
    main()
