---
name: muse-tiktok-shop-ops
description: >-
  Run a cross-border TikTok Shop business end to end with Muse as the
  commander: product selection, listing, AI product photography, short-video
  testing, customer service and private traffic, GMV Max ads, and monetization.
  A 7-step SOP (0 prepare, 1 select, 2 list, 3 shoot, 4 test videos,
  5 service, 6 advertise, 7 monetize and review) with copy-paste prompts,
  cost tables, a red-line checklist, and a boss-decision framework.
  Use when the user wants to sell on TikTok Shop with AI, pick products,
  write listings, make product photos or videos cheaply, run GMV Max ads,
  or judge whether the business is worth investing in.
---

# Muse × TikTok Shop Ops

用 Muse 做跨境 TK 电商，从选品到投流再到变现的 7 步工作流。
核心对比：**1 个人 vs 1 个团队，120 元 vs 12,000 元。**
主流程的事实与数字来自教程原文与官方教程（来源见 README.md）；
标为“我的加法”的部分是本项目的综合框架，不是原文或官方的说法。

## 什么时候用这个 skill

- 用户想在 TikTok Shop（美区 / 东南亚）开店卖货，从 0 到 1 跑通
- 选品、写 Listing、做商拍图、拍带货视频、投 GMV Max 广告中的任何一步
- 想算清一单 SKU 的 AI 成本，或判断这门生意值不值得投
- 需要一份能直接跑的 SOP，而不是只讲概念的文章

## 按任务调用运营知识库

需要案例、排查或验收标准时，按编号读取 [船长电商知识库](knowledge/captain/README.md) 的相关小节：

- 01–02：判断联盟、现货或定制路线，核对市场、主体和渠道权限。
- 03–04：筛选候选品、核价、验收商品卡。结合 `product_select.py` 和 `listing_builder.py`。
- 05–07：拆解脚本、设计素材对照实验、定位曝光到成交的流失环节。
- 08–09：核对履约、结算差额，验证独立站购买路径。
- 10–12：结合 `weekly_review.py` 重算投流上限，处理客服转人工和知识沉淀。

引用课件时注明页码，把讲者案例、项目推算、用户真实数据分开。先列证据缺口，再给可验收的下一步。准入、费用和导流权限按目标市场官方最新规则核验。

## Muse 的定位：总指挥，不是聊天框

Meta 官方对 Muse 的定位是个人 AI 助手：回答问题、完成任务、浏览网页、
生成图片、创建文档、通过 Connectors 连接常用应用，在后台持续工作。
在这条链路里，给 Muse 一个目标，它拆步骤、调工具、跑完回来汇报。
人只做三件事：**定方向、拍板、验货**。

## 7 步 SOP（ condensed 版；完整版见 SOP.md）

| 步骤 | 耗时 | 交付物 | 关键数字 |
| --- | --- | --- | --- |
| 0 准备 | 1 天 | 开店资质 + Muse + 工具箱 | 免费版先跑通，按需付费 |
| 1 选品 | 半天 | 10 个候选品类 | 客单价 30–80 美元，退货率 < 10% |
| 2 上架与 Listing | 半天–1 天 | 标题 + 五点描述 + 自查通过 | 至少 5 图 ≥600×600，1 视频 20–60 秒 |
| 3 商拍 | 1 天 | 组图 + 详情页 | AI 120–250 元 vs 传统 3,000–12,000 元 |
| 4 短视频与达人素材 | 1–2 天 | 2–3 条胜出素材 | 20 条测出 2–3 条 |
| 5 客服与私域 | 持续 | 私域沉淀 | 复购获客成本几乎为零 |
| 6 投流 GMV Max | 每周复盘 | 上线广告 + 复盘报告 | 至少 7 天，首投 ≥ 50 倍目标 CPA |
| 7 变现与复盘 | 每周 | 三条变现线 + 复盘 | 毛利 < 20% 不碰 |

7 天跑通最小闭环、30 天验证模型、90 天判断去留：我的加法。

## 复制即用的提示词

### 选品指令（来源：教程原文，只替换市场、品类和数字）

```
分析 2026 年 Q4 美国市场家居品类，找出搜索量大但竞争度低、
客单价在 30-80 美元、退货率低于 10% 的细分机会，
输出 10 个候选品类并说明理由。
```

喂给 Muse 之前先准备三类数据：平台榜单（亚马逊 Best Sellers、
TikTok Shop 热销榜、Shopee 类目榜）、社媒趋势（TikTok、Instagram）、
搜索数据（Google Trends、关键词工具）。也可以直接跑脚本：

```bash
python3 scripts/product_select.py --output reports/candidates.csv
```

### 选品三查（决策靠人，缺一个都别动手）

1. 供应链能不能稳定供货
2. 有没有专利 / 合规雷区
3. 毛利算下来能不能覆盖广告费

品类红绿灯：优先家居、宠物、户外；避开 3C、美妆。
选品报告按 7 列表输出：品类、客单价、退货率、竞争度、
供应链是否稳定、合规风险、毛利测算、结论（我的加法）。

### Listing 提示词（标题公式来自官方教程）

```
按这个公式写标题：品牌 + 产品类型 + 关键卖点 + 规格。
再写五点描述、Search Terms 和 A+ 页面。
多语言不要机翻，要 AI 翻译 + 本地化润色（俚语、度量单位、文化禁忌都要换）。
同一款产品写三套文案：欧美（场景 + 痛点）、东南亚（价格 + 赠品）、
拉美（情绪 + 信任）。
```

官方上架路径：Seller Center → Products → Manage Products → Add New Product。
也可以直接跑脚本：`python3 scripts/listing_builder.py --product examples/product-example.json`

## 商拍流水线：三段分工

1. **Muse Image 定母版**（Meta，2026-07-07 发布；免费版可测，
   Power 每月 20 美元，Maximum 每月 100 美元）：沉淀品牌三视角虚拟模特母版，
   精确图表与二维码副图一次修到位。
2. **Kling Image 4.0 出组图和详情页**（2026-11-17）：单次最多 10 张参考图，
   原生 2K/4K/8K，Series Mode 一次 10 张连贯组图，详情页支持 Layer Editing 分层编辑。
   参考图输入费每张 0.8 Units；详情页长图模式为 Image-to-Image Only，
   必须喂真实商品底图。
3. **Seedance 2.5 出带货视频**（2026-07-31）：单次直出 30 秒多镜头音画同步成片，
   最多 50 个多模态参考，时间戳级局部编辑（只重绘有问题的几秒）。

写死 4 个物理锚点再生成（原文实测的斜挎包例子）：
轮廓、明线走位、五金件形状与位置、真实尺码。
出图后留 20–30 分钟人工收尾（Photoshop 统一校色、修边、补合规元数据），
AI 直出图不要直接发给客户。
验收 4 查：锚点有没有变、手指关节有没有画坏、颜色与白底原图差多少、合规标签打没打。

## 成本表（来源：教程原文实测）

| 项目 | 数字 |
| --- | --- |
| 传统影棚单 SKU | 3,000–12,000 元，排期 3–7 天（模特日薪 1,500–5,000 元，棚租 2,000 元起） |
| AI 流水线单 SKU | 120–250 元 |
| Kling 一轮实测 | 418.4 Units ≈ 不到 12 元；3 倍抽卡静图 + 详情页 < 40 元 |
| Kling 单张 | 2K 约 0.44 元，4K 约 0.67 元，8K 约 1.12 元；详情页 2K 整页约 6.1 元 |
| Seedance 30 秒成片 | 80–200 元（2–3 轮抽卡与局部返工）；Flash 720P 约 0.99 元/秒 |

算账脚本：`python3 scripts/cost_calculator.py --sku-count 10 --draws 3`

## 红线清单（上架 / 接单前逐条核对）

TikTok Shop 美区 AIGC 政策（2026-11-04，11 个品类），美妆类 4 禁：

- 禁 AI 人物或 AI 手做前后对比
- 禁 AI 虚拟人上脸试色或涂抹护肤品
- 禁 AI 医生或穿白大褂挂听诊器的虚拟专家背书
- 禁承诺详情页（PDP）没写过的即时见效功能
- 直播间全面禁止 AI 语音和虚拟人带货

商品列表图 7 条红线（2026-09-24）：

1. 不得改变商品尺寸、颜色、材质与形状
2. 不得把 2D 平面商品（亚克力、贴纸、装饰画）渲染成假 3D 浮雕
3. 不得借人物或家具参照物夸大商品尺码
4. 不得用真猫真狗替代猫玩具或毛绒玩具做视觉主体
5. 不得复制商品数量制造套装假象
6. 材质和适配设备须与 SKU 属性一致
7. 不得给静态商品加虚假发光或动画特效

亚马逊：逼真 AI 生成人物须在 XMP `dc:subject` 写 `contains-synthetic-performer`
（2026-07-22 起）；坑：JPEG 压缩会丢掉 XMP 标签（原文实测 True → False），
交稿前终检整个文件夹。
抖音：带货视频含 AI 合成画面须勾选“内容由 AI 生成”，禁全自动无人虚拟直播。

扫描脚本：`python3 scripts/redline_check.py --text-file 文案.txt --category 美妆`

## 投流：GMV Max（以官方教程为准）

- 自 2025 年 7 月起，GMV Max 是 TikTok Shop 广告默认且唯一的广告系列类型。
- 新卖家首选 Product GMV Max；官方观测 +30% GMV（观测值，不是承诺）。
- 预算充足可立即测；预算有限先做自然流，用表现最好的自然视频小预算起投。
- 爆款和新品分开建系列；每组 ≤ 20 个商品、≤ 50 条视频。
- 日预算，至少跑 7 天；首投 ≥ 50 倍目标 CPA；ROI 目标至少保持 3 天再调整。
- Live GMV Max 只适合周直播 GMV 超 1,000 美元的卖家。

投流前跑清单：`python3 scripts/gmvmax_checklist.py --target-cpa 8`
每周复盘：`python3 scripts/weekly_review.py --csv 投流数据.csv`
复盘三问：哪个关键词在烧钱、哪个素材在转化、哪个市场在增长。

## 变现三条线

1. **卖货**：TikTok Shop、亚马逊、独立站，赚商品毛利；毛利 < 20% 不碰。
2. **服务化**：帮传统卖家做选品报告、Listing、短视频，按单或按月订阅；
   别按“每张图 10 块钱”卷低价，打包成“单 SKU 上新套餐”或“品牌月度测试包”。
   Fiverr 抽卖家 20%，Upwork 服务费 0%–15%。
   合同写死：客户自备清晰白底实拍原图、报价最多含 2 轮局部微调。
3. **资产化**：店铺、社媒账号、海外手机号交易；AI 几小时出尽调报告
   （流量结构、毛利、账号健康度、历史风险），过去要一个团队干一周。

三条线是三个阶段（我的加法）：先卖货跑通模型，再卖方法做服务，最后才是资产交易。

## 老板结论框架（我的加法）

- **值不值得投**：值得小成本验证式投，不值得一上来重仓投。
  值得投的是“用 AI 把卖货的成本结构打下来”，不是“卖货”这个动作本身。
- **投入周期**：7 天跑通最小闭环（要看到第一单真实订单数据）；
  30 天验证模型（2–3 条胜出素材、1–2 个胜出品类、毛利扣完 ≥ 20%）；
  90 天判断去留（没有稳定出单的品类就停掉，转服务化）。
- **能不能快速赚钱**：卖货不能，服务能。7 天见第一单是合理的，
  7 天赚大钱是不合理的。最快见钱的是服务化。
- **预算三档（我的建议）**：轻量验证几千元；稳健起步 2–3 万元
  （验证通过后再加样品、备货与投流预算，先验证再备货）；
  团队化 10 万元以上（只有 90 天验证通过才考虑）。
- **5 问决策清单**：供应链能稳定供货吗？毛利扣完能留在 20% 以上吗？
  品类红线核对过吗？有 7-30-90 的耐心和纪律吗？
  90 天没跑通愿不愿意转服务化？5 个都是“能”再动手。

## 工具箱

- 总指挥：Muse — https://ai.meta.com/muse/
- Vibe Seller（多店运营）：https://github.com/zpoint/vibe-seller
- Shopify MCP（31 个工具）：https://github.com/GeLi2001/shopify-mcp
- eBay MCP（356 个 API → 379 个工具）：https://github.com/YosefHayim/ebay-mcp
- SeaLeap（195 个 Skill，8 大平台）：https://github.com/xjli360/sealeap-ecommerce-skills
- AliExpress Auto-Listing：https://github.com/southernspark-nfxh/aliexpress-auto-listing-skill
- Kling Image 4.0：https://kling.ai/release-note/release-notes/Kling_Image_4
- Seedance 2.5：https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5
- Monid（数据层，一个 key 调几百个数据接口）：https://monid.ai/
- TikTok Shop Seller Academy：https://seller-us.tiktok.com/university/

所有平台政策以官方最新页面为准；本 skill 不构成投资或经营建议。
