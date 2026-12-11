#!/usr/bin/env python3
"""选品助手：生成喂给 Muse 的选品指令，并输出候选品类登记表模板。

指令措辞来自教程（梨子原文）：
“分析 2026 年 Q4 美国市场家居品类，找出搜索量大但竞争度低、
客单价在 30-80 美元、退货率低于 10% 的细分机会，输出 10 个候选品类并说明理由。”
本脚本把其中的市场、品类、客单价区间、退货率上限参数化，其余措辞不变。

登记表列头来自教程“我的加法”：品类、客单价、退货率、竞争度、
供应链是否稳定、合规风险、毛利测算、结论。

纯标准库，无需 API Key。用法示例：
    python3 scripts/product_select.py
    python3 scripts/product_select.py --market 美国 --category 宠物 \\
        --price-min 20 --price-max 60 --max-return-rate 8 \\
        --output reports/candidates.csv
"""

import argparse
import csv
import sys

COLUMNS = ["品类", "客单价", "退货率", "竞争度", "供应链是否稳定", "合规风险", "毛利测算", "结论"]


def _fmt_num(value):
    """30.0 显示为 30，30.5 保持 30.5。"""
    return str(int(value)) if float(value).is_integer() else str(value)


def build_prompt(market, category, price_min, price_max, max_return_rate):
    """选品指令：措辞照教程原文，只替换市场、品类和数字。"""
    return (
        f"分析 2026 年 Q4 {market}市场{category}品类，找出搜索量大但竞争度低、"
        f"客单价在 {_fmt_num(price_min)}-{_fmt_num(price_max)} 美元、"
        f"退货率低于 {_fmt_num(max_return_rate)}% 的细分机会，"
        "输出 10 个候选品类并说明理由。"
    )


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="生成 Muse 选品指令，并写出候选品类登记表 candidates.csv 模板。"
    )
    parser.add_argument("--market", default="美国", help="目标市场（默认：美国）")
    parser.add_argument("--category", default="家居", help="目标品类（默认：家居）")
    parser.add_argument("--price-min", type=float, default=30,
                        help="客单价下限（美元，默认：30，来源：教程原文）")
    parser.add_argument("--price-max", type=float, default=80,
                        help="客单价上限（美元，默认：80，来源：教程原文）")
    parser.add_argument("--max-return-rate", type=float, default=10,
                        help="退货率上限（%%，默认：10，来源：教程原文）")
    parser.add_argument("--output", default="candidates.csv",
                        help="登记表输出路径（默认：candidates.csv）")
    args = parser.parse_args(argv)

    prompt = build_prompt(args.market, args.category, args.price_min,
                          args.price_max, args.max_return_rate)
    print("=" * 60)
    print("选品指令（复制给 Muse）：")
    print("=" * 60)
    print(prompt)
    print()
    print("喂给 Muse 之前，先准备好三类数据（来源：教程原文）：")
    print("  1. 平台榜单：亚马逊 Best Sellers、TikTok Shop 热销榜、Shopee 类目榜")
    print("  2. 社媒趋势：TikTok、Instagram 话题热度")
    print("  3. 搜索数据：Google Trends、关键词工具")
    print()
    print("AI 给的是候选清单，最终决策靠人，重点查三件事（来源：教程原文）：")
    print("  1. 供应链能不能稳定供货")
    print("  2. 有没有专利 / 合规雷区")
    print("  3. 毛利算下来能不能覆盖广告费")
    print()
    print("品类红绿灯（来源：教程原文）：优先家居、宠物、户外；避开 3C、美妆。")

    rows = [[f"候选 {i}", "", "", "", "", "", "", "待填写"] for i in range(1, 11)]
    try:
        with open(args.output, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.writer(f)
            writer.writerow(COLUMNS)
            writer.writerows(rows)
    except OSError as exc:
        print(f"写登记表失败：{exc}", file=sys.stderr)
        return 1
    print()
    print(f"候选品类登记表已写入：{args.output}（10 行模板，列：{'、'.join(COLUMNS)}）")
    print("把 Muse 返回的 10 个候选填进去，7 列都填满再讨论（教程“我的加法”）。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
