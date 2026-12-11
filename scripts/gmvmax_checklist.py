#!/usr/bin/env python3
"""GMV Max 投流检查清单：按官方教程逐项核对，投放前打勾再动手。

规则全部来自官方教程（2026-12-11 核验）：
  TikTok Shop Seller Academy《How to get started with advertising on TikTok Shop?》
  TikTok Ads Manager《Create Video Shopping Ads》《Tips for Video Shopping Ads》
  - 自 2025 年 7 月起，GMV Max 是 TikTok Shop 广告默认且唯一的广告系列类型；
    以前的 Product / Video / LIVE Shopping Ads（Shop 目的地）已不能再新建。
  - 新卖家首选 Product GMV Max；官方观测到 GMV Max 带来 +30% GMV 提升
    （官方观测值，不是承诺）。
  - 每组广告最多挂 20 个商品、最多 50 条视频。
  - 日预算，至少跑 7 天；首次投放建议预算至少为目标 CPA 的 50 倍。
  - ROI 目标至少保持 3 天再调整，不要一天改一次。
  - Live GMV Max 适合周直播 GMV 超过 1,000 美元的卖家。
  - 预算充足可立即测；预算有限先做自然流，用表现最好的自然视频小预算起投。

纯标准库，无需 API Key。用法示例：
    python3 scripts/gmvmax_checklist.py
    python3 scripts/gmvmax_checklist.py --target-cpa 8 --weekly-live-gmv 1200
"""

import argparse
import sys

LIVE_GMV_THRESHOLD = 1000.0  # Live GMV Max 门槛：周直播 GMV 超 1,000 美元
MIN_DAYS = 7                 # 至少跑 7 天
CPA_MULTIPLIER = 50          # 首投预算至少为目标 CPA 的 50 倍
ROI_HOLD_DAYS = 3            # ROI 目标至少保持 3 天
MAX_PRODUCTS = 20            # 每组最多 20 个商品
MAX_VIDEOS = 50              # 每组最多 50 条视频


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="GMV Max 投流前检查清单（规则来自 TikTok 官方教程）。"
    )
    parser.add_argument("--target-cpa", type=float, default=None,
                        help="目标 CPA（美元）；给出后算出首投预算建议 = 50 × 目标 CPA")
    parser.add_argument("--weekly-live-gmv", type=float, default=None,
                        help="周直播 GMV（美元）；给出后判断是否达到 Live GMV Max 门槛")
    args = parser.parse_args(argv)

    print("=" * 68)
    print("GMV Max 投流前检查清单（规则来源：TikTok 官方教程）")
    print("=" * 68)
    print("[ ] 1.  系列类型确认：自 2025 年 7 月起 GMV Max 是 TikTok Shop 广告"
          "默认且唯一的广告系列类型，旧的 Shop 目的地广告已不能再新建。")
    print("[ ] 2.  新卖家首选 Product GMV Max（官方推荐；官方观测 +30% GMV 提升，"
          "是观测值，不是承诺）。")
    print("[ ] 3.  先测出胜出视频再花钱：第 4 步 20 条素材中跑出的 2-3 条胜出素材，"
          "原样交给投流，不要重新拍。")
    print("[ ] 4.  爆款和新品分开建系列：爆款单独给 ROI 目标，新品可以放一组。")
    print(f"[ ] 5.  每组广告 ≤ {MAX_PRODUCTS} 个商品、≤ {MAX_VIDEOS} 条视频。")
    print(f"[ ] 6.  日预算，至少跑 {MIN_DAYS} 天。")
    if args.target_cpa is not None:
        print(f"[ ] 7.  首投预算 ≥ 目标 CPA 的 {CPA_MULTIPLIER} 倍："
              f"目标 CPA ${args.target_cpa:.2f} → 首投预算至少 "
              f"${args.target_cpa * CPA_MULTIPLIER:.2f}。")
    else:
        print(f"[ ] 7.  首投预算 ≥ 目标 CPA 的 {CPA_MULTIPLIER} 倍"
              "（用 --target-cpa 8 可算出具体数字）。")
    print(f"[ ] 8.  ROI 目标至少保持 {ROI_HOLD_DAYS} 天再调整，不要一天改一次。")
    if args.weekly_live_gmv is not None:
        ok = args.weekly_live_gmv > LIVE_GMV_THRESHOLD
        print(f"[{'✓' if ok else ' '}] 9.  Live GMV Max 门槛：周直播 GMV "
              f"${args.weekly_live_gmv:.2f} {'已超过' if ok else '未超过'} "
              f"${LIVE_GMV_THRESHOLD:.0f} —— "
              f"{'可以用 Live GMV Max。' if ok else '先用 Product GMV Max，直播 GMV 起来再说。'}")
    else:
        print(f"[ ] 9.  Live GMV Max 只适合周直播 GMV 超 ${LIVE_GMV_THRESHOLD:.0f} "
              "的卖家（用 --weekly-live-gmv 1200 可判断）。"
              "不做直播或直播 GMV 不够，先用 Product GMV Max。")
    print("[ ] 10. 测试费与放大费分开记账（教程“我的加法”）：测试费是花钱买答案，"
          "上限提前定好；放大费只给已验证的胜出素材。")
    print()
    print("投放后每周复盘：python3 scripts/weekly_review.py --csv <投流数据.csv>")
    print("复盘三问：哪个关键词在烧钱、哪个素材在转化、哪个市场在增长。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
