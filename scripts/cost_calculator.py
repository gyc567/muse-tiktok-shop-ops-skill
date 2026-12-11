#!/usr/bin/env python3
"""商拍成本计算器：算清 AI 流水线一单 SKU 的算力成本，并与传统影棚对比。

全部单价来自教程原文（LiEvancool 实测，Kling / 火山方舟官方定价页）：
  Kling Image 4.0 单张：2K 约 0.44 元，4K 约 0.67 元，8K 约 1.12 元
  Kling 参考图输入费：每张 0.8 Units；1 Unit ≈ 0.028 元
      （按原文 180 天标准包 1 折算：300 美元买 78,216 Units，约 0.00384 美元/Unit）
  Kling 详情页长图：2K 整页约 6.1 元
  Seedance 2.5 Flash：720P 约 0.99 元/秒，480P 约 0.44 元/秒
原文一轮实测（3 张白底 + 1 张模特母版输入 3.2 Units，8 张 4K 组图 192 Units，
1 张 2K 详情页 223.2 Units）共 418.4 Units，折合人民币不到 12 元；
按 3 倍抽卡挑最优成片，整套静图加详情页也压在 40 元以内。
原文全流水线区间：AI 120-250 元；传统影棚单 SKU 3,000-12,000 元，排期 3-7 天。
一条能直接投流的 30 秒成片算力通常落在 80-200 元（2-3 轮抽卡与局部返工）。

纯标准库，无需 API Key。用法示例：
    python3 scripts/cost_calculator.py
    python3 scripts/cost_calculator.py --sku-count 10 --photos-4k 8 \\
        --detail-pages-2k 1 --video-seconds 30 --video-flash 720p --draws 3
"""

import argparse
import sys

# 单价（元），全部来自教程原文
PRICE_2K = 0.44
PRICE_4K = 0.67
PRICE_8K = 1.12
UNIT_CNY = 0.028          # 1 Unit ≈ 0.028 元
REF_UNITS = 0.8           # 每张参考图输入费 0.8 Units
DETAIL_2K = 6.1           # 2K 详情页整页约 6.1 元
FLASH_720P_PER_SEC = 0.99
FLASH_480P_PER_SEC = 0.44

TRADITIONAL_MIN = 3000.0  # 传统影棚单 SKU 下限
TRADITIONAL_MAX = 12000.0  # 传统影棚单 SKU 上限
AI_PIPELINE_MIN = 120.0   # 原文全流水线区间下限
AI_PIPELINE_MAX = 250.0   # 原文全流水线区间上限


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="算清 AI 商拍流水线一单 SKU 的算力成本，并与传统影棚对比。"
    )
    parser.add_argument("--sku-count", type=int, default=1,
                        help="SKU 数量（默认：1）")
    parser.add_argument("--photos-2k", type=int, default=0,
                        help="2K 组图张数（默认：0）")
    parser.add_argument("--photos-4k", type=int, default=8,
                        help="4K 组图张数（默认：8，来源：原文一轮实测）")
    parser.add_argument("--photos-8k", type=int, default=0,
                        help="8K 组图张数（默认：0）")
    parser.add_argument("--ref-images", type=int, default=4,
                        help="参考图张数（默认：4，即 3 张白底 + 1 张模特母版）")
    parser.add_argument("--detail-pages-2k", type=int, default=1,
                        help="2K 详情页张数（默认：1，来源：原文一轮实测）")
    parser.add_argument("--video-seconds", type=int, default=30,
                        help="带货视频时长（秒，默认：30）")
    parser.add_argument("--video-flash", choices=["720p", "480p"], default="720p",
                        help="Seedance Flash 清晰度（默认：720p，约 0.99 元/秒）")
    parser.add_argument("--draws", type=int, default=1,
                        help="抽卡倍数（默认：1；原文：按 3 倍抽卡也压在 40 元以内，指静图+详情页）")
    args = parser.parse_args(argv)

    if args.sku_count < 1 or args.draws < 1:
        print("--sku-count 与 --draws 必须 ≥ 1", file=sys.stderr)
        return 2

    photo_cost = (args.photos_2k * PRICE_2K + args.photos_4k * PRICE_4K
                  + args.photos_8k * PRICE_8K) * args.draws
    ref_cost = args.ref_images * REF_UNITS * UNIT_CNY * args.draws
    detail_cost = args.detail_pages_2k * DETAIL_2K * args.draws
    still_total = photo_cost + ref_cost + detail_cost
    video_rate = FLASH_720P_PER_SEC if args.video_flash == "720p" else FLASH_480P_PER_SEC
    video_cost = args.video_seconds * video_rate * args.draws
    per_sku = still_total + video_cost
    total = per_sku * args.sku_count
    trad_total_min = TRADITIONAL_MIN * args.sku_count
    trad_total_max = TRADITIONAL_MAX * args.sku_count

    print("=" * 68)
    print(f"AI 商拍成本账（单 SKU，抽卡 {args.draws} 倍）")
    print("=" * 68)
    print(f"  组图：{args.photos_2k}×2K @{PRICE_2K}元 + {args.photos_4k}×4K @{PRICE_4K}元"
          f" + {args.photos_8k}×8K @{PRICE_8K}元 = {photo_cost:.2f} 元")
    print(f"  参考图输入：{args.ref_images} 张 × 0.8 Units × {UNIT_CNY} 元/Unit = {ref_cost:.2f} 元")
    print(f"  详情页：{args.detail_pages_2k}×2K @{DETAIL_2K}元 = {detail_cost:.2f} 元")
    print(f"  静图 + 详情页小计：{still_total:.2f} 元")
    print(f"  带货视频：{args.video_seconds} 秒 × {video_rate} 元/秒"
          f"（Seedance Flash {args.video_flash}）= {video_cost:.2f} 元")
    print(f"  单 SKU 算力合计：{per_sku:.2f} 元")
    print(f"  {args.sku_count} 个 SKU 合计：{total:.2f} 元")
    print()
    print("对照（来源：教程原文实测）：")
    print(f"  原文一轮实测：418.4 Units ≈ 11.7 元（不到 12 元）；"
          f"3 倍抽卡静图+详情页 < 40 元。")
    print(f"  原文全流水线区间：{AI_PIPELINE_MIN:.0f}-{AI_PIPELINE_MAX:.0f} 元/SKU；"
          f"30 秒成片 2-3 轮抽卡通常 80-200 元。")
    print(f"  传统影棚：{TRADITIONAL_MIN:.0f}-{TRADITIONAL_MAX:.0f} 元/SKU，"
          f"排期 3-7 天；{args.sku_count} 个 SKU = "
          f"{trad_total_min:,.0f}-{trad_total_max:,.0f} 元。")
    if total > 0:
        print(f"  本次方案约为传统影棚的 {total / trad_total_max * 100:.1f}%"
              f"-{total / trad_total_min * 100:.1f}%（按传统上下限折算）。")
    print()
    print("提醒：算力只是底层成本。交付前留 20-30 分钟人工收尾"
          "（Photoshop 统一校色、修边、补合规元数据），AI 直出图不要直接发给客户。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
