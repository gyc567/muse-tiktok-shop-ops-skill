#!/usr/bin/env python3
"""红线检查器：对 Listing 文案做启发式红线扫描，并打印必须人工复核的提醒。

规则全部来自教程原文（LiEvancool）与官方政策页：
  TikTok Shop 商品列表图 7 条红线（2026-09-24 更新）；
  TikTok Shop 美区 AIGC 政策（2026-11-04 更新，11 个品类）中的美妆类 4 禁；
  亚马逊 XMP contains-synthetic-performer 标签（2026-07-22）；
  抖音《人工智能生成合成内容标识办法》。

注意：本脚本是关键词启发式扫描，不是平台官方审核。
PASS 只表示“未命中可疑词”，MANUAL 表示“机器无法判断，必须人工核对”，
FAIL 表示“命中疑似违规词，改完再提交”。最终以官方最新政策页和人工复核为准。

纯标准库，无需 API Key。用法示例：
    python3 scripts/redline_check.py --text-file examples/listing-example.txt
    python3 scripts/redline_check.py --text-file examples/listing-example.txt \\
        --category 美妆
"""

import argparse
import sys

# 7 条列表图红线：(规则原文，触发词，是否可机器判断）
LISTING_RULES = [
    ("不得改变商品尺寸、颜色、材质与形状",
     ["看起来更大", "实际更大", "颜色更鲜艳", "加长版效果", "改色"],
     False),
    ("不得把亚克力、贴纸、装饰画这类 2D 平面商品渲染成假 3D 浮雕",
     ["3D 浮雕", "3D浮雕", "立体浮雕", "假 3D", "3D效果"],
     True),
    ("不得借人物或家具参照物夸大商品尺码",
     ["真人对比显大", "与真人同框显大", "模特对比夸大"],
     False),
    ("不得用真猫真狗替代猫玩具或毛绒玩具做视觉主体",
     ["真猫", "真狗", "真实宠物出镜"],
     True),
    ("不得复制商品数量制造套装假象",
     ["买一得三", "数量翻倍", "图片含多件实际单件"],
     False),
    ("材质和适配设备须与 SKU 属性一致",
     [],
     False),
    ("不得给静态商品加虚假发光或动画特效",
     ["发光特效", "闪烁特效", "动态光效", "虚假发光"],
     True),
]

# 美妆 / 护肤 / 护发 / 口腔 / 健康保健类 4 禁
BEAUTY_CATEGORIES = ["美妆", "护肤", "护发", "口腔", "健康", "个护", "美妆个护"]
BEAUTY_RULES = [
    ("禁：用 AI 人物或 AI 手做前后对比",
     ["前后对比", "使用前后", "before/after", "Before/After", "对比图见效"]),
    ("禁：用 AI 虚拟人上脸试色或涂抹护肤品",
     ["虚拟人试色", "AI 试色", "AI试色", "虚拟人上脸", "AI 上脸"]),
    ("禁：用 AI 医生或穿白大褂挂听诊器的虚拟专家背书",
     ["医生推荐", "专家背书", "白大褂", "听诊器", "医生同款"]),
    ("禁：在视频里承诺详情页（PDP）没写过的即时见效功能",
     ["立即见效", "马上见效", "7 天见效", "用一次就", "立刻变白", "瞬间见效"]),
]

LIVE_BAN = "直播间全面禁止 AI 语音和虚拟人带货（来源：TikTok Shop 美区 AIGC 政策，2026-11-04）。"
XMP_REMINDER = (
    "亚马逊提醒：商品图、视频或 A+ 页面里出现逼真的 AI 生成人物，上传前必须在文件 "
    "XMP 的 dc:subject 字段写入 contains-synthetic-performer（2026-07-22 起；纽约州合成表演者披露法案）。"
    "纯商品静物、真人实拍后用 AI 换背景、明显卡通插画不需要打这个标。"
    "坑：XMP 元数据很脆弱，Photoshop 选错导出预设或在线压缩会让字段无声消失"
    "（原文实测：写入后检测 True，标准 JPEG 压缩保存后变 False），交稿前务必终检整个文件夹。"
)
DOUYIN_REMINDER = (
    "抖音提醒：按《人工智能生成合成内容标识办法》，带货视频含 AI 合成画面必须在发布页"
    "主动勾选“内容由 AI 生成”，同时禁开全自动无人虚拟直播。"
)


def check_rules(text, rules):
    """返回 [(规则, 状态, 命中词)]，状态为 PASS / FAIL / MANUAL。
    规则元组为 (规则, 触发词) 或 (规则, 触发词, 是否可机器判断）。"""
    results = []
    for item in rules:
        rule_text, triggers = item[0], item[1]
        machine_checkable = item[2] if len(item) > 2 else True
        hits = [t for t in triggers if t.lower() in text.lower()]
        if hits:
            results.append((rule_text, "FAIL", hits))
        elif not machine_checkable:
            results.append((rule_text, "MANUAL", []))
        else:
            results.append((rule_text, "PASS", []))
    return results


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="对 Listing 文案做 TikTok Shop 红线启发式扫描（非官方审核）。"
    )
    parser.add_argument("--text-file", required=True, help="待检查的 Listing 文案文件路径")
    parser.add_argument("--category", default="通用",
                        help="商品类目；填美妆/护肤/护发/口腔/健康等时加查 AIGC 4 禁（默认：通用）")
    args = parser.parse_args(argv)

    try:
        with open(args.text_file, encoding="utf-8") as f:
            text = f.read()
    except OSError as exc:
        print(f"读取文案文件失败：{exc}", file=sys.stderr)
        return 1

    print("=" * 68)
    print(f"红线检查：{args.text_file}（类目：{args.category}）")
    print("=" * 68)
    print("TikTok Shop 商品列表图 7 条红线（2026-09-24 更新）：")
    results = check_rules(text, LISTING_RULES)
    fails = 0
    for rule_text, status, hits in results:
        extra = f" —— 命中：{', '.join(hits)}" if hits else (
            " —— 机器无法判断，人工核对" if status == "MANUAL" else "")
        print(f"  [{status}] {rule_text}{extra}")
        fails += status == "FAIL"

    if any(c in args.category for c in BEAUTY_CATEGORIES):
        print()
        print("美妆 / 护肤 / 护发 / 口腔 / 健康保健类 AIGC 4 禁（2026-11-04 更新）：")
        for rule_text, status, hits in check_rules(text, BEAUTY_RULES):
            extra = f" —— 命中：{', '.join(hits)}" if hits else ""
            print(f"  [{status}] {rule_text}{extra}")
            fails += status == "FAIL"
    else:
        print()
        print("（当前类目不属于美妆个护等 11 个 AIGC 政策类目，未加查 4 禁；"
              "如实际是美妆类，请用 --category 美妆 重查。）")
    print()
    print("直播红线：" + LIVE_BAN)
    print()
    print("提醒（每次出图 / 上架前必读）：")
    print("  " + XMP_REMINDER)
    print("  " + DOUYIN_REMINDER)
    print()
    if fails:
        print(f"结果：{fails} 条 FAIL —— 改完再提交。")
        return 1
    print("结果：未命中可疑词。但 PASS 不等于平台一定过审，MANUAL 项请人工逐条核对。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
