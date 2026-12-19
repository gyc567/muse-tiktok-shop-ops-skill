# muse-tiktok-shop-ops-skill

用 Muse 做跨境 TK 电商，从选品到投流再到变现的完整工作流。
一句话：**1 个人 vs 1 个团队，120 元 vs 12,000 元。**

本项目基于一篇已验证的教程（见 `../tk-ecommerce-muse-tutorial/draft.md`），
把教程里的 7 步流程 SOP 化，并配上 6 个能直接跑的 Python 脚本和一份 18 页讲解 PPT。
主教程的事实与数字来自教程原文与官方教程，来源见文末；
凡是“我的加法 / my framework”（7 天闭环、30 天验证、90 天判断、预算三档），
文中都已明确标注。

## 这是什么

- **教学**：`presentation/muse-tiktok-shop-ops.pptx`，18 页，16:9，
  深入浅出讲完整条链路，可直接用来讲解。
- **SOP**：`SOP.md`，每一步都有目的、输入、具体动作、输出物、验收标准、常见坑。
- **可跑的工作流**：`scripts/`，6 个纯标准库 Python 脚本，不用装任何依赖，不用 API Key。
- **Muse Skill**：`SKILL.md`，把整套流程装进 Muse 可用的 skill 格式。

## 船长电商 · AI 赋能跨境电商

- [离线课件](knowledge/captain/course.html)：下载后用浏览器打开，单文件包含 158 页原图和 12 篇笔记。支持搜索、页码跳转、左右键翻页、点击放大。第 118 页已转正；截图小字和数字以原图为准。
- [运营知识库](knowledge/captain/README.md)：按经营问题查找方法、示例和验收条件。每篇区分课件观察与项目做法，可按页码回看原页。后续修订以 Markdown 为准，HTML 内的笔记是转换时的快照。

来源：船长电商 / Chris《AI 赋能跨境电商》（用户提供的 PDF，标题日期 2026-12-11）。课件案例和报价不作为经营承诺或平台规则。原课件含第三方内容及联系方式，公开分发 PDF 或内嵌原图的 HTML 前请确认授权。

## 安装

不需要安装。Python 3（标准库 only）即可。

```bash
python3 --version   # 任意 Python 3.x
```

## 快速开始：7 天跑通最小闭环（我的加法）

| 天数 | 步骤 | 交付物 |
| --- | --- | --- |
| 第 1 天 | 第 0 步 准备 | 开店资质 + Muse + 工具箱 |
| 第 1 天 | 第 1 步 选品 | 10 个候选品类（`candidates.csv`） |
| 第 2 天 | 第 2 步 上架与 Listing | 标题 + 五点描述 + 自查通过 |
| 第 3 天 | 第 3 步 商拍 | 组图 + 详情页（算力 < 40 元，3 倍抽卡） |
| 第 4–5 天 | 第 4 步 短视频 | 20 条素材，测出 2–3 条胜出 |
| 持续 | 第 5 步 客服与私域 | 私域沉淀 + 每周高频问题沉淀 |
| 第 6–7 天 | 第 6 步 投流 | GMV Max 上线，跑满 7 天 |
| 每周 | 第 7 步 变现与复盘 | 复盘报告 + 下一轮选品 |

## 脚本用法

```bash
# 第 1 步：选品——生成喂给 Muse 的指令，写出候选登记表
python3 scripts/product_select.py
python3 scripts/product_select.py --market 美国 --category 宠物 \
    --price-min 20 --price-max 60 --max-return-rate 8 \
    --output reports/candidates.csv

# 第 2 步：上架——按官方标题公式生成 Listing，算毛利，做自查
python3 scripts/listing_builder.py --product examples/product-example.json

# 第 3 步：商拍——算清 AI 流水线成本，对比传统影棚
python3 scripts/cost_calculator.py
python3 scripts/cost_calculator.py --sku-count 10 --draws 3

# 上架前：红线检查——扫描 Listing 文案，打印亚马逊 XMP 与抖音标识提醒
python3 scripts/redline_check.py --text-file examples/listing-example.txt
python3 scripts/redline_check.py --text-file my-listing.txt --category 美妆

# 每周：复盘——读投流 CSV，算 ROAS，找烧钱关键词与胜出素材
python3 scripts/weekly_review.py --csv examples/weekly-example.csv

# 第 6 步：投流前——GMV Max 检查清单
python3 scripts/gmvmax_checklist.py
python3 scripts/gmvmax_checklist.py --target-cpa 8 --weekly-live-gmv 1200
```

每个脚本都支持 `--help`（退出码 0）。`listing_builder.py` 与 `redline_check.py`
在毛利低于 20% 或命中红线时退出码为 1，其余情况为 0。

## 项目结构

```
muse-tiktok-shop-ops-skill/
├── README.md                  本文件
├── SKILL.md                   Muse skill（7 步工作流 condensed 版）
├── SOP.md                     完整 SOP：每步目的/输入/动作/输出物/验收/坑
├── LICENSE                    MIT
├── .gitignore
├── knowledge/captain/         船长电商课件（course.html）与运营知识库（README.md）
├── scripts/                   6 个纯标准库脚本（见上）
│   ├── product_select.py      选品指令 + candidates.csv 模板
│   ├── listing_builder.py     标题公式 + 五点描述 + 毛利测算 + 自查
│   ├── cost_calculator.py     AI 商拍成本账 vs 传统影棚
│   ├── redline_check.py       TikTok 7 条红线 + 美妆 4 禁扫描
│   ├── weekly_review.py       每周复盘：ROAS、烧钱词、胜出素材
│   └── gmvmax_checklist.py    GMV Max 投流前检查清单
├── examples/                  可直接跑的示例输入
│   ├── product-example.json   Listing 示例产品
│   ├── listing-example.txt    Listing 示例文案
│   └── weekly-example.csv     一周投流示例数据
├── reports/                   你自己的输出放这里（candidates.csv 等）
├── presentation/
│   ├── muse-tiktok-shop-ops.pptx   18 页讲解 PPT（16:9）
│   └── assets/                PPT 用图（由教程配图转制）
└── SOP.md
```

## 核心数字（全部有来源）

- 传统影棚单 SKU 3,000–12,000 元，排期 3–7 天；AI 流水线 120–250 元。
- Kling Image 4.0 一轮实测 418.4 Units ≈ 不到 12 元；3 倍抽卡静图 + 详情页 < 40 元。
- Seedance 2.5 一条 30 秒成片 80–200 元；Flash 720P 约 0.99 元/秒。
- 选品：客单价 30–80 美元、退货率 < 10%、输出 10 个候选、毛利 < 20% 不碰。
- 测素材：20 条测出 2–3 条胜出。
- GMV Max：2025 年 7 月起默认唯一广告类型；官方观测 +30% GMV（观测值，非承诺）；
  至少跑 7 天；首投 ≥ 50 倍目标 CPA；ROI 目标至少保持 3 天。

## 发布到 GitHub

```bash
cd muse-tiktok-shop-ops-skill
git init -b main
git add .
git commit -m "feat: Muse x TikTok Shop ops skill — 7-step SOP, 6 scripts, 18-slide deck"
git remote add origin https://github.com/gyc567/muse-tiktok-shop-ops-skill.git
git push -u origin main
```

> 注意：不要把 `reports/` 里的真实投流数据、API Key 或任何凭证提交上去。

## 来源

- 教程原文：《1个人 vs 1个团队，120元 vs 12,000元：用Muse从选品到投流跑通跨境TK电商》，
  草稿：https://x.com/compose/article/edit/2131356009331335168
- 三篇 X 原文：
  - RachidSettas @MX狗哥《5 个 GitHub 开源项目》（2026-11-27）：
    https://x.com/RachidSettas/status/2126167662845734981
  - Hualizi_ @梨子《AI 做跨境电商：一个人，就能开一家“全球公司”》（2026-12-01）：
    https://x.com/Hualizi_/status/2127630297139155444
  - LiEvancool @Eric《AI电商商拍实战｜Kling4+Seedance2.5+Muse干掉万元影棚》（2026-12-04）：
    https://x.com/LiEvancool/status/2128734432362426714
- 官方教程：
  - TikTok Shop Seller Academy 商品上架指南：
    https://seller-us.tiktok.com/university/essay?knowledge_id=7073362639816491
  - TikTok Shop Seller Academy 广告入门：
    https://seller-us.tiktok.com/university/essay?knowledge_id=2507006000252685
  - TikTok Ads Manager 视频购物广告：
    https://ads.tiktok.com/resources/help/article/getting-started-video-shopping-ads
  - TikTok Ads Manager 投放技巧：
    https://ads.tiktok.com/resources/help/article/best-practices-for-video-shopping-ads-with-tiktok-shop
  - Muse 官方：https://ai.meta.com/muse/

所有平台政策以官方最新页面为准；本文不构成投资或经营建议。
