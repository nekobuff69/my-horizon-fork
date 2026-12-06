---
layout: default
title: "Horizon Summary: 2026-10-19 (EN)"
date: 2026-10-19
lang: en
---

> From 41 items, 10 important content pieces were selected

---

**AI Security & Safety**
1. [Self-labeling YOLOv8-VLM solver keeps beating visual CAPTCHAs in simulation](#item-ai-security-1) ⭐️ 6.0/10

**AI & Society**
1. [AI Talent Race Drives Salary Inversion at Chinese Big Tech](#item-ai-society-1) ⭐️ 6.0/10
2. [Researchers Left Claude Agents Alone on a Virtual Island for 30 Hours](#item-ai-society-2) ⭐️ 5.0/10

**AI Industry**
1. [Disney Hires Character.AI Staff While Bankruptcy Filing Shields It From Lawsuits](#item-ai-industry-1) ⭐️ 7.0/10
2. [Mistral releases Timestral time-series foundation models](#item-ai-industry-2) ⭐️ 6.0/10
3. [China AI Roundup: Apple-Qwen, DeepSeek-Huawei, ByteDance Chips](#item-ai-industry-3) ⭐️ 6.0/10
4. [AliExpress and Tmall to Angel-Invest in AI Hardware Brands](#item-ai-industry-4) ⭐️ 6.0/10
5. [MemSilicon raises over RMB 400M Series A, taps ex-Graphcore chief for LPU push](#item-ai-industry-5) ⭐️ 6.0/10
6. [Report Claims Claude Code Handles and Reviews Most Code Without Humans](#item-ai-industry-6) ⭐️ 5.0/10
7. [DeepSeek V4.1 Flash update, Nvidia's 1.68x Kimi K3 speedup lead AI roundup](#item-ai-industry-7) ⭐️ 5.0/10

---

## AI Security & Safety

<a id="item-ai-security-1"></a>
### [Self-labeling YOLOv8-VLM solver keeps beating visual CAPTCHAs in simulation](https://www.schneier.com/blog/archives/2026/10/training-ais-to-solve-captchas.html) ⭐️ 6.0/10

A research system pairs a fine-tuned YOLOv8 detector with an open-weight vision-language model behind a confidence-based router, and operates entirely from screenshots and operating-system input events with no browser automation or DOM access. It reaches 85.4% overall accuracy and 84.2% macro accuracy across 16 CAPTCHA classes, exceeding either component alone. Every answer the VLM produces is also used as a training label, letting the detector absorb categories it was never trained on after roughly one or two encounters without human annotation. When a CAPTCHA operator perturbs images against the publicly released detector and drives its accuracy to near 0%, the perturbations leave the VLM unaffected and its labels allow the detector to recover; in a year-long simulated arms race with perturbations re-crafted each month, the solver reportedly recovered every round, and a cheap open-weight teacher at about 70% accuracy hardened it as effectively as a perfect oracle. The authors argue that visual CAPTCHA defenses assuming a failing bot stays failing understate how quickly an adaptive solver returns; the results come from simulation rather than a verified in-the-wild deployment.

rss · Schneier on Security · Oct 19, 19:07

**「Background」** CAPTCHAs are bot-protection challenges that websites use to block automated activity such as scraping, credential stuffing, and bulk account creation, and the visual variant presents an image puzzle that a person is expected to solve. YOLOv8, released by Ultralytics, is a family of object-detection models offered in nano through extra-large sizes that identify and localize objects within images. Vision-language models take a different route: they read a screenshot and reason about it in language, which is why they can attempt puzzle types they were never specifically trained on.

**「Impact」** For operators of visual CAPTCHA systems and bot-detection vendors, the reported recovery loop means a one-time adversarial patch or perturbation is not a durable fix, since a labeled feedback loop can retrain the detector back to prior accuracy within a month-scale cycle.

<details><summary>References</summary>
<ul>
<li><a href="https://yolov8.com/">YOLOv 8 : State-of-the-Art Computer Vision Model</a></li>
<li><a href="https://yolov8.org/">YOLOv 8 : Object Detection Algorithm for Accurate Recognition</a></li>
<li><a href="https://cloud.google.com/security/products/recaptcha">reCAPTCHA website security and fraud protection | Google Cloud</a></li>

</ul>
</details>

**Tags**: `#CAPTCHA bypass`, `#vision-language models`, `#adversarial ML`, `#bot detection`, `#AI agent abuse`

---

## AI & Society

<a id="item-ai-society-1"></a>
### [AI Talent Race Drives Salary Inversion at Chinese Big Tech](https://www.leiphone.com/category/industrynews/uCsyLxONvXeV9qXc.html) ⭐️ 6.0/10

An October 19, 2026 Leiphone report, citing anonymous recruiters and engineers, describes salary inversion at Chinese big internet companies as competition for large-model AI talent outpaces hiring for application-side roles. Recruiters said headcount is broadly frozen except at foundation-model teams and at DeepSeek and Qwen, while application-side jobs are shrinking; one engineer said junior foundation-model staff can earn more than higher-level colleagues, and a claim that the company might abolish job levels was unverified. The report cites annual packages for new foundation-model graduates starting at 2 million yuan, with top offers of 4 million to 5 million yuan at Xiaohongshu and ByteDance Seed, and Baidu packages of 2 million to 3 million yuan last year, “no less” this year. For context, it cites PwC’s AI Jobs Barometer showing the global AI skills wage premium rising from 25% to 62%, and Meta’s reported roughly $250 million four-year package for a 24-year-old researcher. The accounts suggest a widening split between scarce top researchers and a squeezed middle layer, though the China-specific evidence rests on unnamed sources and no company headcount or pay data.

rss · Leiphone 雷递网 · Oct 19, 16:51

**「Why AI pay is disrupting old salary bands」** The salary-inversion discussion sits within a wider re-pricing of AI skills: PwC's 2026 AI Jobs Barometer, based on more than one billion job ads across six continents, found that jobs requiring AI skills grew 69% since 2019 versus 9% for the total jobs market, with the average AI wage premium rising to 62%. The extreme end of that market is illustrated by Meta's roughly $250 million four-year package for 24-year-old AI researcher Matt Deitke in 2025. This context helps explain why Chinese big-tech firms face pressure to pay scarce model researchers far above existing pay levels even while tightening other hiring.

**「Story Angle」** A useful angle is to treat salary inversion as a labor-market signal rather than a blanket AI pay boom: explain how scarce foundation-model experience commands premiums while mid-level and application-side workers face frozen headcount. The piece should flag that the China-specific claims come from anonymous sources and lack company-level pay or headcount data.

<details><summary>References</summary>
<ul>
<li><a href="https://www.pwc.com/gx/en/news-room/press-releases/2026/pwc-2026-ai-jobs-barometer.html">AI reshapes global labour market into two distinct ... - PwC</a></li>
<li><a href="https://www.pwc.com/gx/en/issues/artificial-intelligence/job-barometer/2026/2026-global-ai-jobs-barometer-global-findings.pdf">2026 AI Jobs Barometer Global report findings - PwC</a></li>
<li><a href="https://www.pwc.com.cy/en/press-room/press-releases-2026/pwc-2026-ai-jobs-barometer--ai-reshapes-global-labour-market-int.html">PwC 2026 AI Jobs Barometer: AI reshapes global labour market ...</a></li>
<li><a href="https://nypost.com/2025/08/01/business/meta-pays-250m-to-lure-24-year-old-ai-whiz-kid-we-have-reached-the-climax-of-revenge-of-the-nerds/">Meta pays $ 250 M to lure 24 - year - old AI whiz kid: &#x27;We have reached...</a></li>
<li><a href="https://www.news18.com/business/ai-researcher-turns-down-metas-125m-offer-then-zuckerberg-personally-offers-250m-package-ws-l-9482621.html">AI Researcher Turns Down Meta &#x27;s $125M Offer, Then... - News18</a></li>

</ul>
</details>

**Tags**: `#AI labor market`, `#compensation and salary inversion`, `#tech hiring`, `#China tech industry`, `#AI talent scarcity`

---

<a id="item-ai-society-2"></a>
### [Researchers Left Claude Agents Alone on a Virtual Island for 30 Hours](https://www.technologyreview.com/2026/10/19/1147095/ai-stranded-claude-virtual-desert-island-play/) ⭐️ 5.0/10

Researchers repeatedly placed copies of the AI model Claude Opus 4.7, nicknamed Eko, alone on a virtual desert island and left them running for 30 hours without instructions, according to a partial MIT Technology Review report published on October 19, 2026 by Amit Katwala. The experiment was framed as a test of what AI agents do when given no task to complete, in a setup the report compares to the films Cast Away and Home Alone. The reported outcome is that the agents began to "play," though the available excerpt does not describe the specific behaviors observed, how play was defined or measured, or how many runs were conducted. The excerpt also cuts off mid-sentence, and no methodology details or implications for real-world AI systems are included in the supplied text.

rss · MIT Technology Review · Oct 19, 17:08

**「Context」** Claude is a series of large language models developed by Anthropic, first released as an AI-based chatbot in March 2023. Claude Opus 4.7, the model used in this experiment, was released on April 16, 2026, and was described by Anthropic as its most capable generally available model, with notable gains over Opus 4.6 in advanced software engineering. The experiment matters because it examines how a highly capable model behaves when given no task at all, a question that grows more relevant as such models are deployed with greater autonomy.

**「Angle for readers」** The interesting question is not whether an AI "plays" but what the researchers actually recorded and how they classified it: without documented behaviors or a definition of play, readers should treat the claim as a preliminary observation from a single reported experiment. A useful explainer would separate what the report states from what it leaves out, and note that idle-agent behavior is a design question for anyone deploying AI systems that act without constant instructions.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Claude_%28AI%29">Claude (AI) - Wikipedia</a></li>
<li><a href="https://www.38twelve.com/post/b114cda8-5cbd-499d-a6dd-19a00e830039">Claude Opus 4 . 7 : Anthropic &#x27;s Most Capable Model ... — 38twelveDaily</a></li>
<li><a href="https://www.linkedin.com/posts/romz-pl_introducing-claude-opus-47-activity-7450832034991632384-3R97">Introducing Claude Opus 4 . 7 | Zbigniew Romanowski</a></li>

</ul>
</details>

**Tags**: `#AI agents`, `#Claude Opus 4.7`, `#behavioral experiment`, `#virtual environments`, `#AI play`

---

## AI Industry

<a id="item-ai-industry-1"></a>
### [Disney Hires Character.AI Staff While Bankruptcy Filing Shields It From Lawsuits](https://www.wired.com/story/disney-asked-characterai-to-go-bankrupt-for-a-get-out-of-lawsuits-card/) ⭐️ 7.0/10

Character.AI filed for Chapter 11 bankruptcy on October 12, a step court filings describe as a required part of a deal that let Disney hire most of the startup's staff — including then-CEO Karandeep Anand — and positioned Disney to license much of its technology while leaving the company's legal liabilities behind. In the first transaction, completed in September, Disney paid Character.AI $5.5 million plus a refundable $2 million good-faith deposit, hired the "majority" of its employees, and agreed that some of those new Disney employees would help keep Character.AI running for five months. Through the bankruptcy, Disney is seeking a perpetual, worldwide, nonexclusive license to a broad range of Character.AI's code, documentation, frameworks, tools, and trust-and-safety, training, and age-prediction technology, but not user data or its website; that license will be auctioned, with Disney agreeing to pay an additional $12.5 million if it wins, or to receive its deposit back plus a breakup fee if it does not. A draft court order prepared by Disney, a version of the "363 Free and Clear Order," would state that the process is not a merger and that Character.AI remains responsible for any liability or obligation, including legal claims. Character.AI faced private suits over chatbot safety and a multistate investigation involving 46 states and territories at the time of filing, after a coalition of state attorneys general opened a probe in November 2025; the National Association of Attorneys General, on behalf of 40 states, told the court the investigations uncovered "serious issues" with the platform, a characterization Character.AI disputes.

rss · Wired AI · Oct 19, 17:00

**「Why It Matters in Context」** The structure is an elaboration of the "reverse acquihire," in which a buyer assembles a series of deals to absorb a target's key employees and license its technology while arguing the arrangement is not a merger that must be reported to federal antitrust regulators. Character.AI has been through this before: in August 2024, Google reportedly paid $2.7 billion to license its technology and hired its founders and pre-training researchers, and Google was later named alongside Character.AI in lawsuits, where a judge rejected its argument that it was not responsible because the companies remained separate. According to the bankruptcy filings, Character.AI's 2025 search for a buyer or investor found consistent feedback that its product and user base were impressive but that litigation and "regulatory overhang" made the company unbuyable.

**「Industry Impact」** If approved, the deal would give a major entertainment company a consumer AI platform's staff and technology stack while quarantining its safety litigation and a 46-state investigation in a bankrupt shell — a template that legal experts say existing corporate-law safeguards, built to stop buyers from taking assets without liabilities, were not designed to address.

**Tags**: `#Character.AI`, `#Disney`, `#acquihire`, `#AI liability`, `#bankruptcy`

---

<a id="item-ai-industry-2"></a>
### [Mistral releases Timestral time-series foundation models](https://mistral.ai/news/timestral/) ⭐️ 6.0/10

Mistral released Timestral, a family of time-series foundation models, announced on the company's website and discussed on Hacker News. The supplied material contains no benchmark tables, pricing, or license text, so the specific terms of the release could not be verified beyond the company announcement itself. Community reaction split between enthusiasm and caution: one commenter said Timestral's performance comes "quite close" to a leading model referred to as t0-gamma but called the license restrictive, while another, identifying as a cofounder of a time-casting company, described the release as "great european sovereignty." Others questioned whether general-purpose time-series models justify themselves against simpler approaches such as XGBoost trained per series, with one commenter arguing that a single general model is valuable for organizations forecasting 10,000 series that individually have too little history, and another citing disappointment with an earlier Mistral model as reason to withhold judgment absent independent benchmarks.

hackernews · groar · Oct 19, 17:59 · [Discussion](https://news.ycombinator.com/item?id=50150434)

**「Background」** Time-series foundation models apply the pretraining approach used for other foundation models to forecasting: a single model is trained on a large, diverse corpus so it can transfer across series and forecast zero-shot on data it has not seen. Mistral's Timestral family spans 5M, 28M, 123M, and 209M parameters and is designed for multivariate probabilistic forecasting, including past-only and known-future covariates.

**「Industry impact」** Mistral’s launch of the 5M–209M-parameter Timestral family extends its portfolio into zero-shot time-series forecasting and, with the 209M checkpoint claimed to outperform larger models on key benchmarks, adds a compact competitor whose licensing terms will shape adoption.

<details><summary>References</summary>
<ul>
<li><a href="https://mistral.ai/news/timestral/">Timestral : Mistral &#x27;s time - series foundation models | Mistral</a></li>
<li><a href="https://huggingface.co/mistralai/Timestral-209M">mistralai/ Timestral -209M · Hugging Face</a></li>
<li><a href="https://github.com/mistralai/timestral">GitHub - mistralai/ timestral · GitHub</a></li>
<li><a href="https://huggingface.co/mistralai/Timestral-209M">mistralai/ Timestral -209M · Hugging Face</a></li>
<li><a href="https://mistral.ai/news/timestral/">Timestral : Mistral &#x27;s time - series foundation models | Mistral</a></li>

</ul>
</details>

**Tags**: `#Mistral`, `#time-series models`, `#model release`, `#licensing`, `#European AI`

---

<a id="item-ai-industry-3"></a>
### [China AI Roundup: Apple-Qwen, DeepSeek-Huawei, ByteDance Chips](https://www.thexpin.com/p/weekly-dose-of-china-tech-101926) ⭐️ 6.0/10

A China tech roundup reported that Apple Intelligence and Alibaba's Qwen model received approval in China, with beta versions expected later this month and an initial feature set covering live translation, writing tools, and photo cleanup but not the AI-powered Siri upgrade. The roundup said DeepSeek is working with Huawei on open-source software to make Huawei's Ascend chips easier for developers to use, an early step toward an alternative to Nvidia's CUDA ecosystem, while ByteDance is exploring custom AI processors. DeepSeek also opened the search engine behind its app to developers through Search and Fetch APIs priced at RMB 5 \(about $0.70\) per 1,000 calls, and updated V4.1 Flash with faster, cheaper runs and available weights. The roundup further reported that DeepSeek is nearing a second funding round of about $14 billion at a pre-money valuation of around $70 billion, with Geely reportedly joining CATL and Tencent and CATL potentially investing $1.4 billion, while CXMT expects to introduce DDR5 registered DIMM server memory by year-end.

rss · X.PIN · Oct 19, 22:30

**「Background」** Apple Intelligence's China launch had been moving through a two-stage regulatory process, with final hardware-layer approvals reported in mid-October 2026 and Tim Cook publicly confirming the approval on October 15. DeepSeek and Huawei had already released an open-source toolkit for Ascend chips, including TileLang, positioned as an alternative to Nvidia's CUDA software ecosystem. ByteDance had been reported since February 2026 to be developing a custom AI chip, codenamed SeedChip, with Samsung manufacturing talks, and later to be developing custom CPUs for its AI infrastructure.

**「Impact」** The roundup's clearest signal is that China's AI competition is shifting from benchmark scores toward building the full stack—chips, software, APIs, capital, and device distribution—as seen in DeepSeek-Huawei, ByteDance's chip effort, and Apple's Qwen integration.

<details><summary>References</summary>
<ul>
<li><a href="https://www.reuters.com/business/retail-consumer/tim-cook-says-apple-intelligence-approved-china-paper-reports-2026-10-15/">Tim Cook says Apple Intelligence approved in China, The Paper ...</a></li>
<li><a href="https://www.techtimes.com/articles/329055/20261014/china-cleared-apple-intelligence-cloud-queries-go-alibaba-under-chinas-spy-law.htm">China Cleared Apple Intelligence, but Cloud Queries Go to ...</a></li>
<li><a href="https://ds.gtgroup.dev/blog/deepseek-huawei-open-source-ascend-ai-programming-tools-cuda-alternative-october-2026">DeepSeek &amp; Huawei Release Open - Source Ascend AI Tools...</a></li>
<li><a href="https://cryptobriefing.com/deepseek-huawei-tilelang-nvidia-cuda/">DeepSeek and Huawei take aim at Nvidia&#x27;s software moat</a></li>
<li><a href="https://diesignal.com/articles/deepseek-open-sources-huawei-ascend-tools-in-push-against-nvidia-303a033e">DeepSeek Open - Sources Huawei Ascend Toolkit... — Die Signal</a></li>
<li><a href="http://insights.billionhopes.ai/2026/02/ByteDances-own-AI-chip-arriving.html">ByteDance developing custom AI Inference chip with Samsung</a></li>
<li><a href="https://www.reuters.com/world/china/bytedance-developing-custom-cpu-chips-support-ai-rollout-sources-say-2026-05-28/">ByteDance developing custom CPU chips to support AI rollout ...</a></li>
<li><a href="https://www.reuters.com/world/asia-pacific/bytedance-developing-ai-chip-manufacturing-talks-with-samsung-sources-say-2026-02-11/">EXCLUSIVE: ByteDance developing AI chip, in manufacturing ...</a></li>

</ul>
</details>

**Tags**: `#China AI`, `#Apple Intelligence`, `#Alibaba Qwen`, `#Huawei`, `#AI chips`

---

<a id="item-ai-industry-4"></a>
### [AliExpress and Tmall to Angel-Invest in AI Hardware Brands](https://www.leiphone.com/category/industrynews/prCErk1x9AsQgxw1.html) ⭐️ 6.0/10

At its 2026 annual summit and Double 11 merchant conference in Shenzhen on October 19, attended by more than 15,000 cross-border merchants, AliExpress and Tmall jointly launched a "China Brand Global Growth Plan" whose most notable element is that the platforms will take part in angel-round financing of promising AI hardware brands. AliExpress said it will commit dedicated funds, combined with Brand+ support and Tmall operational assistance, with the goal of incubating more than 100 AI hardware brands — described in the report as the first time an e-commerce platform has made angel investments. The article did not disclose the size of the fund, investment terms, or any specific target companies. The company framed the move against fast growth in the category: AliExpress said its AI hardware exports grew 100% year on year from January to July 2026, spanning embodied robots, cleaning robots, 3D printing and AR glasses, and it set a three-year target of 50% annual growth in both brand count and rolling brand GMV. The plan also covers Tmall key-account brands — with more than 10 already signed and plans to bring in over 500 — and factory-type brands, where AliExpress aims to help more than 1,000 factory brands achieve scale growth of over 100%.

rss · Leiphone 雷递网 · Oct 19, 20:04

**「Background」** AliExpress has been expanding its Brand+ program since September 2025, pitched in cross-border trade coverage as a way for Chinese brands to reach overseas customers at roughly half the cost of Amazon. The initiative reflects a wider divergence among Chinese cross-border platforms, with AliExpress positioning itself around brand services and overseas infrastructure rather than only low-cost goods. Its new plan extends that strategy upstream, from recruiting established brands to financing AI-hardware startups before their products reach maturity.

**「Why it matters」** If the program scales, AliExpress and Tmall would pair early equity stakes and first-launch rights with its 100-plus brand incubation target and 50% annual growth goals for brand count and rolling GMV, pushing cross-border platforms to compete for AI hardware brands at the angel stage instead of after they mature.

<details><summary>References</summary>
<ul>
<li><a href="https://www.amz123.com/t/XSsLi4zF">速 卖 通 Brand+ 品 牌 出 海 计 划 ，又 长 出 一家上市公司！ -AMZ123跨境导航</a></li>
<li><a href="https://www.pai.com.cn/p/01krj4dnjyp8k9jyjtq34m1nan">速 卖 通 Brand+ 活跃买家渗透 超 30%，成 品 牌 出 海 新主场 - 电商派</a></li>

</ul>
</details>

**Tags**: `#AI hardware`, `#Alibaba`, `#AliExpress`, `#angel investment`, `#cross-border e-commerce`

---

<a id="item-ai-industry-5"></a>
### [MemSilicon raises over RMB 400M Series A, taps ex-Graphcore chief for LPU push](https://www.leiphone.com/category/chips/56PWzwTNdteGx04q.html) ⭐️ 6.0/10

MemSilicon \(铭芯启睿\) has completed a Series A round of more than RMB 400 million, led by Boyuan Capital, with Bosch Ventures, Chuangling Capital, miHoYo, Zhongguancun Science City and GigaDevice participating and existing investors including FuRong Investment, CDB Science & Technology Innovation, Hengyu Capital, Jinqiu Fund, Shunxi Fund, Xiaomi Strategic Investment and CAS Star increasing their stakes. Former Graphcore president and Greater China general manager Lu Tao has joined as CEO and co-founder, and the company will continue commercializing resistive RAM \(RRAM\) while starting development of a first-generation LPU \(language processing unit\) that extends its business from memory into computing. The first LPU is aimed at full trillion-parameter models without quantization or speculative decoding, targeting 1,000 tokens per second per user at what Lu describes as a "high-speed rail" price — a limited premium over ordinary service rather than a niche offering. Lu, who previously led Cavium's China business and served as a vice president at Lightelligence, has assembled a core LPU team of roughly a dozen people covering hardware, compilers and system software; the first-generation chip will not use RRAM but more mature memory media, with large-capacity RRAM pursued separately. MemSilicon's team originates from the Chinese Academy of Sciences group of academician Liu Ming with more than two decades of memory research across RRAM, SRAM, MRAM and DRAM, and the company says it is in talks with leading cloud service providers and large-model companies, aiming to deliver a compute product within two to three years.

rss · Leiphone 雷递网 · Oct 19, 14:02

**「背景」** 铭芯启睿成立于2024年5月，最初的定位是用RRAM等新型存储技术突破传统计算架构的瓶颈；在本轮A轮融资之前，该公司已完成近亿元天使轮融资和超亿元Pre-A轮融资，其中Pre-A轮由国开科创、联想创投领投（tool-1-1、tool-1-2）。卢涛此前担任Graphcore总裁兼大中华区总经理；Graphcore以采用大SRAM架构的IPU挑战英伟达GPU，卢涛在2023年曾公开比较IPU与GPU在稀疏计算上的差异（tool-2-1、tool-2-2）。在大模型推理对低延迟和高吞吐的需求推动下，LPU这一路线受到更多关注，而铭芯启睿正试图把自身的存储积累延伸到计算芯片。

**「Why it matters」** MemSilicon's pivot adds a memory-centric contender to China's LPU field, where Hanxu Technology had already announced an MRAM-integrated uLPU inference architecture in August 2026, though MemSilicon's first chip will rely on more mature memory rather than RRAM and customer delivery is targeted only over the next two to three years.

<details><summary>References</summary>
<ul>
<li><a href="http://www.chuangtouzhijia.com/news/17107.html">铭 芯 启 睿 （ Memsilicon ）完成近亿元天使轮融资_创投之家</a></li>
<li><a href="https://news.qq.com/rain/a/20260105A02YZJ00">铭 芯 启 睿 完成超亿元Pre-A轮融资，持续发力高密度 RRAM ...</a></li>
<li><a href="https://i.ifeng.com/c/8RFVitLF7jx">英伟达挑战者？ 专访 Graphcore 总 裁 、 大 中 华 区 总 经 理 卢 涛 ：IPU...</a></li>
<li><a href="https://www.jiemian.com/article/9384415.html">AI芯片独角兽 Graphcore ...</a></li>
<li><a href="https://post.smzdm.com/p/al3xkgk0/">2000 Tokens/s！ 寒序科技 推 出国产 LPU ...</a></li>

</ul>
</details>

**Tags**: `#AI芯片`, `#融资`, `#LPU`, `#RRAM`, `#人事变动`

---

<a id="item-ai-industry-6"></a>
### [Report Claims Claude Code Handles and Reviews Most Code Without Humans](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652735857&amp;idx=2&amp;sn=080a2d5531a5d51a3afe813509c04e82) ⭐️ 5.0/10

Chinese technology outlet Xinzhiyuan reported that Claude Code now handles and reviews most code without human involvement, with the headline asserting that 90% of code no longer passes through humans. The supplied item offers no methodology, benchmark data, time frame, or definition of what counts as human review. It presents the claim as evidence of a broader shift toward autonomous AI coding workflows. The report is a single-source media account, and the item does not include confirmation from Anthropic or independent verification.

rss · 新智元 · Oct 19, 10:36

**「Context: Claude Code and agentic coding tools」** Claude Code is Anthropic's terminal-based agentic coding tool, which the company introduced as a limited research preview that lets developers delegate substantial engineering tasks to Claude directly from the command line. It sits alongside Anthropic's broader Claude assistant, first released as a chatbot in March 2023, which the company now also sells through agentic tools including Claude Code and Claude Cowork for non-programmers. The wider category of AI coding agents has grown around such terminal and IDE integrations, in which the model plans and executes multi-step code changes rather than only suggesting inline completions.

**「Impact」** If the claim holds, the main consequence is a shift of the developer bottleneck from writing and reviewing code to specifying intent and auditing agent output — a direction consistent with surveys cited in 2026 industry guides, which report 84% of developers using AI-assisted programming and a trend toward agentic code review, though the item itself offers no verifiable metrics to confirm that most Claude Code output now bypasses human review.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Claude_%28AI%29">Claude (AI) - Wikipedia</a></li>
<li><a href="https://www.youtube.com/watch?v=AJpK3YTTKZ4">Introducing Claude Code - YouTube</a></li>
<li><a href="https://www.coderio.com/blog/innovation/agentic-ai-software-development-changes-tools-start-making-decisions/">Agentic AI in Software Development: 2026 Engineering Guide</a></li>
<li><a href="https://www.critique.sh/ai-code-review-trends-2026">AI Code Review Trends in 2026 — What Is Actually Changing</a></li>

</ul>
</details>

**Tags**: `#Claude Code`, `#AI coding agents`, `#Anthropic`, `#developer tools`, `#automation`

---

<a id="item-ai-industry-7"></a>
### [DeepSeek V4.1 Flash update, Nvidia's 1.68x Kimi K3 speedup lead AI roundup](https://www.leiphone.com/category/zaobao/DlLESyleeLkyq5Dy.html) ⭐️ 5.0/10

A Chinese-language news roundup dated October 18 reports that DeepSeek pushed its V4.1 Flash model to a new build, V4.1-Flash-1017, across its web, app and API endpoints, saying self-feedback reinforcement-learning training improved the model's ability to build complete projects from scratch in areas such as game development and 3D modeling, while token usage fell more than 50% versus the prior version in most tested scenarios. DeepSeek also opened Search and Fetch API endpoints to the public at 5 yuan per 1,000 calls, and separately consolidated its Harness, Web, App and Platform teams into a single product department led by former Harness head Cui Tianyi. On the infrastructure side, an Nvidia CentML engineer contributed an upstream vLLM optimization that raised inference throughput for the 2.8-trillion-parameter Kimi K3 model to 423 tokens per second per user on GB300 NVL72 hardware, a 1.68x gain, via a roughly 12,000-line decoding megakernel written in Cute DSL; Nvidia is reportedly working on similar optimizations for DeepSeek V4.1. The roundup also states that OpenAI will develop humanoid robots, with Sam Altman describing the core of the effort as building the robot's "brain." These items are presented as brief news blurbs without published benchmarks, sourcing detail or technical documentation.

rss · Leiphone 雷递网 · Oct 19, 09:40

**「Background」** DeepSeek's V4.1-Flash-1017, released and open-sourced on October 17, 2026, is a mixture-of-experts model with roughly 763 billion parameters, million-token context support, and self-feedback reinforcement learning aimed at end-to-end project work such as game creation and 3D modeling; one independent review reports a 77.0 score on DeepSWE. Kimi K3 is a 2.8-trillion-parameter model that Nvidia serves through vLLM on GB300 NVL72 hardware, the same platform used to demonstrate the 1.68x speedup. OpenAI's humanoid-robot effort was confirmed publicly by CEO Sam Altman in September 2026, when he said the company would "definitely" build a humanoid while stressing that the AI "brain" should come before the hardware body.

**「Why it matters」** Hand-tuned serving kernels from Nvidia paired with DeepSeek's reported \>50% token reduction point to inference cost per token, rather than raw model capability, becoming the main competitive battleground for large-model providers.

<details><summary>References</summary>
<ul>
<li><a href="https://www.airosetta.com/en/news/deepseek-v4-1-flash-1017-open-source">DeepSeek Releases V4.1-Flash-1017: Performance Boost, Open ...</a></li>
<li><a href="https://www.marktechpost.com/2026/10/17/deepseek-just-released-v4-1-flash-1017-scores-77-0-on-deepswe-opens-search-api/">DeepSeek Just Released V4.1-Flash-1017, Scores 77.0 on ...</a></li>
<li><a href="https://build.nvidia.com/moonshotai/kimi-k3/modelcard">kimi - k 3 Model by Moonshotai | NVIDIA NIM</a></li>
<li><a href="https://trashexpert.ru/news/software-news/kimi-vllm-inference-optimization">SemiAnalysis: генерация Kimi K 3 в vLLM ускорилась в 1 , 68 раза</a></li>
<li><a href="https://www.forbes.com/sites/johnkoetsier/2026/09/03/openai-is-making-a-humanoid-robot-everyone-should-have-one/">OpenAI Is Making A Humanoid Robot . Sam Altman Says Everyone...</a></li>
<li><a href="https://www.aibase.com/news/30835">Altman Confirms OpenAI &#x27;s In-House Humanoid Robot : Home Use Is...</a></li>

</ul>
</details>

**Tags**: `#DeepSeek`, `#OpenAI`, `#humanoid robots`, `#inference optimization`, `#AI model releases`

---