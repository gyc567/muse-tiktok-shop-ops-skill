#!/usr/bin/env python3
"""Listing 生成器：按官方标题公式生成标题、五点描述模板，并做毛利测算与自查。

标题公式来自 TikTok Shop Seller Academy 官方教程：
    品牌 + 产品类型 + 关键卖点 + 规格
官方正例：Stainless Steel Insulated Water Bottle, 500 ml, Blue。
官方反例：不要写全大写加感叹号的标题（如 AMAZING BOTTLE!!! BEST DEAL）。

毛利红线来自教程原文（梨子）：毛利低于 20% 的款别碰；
算账要把采购、物流、平台佣金、广告、退货全部算进去。
本脚本的毛利公式（我的加法，公式本身写在输出里）：
    毛利 = (售价 - 采购成本 - 平台佣金 - 物流 - 广告 - 售价 × 退货率) / 售价

纯标准库，无需 API Key。用法示例：
    python3 scripts/listing_builder.py --product examples/product-example.json
"""

import argparse
import json
import sys

# 自查词库（启发式规则，命中即告警，最终以官方规则和人工复核为准）
OFF_PLATFORM_WORDS = ["微信", "whatsapp", "WhatsApp", "官网", "独立站",
                       "http://", "https://", "www.", "二维码", "加我", "私聊下单"]
UNVERIFIED_CLAIM_WORDS = ["最好", "第一", "最强", "保证治愈", "100%有效",
                          "立即见效", "马上见效", "根治", "包治"]
MARGIN_FLOOR = 20.0  # 毛利红线 20%，来源：教程原文


def load_product(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    required = ["name", "brand", "type", "feature", "variation",
                "price", "cost", "platform_fee", "shipping", "return_rate"]
    missing = [k for k in required if k not in data]
    if missing:
        raise ValueError(f"产品 JSON 缺少字段：{', '.join(missing)}")
    return data


def build_title(p):
    """官方标题公式：品牌 + 产品类型 + 关键卖点 + 规格。"""
    parts = [p["brand"], p["type"], p["feature"], p["variation"]]
    return " ".join(str(x).strip() for x in parts if str(x).strip())


def build_five_points(p):
    """五点描述模板：每一点留一个填空，照着产品事实填。"""
    return [
        f"1. 产品是什么：{p['name']}，{p['feature']}，适合日常使用。",
        "2. 核心卖点：把最打动买家的一个卖点写成一句话（场景 + 痛点）。",
        "3. 规格与材质：写清尺寸、材质、颜色、包含件数，与实物一致。",
        "4. 使用场景：写 1-2 个具体场景，不要只写“高品质”“很好用”。",
        "5. 售后与承诺：只写详情页（PDP）里本来就有的承诺，不要多写功效。",
    ]


def self_check(title):
    """上架前自查（来源：教程“我的加法”三条 + 官方标题规范）。"""
    checks = []
    # 1. 全大写 / 感叹号：官方反例 AMAZING BOTTLE!!! BEST DEAL
    caps_tokens = [t for t in title.replace(",", " ").split()
                   if len(t) >= 3 and t.isalpha() and t.isupper()]
    bad = bool(caps_tokens) or "!!!" in title
    checks.append(("标题无全大写、无感叹号堆砌（官方规范）",
                   not bad,
                   f"命中：{caps_tokens}" if bad else "通过"))
    # 2. 站外引流信息：官方要求不得把用户引到站外
    hits = [w for w in OFF_PLATFORM_WORDS if w.lower() in title.lower()]
    checks.append(("标题无站外引流信息（微信/官网/链接/二维码等）",
                   not hits,
                   f"命中：{hits}" if hits else "通过"))
    # 3. 未经验证的功效宣称
    hits = [w for w in UNVERIFIED_CLAIM_WORDS if w in title]
    checks.append(("标题无未经验证的功效宣称（最好/第一/立即见效等）",
                   not hits,
                   f"命中：{hits}" if hits else "通过"))
    return checks


def margin_math(p):
    """毛利测算。return_rate 按小数计（如 0.08 = 8%）；大于 1 时按百分比理解。"""
    price = float(p["price"])
    cost = float(p["cost"])
    platform_fee = float(p["platform_fee"])
    shipping = float(p["shipping"])
    ads = float(p.get("ads", 0))
    return_rate = float(p["return_rate"])
    if return_rate > 1:
        return_rate = return_rate / 100.0
    return_loss = price * return_rate
    total_cost = cost + platform_fee + shipping + ads + return_loss
    gross = price - total_cost
    margin = (gross / price * 100.0) if price else 0.0
    return {
        "price": price, "cost": cost, "platform_fee": platform_fee,
        "shipping": shipping, "ads": ads, "return_rate": return_rate,
        "return_loss": return_loss, "total_cost": total_cost,
        "gross": gross, "margin": margin,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="按官方标题公式生成 Listing 标题与五点描述，并做毛利测算与自查。"
    )
    parser.add_argument("--product", required=True,
                        help="产品 JSON 文件路径（见 examples/product-example.json）")
    args = parser.parse_args(argv)

    try:
        product = load_product(args.product)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"读取产品文件失败：{exc}", file=sys.stderr)
        return 1

    title = build_title(product)
    print("=" * 60)
    print("Listing 标题（官方公式：品牌 + 产品类型 + 关键卖点 + 规格）")
    print("=" * 60)
    print(title)
    print()
    print("五点描述模板（按产品事实填空，不要编造功效）：")
    for line in build_five_points(product):
        print("  " + line)
    print()
    print("上架前自查（命中即 FAIL，改完再提交）：")
    all_pass = True
    for name, ok, detail in self_check(title):
        print(f"  [{'PASS' if ok else 'FAIL'}] {name} —— {detail}")
        all_pass = all_pass and ok
    print()
    m = margin_math(product)
    print("毛利测算（公式：毛利 = (售价 - 采购 - 平台佣金 - 物流 - 广告 - 售价×退货率) / 售价）")
    print(f"  售价：{m['price']:.2f}    采购成本：{m['cost']:.2f}    平台佣金：{m['platform_fee']:.2f}")
    print(f"  物流：{m['shipping']:.2f}    广告：{m['ads']:.2f}    "
          f"退货预期损失（售价 × {m['return_rate']:.0%}）：{m['return_loss']:.2f}")
    print(f"  总成本：{m['total_cost']:.2f}    毛利额：{m['gross']:.2f}    毛利率：{m['margin']:.1f}%")
    if m["margin"] < MARGIN_FLOOR:
        print(f"  ⚠ 警告：毛利率 {m['margin']:.1f}% 低于 20% 红线（来源：教程原文）——这款别碰。")
        all_pass = False
    else:
        print(f"  ✓ 毛利率 {m['margin']:.1f}% ≥ 20%，通过毛利红线。")
    print()
    print("官方上架最低线（来源：Seller Academy）：至少 5 张高清图（≥600×600），"
          "每款 1 条视频（20-60 秒）。")
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(main())
