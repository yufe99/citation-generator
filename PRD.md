# Citation Generator — PRD (2026-12-15 立项)

## 选词证据（实测）
- apa citation generator: Trends US 12mo 65 vs gpts 19 (3.4x), Ahrefs KD 69, 量 >100K/mo
- mla citation generator: 量 >100K/mo, KD 39
- chicago citation generator: 量 >10,000/mo, KD 6 (Easy) ← 切入洼地
- harvard referencing generator: 量 >100/mo, KD 19
- bibliography generator KD 81 / works cited KD 70：附带覆盖不主攻

## 竞品定价（2026-12 搜索复核）
- Scribbr: 免费（无账号引用30天过期）
- MyBib: 免费（项目存3天）；Plus $2/mo 年付 $24/yr（云存储跨设备）
- BibGuru: 免费带广告（存约7天）；Plus $4.99/mo（持久存储/项目/无广告）
- CiteThisForMe / EasyBib: 免费受限；Premium ~$9.95/mo
- 结论：生成本身免费是行业标准，付费点=保存/项目/跨设备/导出/无广告。免费巨头压顶，靠长尾SEO+保存时长差异化。

## 定价（planned，未上线收款前文案写 coming soon）
- Free: 无限生成 Chicago/MLA/APA/Harvard，本地保存列表，复制+TXT导出
- Monthly $3.99/mo: 云保存项目、Word导出、批量导入（planned）
- Yearly $29/yr best value: 同月付+更多项目（planned）
- 变现二期：AdSense（流量起来后）、保存/导出订阅

## MVP 范围
纯前端：风格切换、源类型 website/book/journal、字段表单、bibliography+in-text 生成、复制、列表保存(localStorage)、TXT导出。SEO内页：chicago/mla/apa/harvard/bibliography/works-cited/website + 格式指南页。合规页 terms/privacy/refund/contact。

## 域名候选（RDAP 2026-12-15，404=可注册，未购买）
可注册: citationmaker.io, citeeasy.io, citechicago.io, citationforge.io, citeforge.io, chicagocitation.io, mlacitation.io, apacitation.io, citationgen.io, citegen.io, citationpro.io
已注册: chicagocitationgenerator.com, chicagocitation.com, citechicago.com, citationforge.com, mlacitationgenerator.com 等 .com 精确词
推荐: citationmaker.io（品牌宽、可扩全格式）> chicagocitation.io（切入词精确）> citeeasy.io（短好记）

## 2026-12-15 Chicago 差异化升级（本地完成，未部署）
- 双系统切换：Notes & Bibliography 同时输出 full note / shortened note / bibliography（各自复制）；Author-Date 输出 reference list + in-text。覆盖 website/book/journal。
- 17th/18th 切换（默认 18th）：书籍出版地（17th 含、18th 省）+ et al. 作者门槛（18th 书目≤6/注≤2；17th 书目≤10/注≤3）。
- DOI→Crossref、ISBN→Open Library 浏览器端自动填充，失败明确提示；URL 只本地解析填 URL+域名作 site name，标题/作者/日期手动补（文案如实说明）。
- 验证：`node test_chicago.js` 覆盖 book/journal/website × 双系统 × 17/18 + mock fetch 映射与失败提示；真实 Crossref/Open Library 调用未在本地验证。
- 域名倾向 chicagocitation.online 待 Alexander 购买；绑域名时改 build.py 的 BASE 一处（canonical/sitemap/robots/llms.txt 全由它生成），另需定品牌名与 contact 邮箱域名（现 CiteMaker / hello@citationmaker.io）。
