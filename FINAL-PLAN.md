# CiteMaker 最终方案（2026-12-16 合并版）

域名 citationmaker.online（已买，未解析）。定位（山海思）：可核查——Paste a source. Check every rule. 不猜缺失信息。
证据：chicago citation generator 量>10,000/月 KD6；mla >100K KD39 主力内页；apa >100K KD69 附带。

## 合并取舍
- 采山海思：双体系（Notes三件套/Author-Date）、规则依据行、缺失明示、校样结果区、朱砂#b3402a+Newsreader、8来源类型（book/journal/website/chapter/newspaper/magazine/thesis/conference）。
- 修正山海思：免费不限生成（Scribbr/MyBib标准，否每周5条）；18版默认（17可切换）；DOI(Crossref)/ISBN(Open Library)自动填充首版，URL本地解析，字段可编辑标来源；MLA/APA/Harvard内页矩阵；定价三卡 Free/$4.99月/$39年 best value，planned coming soon未收款。
- 变现：广告二期+云保存/Word导出订阅；生成永免费。

## 已落地
16页、校样区+规则依据+缺失标记、8来源、设计、BASE/canonical/sitemap/robots/llms切citationmaker.online、品牌CiteMaker、hello@citationmaker.online。node测试全过。

## DNS（Alexander操作，二选一）
A（推荐）Cloudflare添加站点citationmaker.online→注册商处改NS为Cloudflare给的两个→Pages项目citation-generator绑自定义域citationmaker.online+www→自动HTTPS。
B 注册商DNS加CNAME @/www指向citation-generator-88s.pages.dev（apex需ALIAS/ANAME支持），再Pages绑域名。
绑后：hello@ Email Routing转发、GSC/Bing交https://citationmaker.online/sitemap.xml、GitHub+阮一峰周刊外链、真实DOI/ISBN浏览器实测。

## 2026-12-16 域名定版
主域名 chicagocitation.online（首页主打 chicago citation generator），品牌 ChicagoCitation，hello@chicagocitation.online；citationmaker.online 作 301 备用。
