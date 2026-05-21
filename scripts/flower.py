#!/usr/bin/env python3
"""每日一花 · 摇花脚本"""

import json
import random
from datetime import date
from pathlib import Path

LIBRARY_PATH = Path(__file__).parent.parent / "flower_library.json"

def load_library():
    with open(LIBRARY_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def shake_flower(num: int = None):
    """摇花：返回花语条目"""
    lib = load_library()
    flowers = lib["flowers"]

    if num is not None:
        # 指定编号查询
        flower = next((f for f in flowers if f["id"] == num), None)
        if flower is None:
            return {"error": f"花号 {num} 不存在，范围 1-{lib['total']}"}
        return flower

    # 随机摇花：以日期为种子
    today = date.today()
    seed = today.month * today.day
    idx = seed % len(flowers)
    return flowers[idx]

def list_flowers():
    """列出所有花"""
    lib = load_library()
    return lib

def render_card(flower):
    """渲染花卡文本"""
    today = date.today().isoformat()
    lines = [
        "┏━━━━━━━━━━━━━━━━━━┓",
        "┃  🌸 每日一花 🌸  ┃",
        "┃                  ┃",
        f"┃   {flower['emoji']} {flower['name']}    ┃",
        f"┃   № {flower['id']:<11}┃",
        "┃                  ┃",
        f"┃ {flower['blessing']}  ┃",
        "┃                  ┃",
        f"┃  {today}        ┃",
        "┗━━━━━━━━━━━━━━━━━━┛",
    ]
    return "\n".join(lines)

if __name__ == "__main__":
    import sys
    num = int(sys.argv[1]) if len(sys.argv) > 1 else None
    flower = shake_flower(num)
    if "error" in flower:
        print(flower["error"])
    else:
        print(render_card(flower))