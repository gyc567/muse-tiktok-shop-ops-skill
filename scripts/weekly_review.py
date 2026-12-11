#!/usr/bin/env python3
"""每周复盘：读投流数据 CSV，按关键词和素材算 ROAS，找出烧钱项与胜出项。

CSV 列（固定）：date,keyword,spend,revenue,orders,creative
  date     日期，如 2026-12-08
  keyword  关键词
  spend    花费（美元）
  revenue  收入 / GMV（美元）
  orders   订单数
  creative 素材名称
ROAS = revenue / spend（spend 为 0 时不计算）。
烧钱关键词：ROAS < 1（花了钱没赚回来），按花费从高到低排。
胜出素材：ROAS ≥ 1 且有订单，按收入从高到低排。

每周复盘三个问题（来源：教程原文）：
  哪个关键词在烧钱、哪个素材在转化、哪个市场在增长。

纯标准库，无需 API Key。用法示例：
    python3 scripts/weekly_review.py --csv examples/weekly-example.csv
"""

import argparse
import csv
import sys
from collections import defaultdict

COLUMNS = ["date", "keyword", "spend", "revenue", "orders", "creative"]


def roas(revenue, spend):
    return (revenue / spend) if spend > 0 else None


def fmt_roas(value):
    return f"{value:.2f}" if value is not None else "—（无花费）"


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="每周投流复盘：按关键词和素材算 ROAS，找出烧钱项与胜出项。"
    )
    parser.add_argument("--csv", required=True, help="投流数据 CSV 路径（列：date,keyword,spend,revenue,orders,creative）")
    args = parser.parse_args(argv)

    rows = []
    try:
        with open(args.csv, newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            missing = [c for c in COLUMNS if c not in (reader.fieldnames or [])]
            if missing:
                print(f"CSV 缺少列：{', '.join(missing)}（需要：{','.join(COLUMNS)}）",
                      file=sys.stderr)
                return 1
            for row in reader:
                rows.append({
                    "date": row["date"],
                    "keyword": row["keyword"],
                    "creative": row["creative"],
                    "spend": float(row["spend"]),
                    "revenue": float(row["revenue"]),
                    "orders": int(float(row["orders"])),
                })
    except (OSError, ValueError) as exc:
        print(f"读取 CSV 失败：{exc}", file=sys.stderr)
        return 1

    if not rows:
        print("CSV 没有数据行。")
        return 0

    total_spend = sum(r["spend"] for r in rows)
    total_revenue = sum(r["revenue"] for r in rows)
    total_orders = sum(r["orders"] for r in rows)

    by_keyword = defaultdict(lambda: {"spend": 0.0, "revenue": 0.0, "orders": 0})
    by_creative = defaultdict(lambda: {"spend": 0.0, "revenue": 0.0, "orders": 0})
    for r in rows:
        for agg, key in ((by_keyword, r["keyword"]), (by_creative, r["creative"])):
            agg[key]["spend"] += r["spend"]
            agg[key]["revenue"] += r["revenue"]
            agg[key]["orders"] += r["orders"]

    print("=" * 68)
    print(f"每周复盘：共 {len(rows)} 行数据，"
          f"总花费 ${total_spend:.2f}，总收入 ${total_revenue:.2f}，"
          f"总订单 {total_orders}，整体 ROAS {fmt_roas(roas(total_revenue, total_spend))}")
    print("=" * 68)
    print("按关键词 ROAS：")
    for kw, v in sorted(by_keyword.items(),
                        key=lambda kv: (kv[1]["revenue"] / kv[1]["spend"]
                                        if kv[1]["spend"] else -1),
                        reverse=True):
        print(f"  {kw}：花费 ${v['spend']:.2f}，收入 ${v['revenue']:.2f}，"
              f"订单 {v['orders']}，ROAS {fmt_roas(roas(v['revenue'], v['spend']))}")
    print()
    print("按素材 ROAS：")
    for cr, v in sorted(by_creative.items(),
                        key=lambda kv: kv[1]["revenue"], reverse=True):
        print(f"  {cr}：花费 ${v['spend']:.2f}，收入 ${v['revenue']:.2f}，"
              f"订单 {v['orders']}，ROAS {fmt_roas(roas(v['revenue'], v['spend']))}")
    print()
    burning = [(kw, v) for kw, v in by_keyword.items()
               if v["spend"] > 0 and roas(v["revenue"], v["spend"]) < 1]
    burning.sort(key=lambda kv: kv[1]["spend"], reverse=True)
    print("烧钱关键词（ROAS < 1，按花费从高到低）：")
    if burning:
        for kw, v in burning:
            print(f"  {kw}：花费 ${v['spend']:.2f}，ROAS "
                  f"{fmt_roas(roas(v['revenue'], v['spend']))} —— 考虑降预算或停投")
    else:
        print("  无（本周没有 ROAS < 1 的关键词）。")
    print()
    winners = [(cr, v) for cr, v in by_creative.items()
               if v["orders"] > 0 and (roas(v["revenue"], v["spend"]) or 0) >= 1]
    winners.sort(key=lambda kv: kv[1]["revenue"], reverse=True)
    print("胜出素材（有订单且 ROAS ≥ 1，按收入从高到低）：")
    if winners:
        for cr, v in winners:
            print(f"  {cr}：收入 ${v['revenue']:.2f}，ROAS "
                  f"{fmt_roas(roas(v['revenue'], v['spend']))} —— 可以加大投放")
    else:
        print("  无（本周没有达标素材，先回第 4 步继续测素材）。")
    print()
    print("本周复盘三个问题（来源：教程原文）：")
    print("  1. 哪个关键词在烧钱？（见上：烧钱关键词）")
    print("  2. 哪个素材在转化？（见上：胜出素材）")
    print("  3. 哪个市场在增长？（本脚本只读投流 CSV；市场增长要结合平台榜单与选品数据判断）")
    print("用数据指导下一轮选品和备货，不要凭感觉加预算。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
