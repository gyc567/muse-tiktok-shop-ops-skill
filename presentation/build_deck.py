#!/usr/bin/env python3
"""Build presentation/muse-tiktok-shop-ops.pptx (18 slides, 16:9).

Design: dark navy #0B2A5B cover and title bands, white content slides,
gold accent #C9A227, font Arial. Body >= 18pt, titles >= 28pt.
Images: tutorial webp files (1152x2048 portrait) are center-cropped with PIL
to the right-side frame aspect and saved as JPG in presentation/assets/;
never stretched. Only the slide-number footer is smaller (14pt).

Source images live outside the repo. Point MUSE_DECK_SRC_IMG_DIR at them to
re-crop; if they are absent the committed assets/*.jpg are reused as-is.

Usage:  python3 presentation/build_deck.py
Output: presentation/muse-tiktok-shop-ops.pptx
"""

import os
import sys

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
# 源图（webp）目录：优先用环境变量，否则用生成 assets/ 时的默认路径。
# 两者都不存在时，convert_images 会复用已提交的 assets/*.jpg（已按正确比例裁好）。
SRC_IMG_DIR = os.environ.get(
    "MUSE_DECK_SRC_IMG_DIR", "/home/hatch/workspace/tk-ecommerce-muse-tutorial/images"
)
ASSETS = os.path.join(HERE, "assets")
OUT = os.path.join(HERE, "muse-tiktok-shop-ops.pptx")

NAVY = RGBColor(0x0B, 0x2A, 0x5B)
GOLD = RGBColor(0xC9, 0xA2, 0x27)
GOLD_LIGHT = RGBColor(0xE5, 0xC7, 0x6B)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
INK = RGBColor(0x1F, 0x29, 0x37)
MUTED = RGBColor(0x5B, 0x6B, 0x82)
PALE = RGBColor(0xC7, 0xD3, 0xE8)
FAINT = RGBColor(0x8F, 0xA3, 0xC0)

FONT = "Arial"
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

# Right-side image frame (inches) for image slides; aspect 3.4 / 5.6 = 0.607
IMG_X, IMG_Y, IMG_W, IMG_H = 9.35, 1.35, 3.4, 5.6
BODY_X, BODY_Y, BODY_W = 0.7, 1.5, 11.93
BODY_W_IMG = 8.35  # body width when an image sits on the right


def convert_images():
    """Center-crop tutorial webp images to the frame aspect; cover keeps native aspect.

    源图缺失时（默认路径属于另一台机器），复用已提交的 assets/*.jpg，
    这些 jpg 就是同一批 webp 按同样比例裁切后的产物。
    """
    os.makedirs(ASSETS, exist_ok=True)
    jobs = [
        ("cover-pro.webp", "cover.jpg", None),          # native aspect (0.5625)
        ("pipeline.webp", "pipeline.jpg", IMG_W / IMG_H),
        ("cost-contrast.webp", "cost-contrast.jpg", IMG_W / IMG_H),
        ("ads-gmv.webp", "ads-gmv.jpg", IMG_W / IMG_H),
    ]
    for src_name, dst_name, aspect in jobs:
        src = os.path.join(SRC_IMG_DIR, src_name)
        dst = os.path.join(ASSETS, dst_name)
        if not os.path.exists(src):
            if not os.path.exists(dst):
                raise SystemExit(
                    f"缺少源图 {src}，且没有可复用的 {dst}。\n"
                    f"请把教程 webp 放到该目录，或用 MUSE_DECK_SRC_IMG_DIR 指定源图目录。"
                )
            print(f"image: 源图缺失，复用已提交的 assets/{dst_name}")
            continue
        img = Image.open(src).convert("RGB")
        if aspect is not None:
            w, h = img.size
            target_h = int(w / aspect)
            top = max(0, (h - target_h) // 2)
            img = img.crop((0, top, w, top + target_h))
        img.save(dst, "JPEG", quality=90)
        print(f"image: {src_name} -> assets/{dst_name} {img.size}")


def _rect(slide, x, y, w, h, color):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    shape.shadow.inherit = False
    return shape


def _textbox(slide, x, y, w, h):
    box = slide.shapes.add_textbox(x, y, w, h)
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    return tf


def _para(tf, first=False):
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    p.line_spacing = 1.12
    p.space_after = Pt(10)
    return p


def _run(p, text, size, color, bold=False):
    r = p.add_run()
    r.text = text
    r.font.name = FONT
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color
    return r


def _bullets(tf, items, size=20, color=INK, first=False):
    for i, item in enumerate(items):
        p = _para(tf, first=(first and i == 0))
        _run(p, "•  ", size, GOLD, bold=True)
        _run(p, item, size, color)


def _footer(slide, idx, total=18):
    tf = _textbox(slide, Inches(0.7), Inches(7.08), Inches(11.93), Inches(0.3))
    p = _para(tf, first=True)
    p.alignment = PP_ALIGN.RIGHT
    _run(p, f"Muse × TikTok Shop Ops  ·  {idx} / {total}", 14, MUTED)


def _content_slide(prs, title, bullets, image=None, callout=None, body_size=20):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _rect(slide, Inches(0), Inches(0), SLIDE_W, SLIDE_H, WHITE)
    _rect(slide, Inches(0), Inches(0), SLIDE_W, Inches(1.05), NAVY)
    _rect(slide, Inches(0), Inches(1.05), SLIDE_W, Inches(0.06), GOLD)
    tf = _textbox(slide, Inches(0.7), Inches(0.2), Inches(11.93), Inches(0.75))
    p = _para(tf, first=True)
    _run(p, title, 30, WHITE, bold=True)
    width = BODY_W_IMG if image else BODY_W
    tf = _textbox(slide, Inches(BODY_X), Inches(BODY_Y), Inches(width), Inches(5.3))
    _bullets(tf, bullets, size=body_size, first=True)
    if callout:
        tf2 = _textbox(slide, Inches(BODY_X), Inches(6.35), Inches(width), Inches(0.5))
        p2 = _para(tf2, first=True)
        _run(p2, callout, 20, GOLD, bold=True)
    if image:
        slide.shapes.add_picture(os.path.join(ASSETS, image),
                                 Inches(IMG_X), Inches(IMG_Y),
                                 Inches(IMG_W), Inches(IMG_H))
    _footer(slide, _content_slide.n)
    _content_slide.n += 1
    return slide


_content_slide.n = 2  # slide 1 is the cover


def build():
    convert_images()
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    blank = prs.slide_layouts[6]

    # ---- Slide 1: cover ----
    s = prs.slides.add_slide(blank)
    _rect(s, Inches(0), Inches(0), SLIDE_W, SLIDE_H, NAVY)
    s.shapes.add_picture(os.path.join(ASSETS, "cover.jpg"),
                         Inches(13.333 - 4.22), Inches(0), Inches(4.22), Inches(7.5))
    tf = _textbox(s, Inches(0.7), Inches(1.15), Inches(8.1), Inches(2.4))
    p = _para(tf, first=True)
    _run(p, "1个人 vs 1个团队", 40, WHITE, bold=True)
    p = _para(tf)
    _run(p, "120元 vs 12,000元", 40, WHITE, bold=True)
    tf = _textbox(s, Inches(0.7), Inches(3.35), Inches(8.1), Inches(0.9))
    p = _para(tf, first=True)
    _run(p, "用Muse从选品到投流跑通跨境TK电商", 26, GOLD_LIGHT, bold=True)
    _rect(s, Inches(0.7), Inches(4.35), Inches(1.6), Inches(0.07), GOLD)
    tf = _textbox(s, Inches(0.7), Inches(4.7), Inches(8.1), Inches(1.4))
    p = _para(tf, first=True)
    _run(p, "保姆级SOP讲解 · 从选品到投流再到变现", 20, PALE)
    p = _para(tf)
    p.space_before = Pt(14)
    _run(p, "基于已验证教程 · 全部数字与规则均有来源", 18, FAINT)

    # ---- Slide 2: why now ----
    _content_slide(prs, "为什么是现在", [
        "三年前：养一个团队——选品、美工、翻译、运营、客服、投放",
        "一年人工成本动辄几十万起步",
        "今天：一个人 + 一台电脑 + 几个 AI 订阅",
        "跑通选品到售后的全链路",
        "成本结构被整体重写：几十万 → 几千到几万",
        "AI 吃下整条链路，不只帮一个环节",
    ])

    # ---- Slide 3: three core ideas ----
    _content_slide(prs, "核心认知：开始之前先想明白的 3 句话", [
        "① 跨境电商从“劳动密集型”变“算力密集型”",
        "② 拼判断力，不拼上架量",
        "“上架什么、卖给谁、凭什么信你”才是壁垒",
        "③ 内容就是货架",
        "短视频是货架，达人是导购，直播是收银台",
        "选品、商拍、投流是一条线，不是三个活",
    ])

    # ---- Slide 4: what Muse is ----
    _content_slide(prs, "Muse 是什么：总指挥，不是聊天框", [
        "Meta 个人 AI 助手：回答问题、完成任务、浏览网页、生成图片",
        "给目标 → 拆步骤 → 调工具 → 后台跑 → 回来汇报",
        "选品报告、Listing、商拍提示词、投流复盘都能交它起草",
        "你只做三件事：定方向、拍板、验货",
        "官方：https://ai.meta.com/muse/",
    ])

    # ---- Slide 5: 7-step overview ----
    _content_slide(prs, "全流程总览：7 步跑通最小闭环", [
        "0 准备 · 1 天",
        "1 选品 · 半天 → 10 个候选",
        "2 上架 Listing · 半天–1 天",
        "3 商拍 · 1 天",
        "4 短视频 · 1–2 天 → 20 条测出 2–3 条",
        "5 客服与私域 · 持续 / 6 投流 · 每周复盘",
    ], image="pipeline.jpg", callout="7 天跑通最小闭环（我的加法）")

    # ---- Slide 6: step 0 ----
    _content_slide(prs, "第 0 步 准备（1 天）", [
        "开店资质：按 Seller Center 要求走",
        "受限品类先过 Qualification Center 拿资质",
        "Muse：muse.ai，总指挥",
        "工具箱三类：开源运营 / 商拍流水线 / 数据层 Monid",
        "不要先买一堆订阅：免费版先跑通，按需付费",
        "验收：店铺能登录 Seller Center，Muse 能正常执行任务",
    ])

    # ---- Slide 7: step 1 ----
    _content_slide(prs, "第 1 步 选品（半天）", [
        "三类数据喂 Muse：榜单 / 趋势 / 搜索",
        "指令：2026年Q4美国市场家居品类，客单价 30–80 美元",
        "退货率低于 10%，输出 10 个候选品类并说明理由",
        "三查：供应链 / 专利合规 / 毛利能否覆盖广告费",
        "品类红绿灯：优先家居·宠物·户外，避开 3C、美妆",
        "报告按 7 列表输出，7 列填满再讨论（我的加法）",
    ])

    # ---- Slide 8: step 2 ----
    _content_slide(prs, "第 2 步 上架与 Listing（半天–1 天）", [
        "官方路径：Seller Center → Products → Manage Products",
        "→ Add New Product（手动 / 批量 / Amazon 链接导入）",
        "标题公式：品牌 + 产品类型 + 关键卖点 + 规格",
        "至少 5 图 ≥600×600，1 视频 20–60 秒",
        "三套文案：欧美场景+痛点 / 东南亚价格+赠品 / 拉美情绪+信任",
        "提交前自查：违规词 / 全大写 / 站外引流",
    ])

    # ---- Slide 9: step 3 ----
    _content_slide(prs, "第 3 步 商拍（1 天）", [
        "传统 3,000–12,000 元/SKU，3–7 天",
        "AI 120–250 元，1 天出图",
        "三段：Muse 定母版 / Kling 组图 / Seedance 视频",
        "4 个物理锚点写死再生成",
        "出图后留 20–30 分钟人工收尾",
        "验收 4 查：锚点 / 手指关节 / 色差 / 合规标签",
    ], image="cost-contrast.jpg")

    # ---- Slide 10: step 4 ----
    _content_slide(prs, "第 4 步 短视频与达人素材（1–2 天）", [
        "先测 20 条，找出 2–3 条胜出再放大",
        "Seedance 2.5：30 秒成片，80–200 元",
        "时间戳级局部编辑：只重绘有问题的几秒",
        "4 创意 × 5 开头（我的加法）",
        "开头 3 秒定生死",
        "胜出素材原样交给投流，不要重新拍",
    ])

    # ---- Slide 11: step 5 ----
    _content_slide(prs, "第 5 步 客服与私域（持续）", [
        "多语言客服：售前 / 物流 / 退换货全流程",
        "响应从小时级压到秒级，人工只处理复杂纠纷",
        "私域沉淀：邮件 / WhatsApp / 微信社群",
        "AI 分层运营 + 复购唤醒",
        "复购客户的获客成本几乎为零",
        "每周沉淀高频问题成问答与选题（我的加法）",
    ])

    # ---- Slide 12: step 6 ----
    _content_slide(prs, "第 6 步 投流：GMV Max", [
        "2025 年 7 月起，GMV Max 是默认唯一广告类型",
        "新卖家首选 Product GMV Max",
        "官方观测 +30% GMV（观测值，非承诺）",
        "至少跑 7 天；首投 ≥ 50 倍目标 CPA",
        "ROI 目标至少保持 3 天再调整",
        "爆款新品分开；每组 ≤20 商品 / 50 视频",
    ], image="ads-gmv.jpg")

    # ---- Slide 13: step 7 ----
    _content_slide(prs, "第 7 步 变现三条线", [
        "卖货：毛利 < 20% 不碰，算清五项成本",
        "服务化：单 SKU 上新套餐 / 品牌月度测试包",
        "别按“每张图 10 块钱”卷低价",
        "Fiverr 抽 20%，Upwork 服务费 0%–15%",
        "资产化：AI 几小时出尽调报告",
        "三条线是三个阶段：先卖货，再服务，最后资产（我的加法）",
    ])

    # ---- Slide 14: toolbox ----
    _content_slide(prs, "工具箱总表：Muse 是总指挥", [
        "总指挥：Muse — ai.meta.com/muse",
        "Vibe Seller：多店运营",
        "Shopify MCP：31 个工具 / eBay MCP：356 API → 379 工具",
        "SeaLeap：195 个 Skill，8 大平台",
        "AliExpress Auto-Listing：1688 → ERP → AI 编辑 → 质检 → 人工发布",
        "Kling 4.0 / Seedance 2.5 / Monid 数据层 / Seller Academy",
    ])

    # ---- Slide 15: red lines ----
    _content_slide(prs, "红线清单：接单前逐条核对", [
        "美妆 4 禁：前后对比 / 虚拟人试色 / AI 医生背书 / 承诺 PDP 外功效",
        "直播间禁 AI 语音和虚拟人带货",
        "列表图 7 条：不改尺寸颜色 / 2D 不做假 3D / 不夸大尺码 / 不造套装",
        "亚马逊 XMP：contains-synthetic-performer",
        "坑：JPEG 压缩会丢 XMP 标签（实测 True → False）",
        "抖音：勾选“内容由 AI 生成”，禁全自动无人直播",
    ])

    # ---- Slide 16: cost ----
    _content_slide(prs, "成本账：一张表看清投入", [
        "传统影棚：3,000–12,000 元/SKU，3–7 天",
        "AI 流水线：120–250 元，1 天",
        "Kling 一轮：418.4 Units ≈ 不到 12 元",
        "3 倍抽卡静图 + 详情页 < 40 元",
        "Seedance 30 秒：80–200 元",
        "三档预算（我的建议）：轻量几千元 / 稳健 2–3 万 / 团队化 10 万以上",
    ])

    # ---- Slide 17: boss conclusion ----
    _content_slide(prs, "老板结论：值不值得投？", [
        "值得小成本验证式投，不值得重仓投",
        "7 天跑通 / 30 天验证 / 90 天判断去留（我的加法）",
        "卖货不能快速赚钱，服务化最快见钱",
        "5 问决策清单：供应链 / 毛利 ≥20% / 红线 / 耐心纪律 / 转服务化",
        "5 个都是“能”再动手",
        "AI 是杠杆，不是飞毯",
    ])

    # ---- Slide 18: close + sources ----
    _content_slide(prs, "收尾：今天就能做的第一步", [
        "选 1 个品类，让 Muse 出 10 个候选",
        "来源（3 篇 X 原文 + 官方教程，全链接）：",
        "狗哥：https://x.com/RachidSettas/status/2126167662845734981",
        "梨子：https://x.com/Hualizi_/status/2127630297139155444",
        "LiEvancool：https://x.com/LiEvancool/status/2128734432362426714",
    ], body_size=18)
    # official links on a second textbox to keep slide 18 complete
    slide = prs.slides[-1]
    tf = _textbox(slide, Inches(BODY_X), Inches(3.75), Inches(11.93), Inches(3.2))
    official = [
        ("官方：Seller Academy 上架指南 ",
         "https://seller-us.tiktok.com/university/essay?knowledge_id=7073362639816491"),
        ("官方：Seller Academy 广告入门 ",
         "https://seller-us.tiktok.com/university/essay?knowledge_id=2507006000252685"),
        ("官方：Ads Manager 视频购物广告 ",
         "https://ads.tiktok.com/resources/help/article/getting-started-video-shopping-ads"),
        ("官方：Ads Manager 投放技巧 ",
         "https://ads.tiktok.com/resources/help/article/best-practices-for-video-shopping-ads-with-tiktok-shop"),
        ("官方：Muse ", "https://ai.meta.com/muse/"),
    ]
    for i, (label, url) in enumerate(official):
        p = _para(tf, first=(i == 0))
        p.space_after = Pt(6)
        _run(p, label, 18, INK)
        _run(p, url, 18, MUTED)

    prs.save(OUT)
    print(f"saved: {OUT} ({len(prs.slides._sldIdLst)} slides)")
    return 0


if __name__ == "__main__":
    sys.exit(build())
