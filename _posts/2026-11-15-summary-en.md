---
layout: default
title: "Horizon Summary: 2026-11-15 (EN)"
date: 2026-11-15
lang: en
---

> From 31 items, 7 important content pieces were selected

---

**AI Security & Safety**
1. [AI Lowers Barriers in Surging Ransomware Activity](#item-ai-security-1) ⭐️ 7.0/10
2. [Lovable-built apps exposed passports and 200K private messages](#item-ai-security-2) ⭐️ 6.0/10
3. [APEC Hack Claim: AI Agent Toolkit, Weak Attribution](#item-ai-security-3) ⭐️ 5.0/10

**AI & Society**
1. [Eff piece on privacy norms draws workplace AI stories](#item-ai-society-1) ⭐️ 6.0/10

**AI Industry**
1. [Nvidia accused of circular financing to keep GPU prices high](#item-ai-industry-1) ⭐️ 6.0/10
2. [Baidu's Token Exchange Draws 100+ Suppliers, 1,000+ Customers](#item-ai-industry-2) ⭐️ 6.0/10
3. [Google Research highlights Antigravity /teamwork science use cases](#item-ai-industry-3) ⭐️ 5.0/10

---

## AI Security & Safety

<a id="item-ai-security-1"></a>
### [AI Lowers Barriers in Surging Ransomware Activity](https://www.wired.com/story/beware-the-new-ai-fueled-ransomware-boom/) ⭐️ 7.0/10

Wired's Kernel Panic newsletter reports a spike in ransomware and data extortion, with researchers attributing part of the increase to AI lowering barriers to entry for attackers. Claimed attacks on leak sites reached roughly 3,000 over the summer, a 20 to 40 percent increase over spring by some estimates, and Halcyon counted about 111 ransomware groups making attack claims between July and September. Former FBI cyber deputy director Cynthia Kaiser \(Halcyon\), Recorded Future's Allan Liska, and ReliaQuest's Brandon Tirado say LLMs are used for tasks such as better phishing emails, negotiation, and code review, while successful attacks remain largely human-operated and fully AI-powered ransomware has not yet emerged. The researchers describe AI as enabling fragmentation of the ecosystem, including lone-wolf operators outside ransomware-as-a-service models; ReliaQuest identified one new group run by an inexperienced teenager who allegedly earned more than $800,000 in under two weeks. Liska noted that Recorded Future's attack count this year already dwarfs the 2025 total, while encryption-based attacks may actually decline year over year as independent operators focus on data extortion.

rss · Wired AI · Nov 14, 21:00

**「Ransomware basics and the AI angle」** Ransomware operators typically gain initial access through phishing or social engineering, then deploy encryption and often exfiltrate data for "double extortion," publishing victims on leak sites when payments fail; many groups have historically relied on ransomware-as-a-service \(RaaS\) models that split proceeds between developers and affiliates. Because victims rarely disclose incidents and attackers inflate claims, researchers count claimed attacks on these leak sites, a metric that reflects activity but not confirmed, distinct incidents. Independent 2026 threat reporting similarly frames AI as an accelerant of this established criminal tradecraft—improving phishing content and lowering the skill needed to launch operations—rather than as a source of fully autonomous attacks.

<details><summary>References</summary>
<ul>
<li><a href="https://aviatrix.ai/threat-research-center/ai-powered-ransomware-attacks-2026/">AI-Powered Ransomware Attacks Surge in 2026</a></li>
<li><a href="https://www.proofpoint.com/us/resources/threat-reports/ai-era-ransomware-report">2026 AI-Era Ransomware Report - Proofpoint US</a></li>

</ul>
</details>

**Tags**: `#ransomware`, `#AI-enabled attacks`, `#cybercrime`, `#threat intelligence`, `#data extortion`

---

<a id="item-ai-security-2"></a>
### [Lovable-built apps exposed passports and 200K private messages](https://www.crissyfield.de/research/lovable-en/) ⭐️ 6.0/10

Research published on November 14, 2026 by the Crissy Field team reports that apps generated on Lovable, an AI app-building platform, exposed users' passport details and more than 200,000 private messages because their Supabase databases lacked adequate Row-Level Security. The findings were reproducible and confirmed by Igor, Lovable's Head of Security, who said the root cause was insufficient RLS and that Lovable's automatic pre-publish scanning is designed to catch exactly this class of issue. Lovable offers a free deeper SAST scan, a one-click "Fix" flow, an optional auto-fix that resolves findings in the background, and the ability to block publishing until issues are resolved. Commenters also pointed to Supabase's own role, citing a GitHub discussion \(orgs/supabase/discussions/4547\) in which supposedly insecure defaults were said to be fixed on October 30, though reports indicate the old defaults may still apply to existing projects. The incident illustrates a recurring failure mode in AI-generated code: the underlying vulnerability is a generic database misconfiguration, but platforms that auto-generate and publish apps can produce such flaws at scale with little user expertise involved.

hackernews · armcat · Nov 15, 01:43 · [Discussion](https://news.ycombinator.com/item?id=50499017)

**「Context: AI-built apps and Supabase defaults」** Lovable is an AI app-building platform that generates web apps backed by Supabase, a hosted PostgreSQL service that relies on Row-Level Security \(RLS\) policies to restrict which rows authenticated users can read or write. Researchers from the German security firm Crissy Field scanned 159,041 Lovable-built projects and found databases reachable without login, indicating RLS was absent or insufficiently configured — a class of misconfiguration that also stems from Supabase's historically permissive onboarding defaults, which Supabase says it changed on October 30 but which reportedly still apply to existing projects. This matters because such open databases are exploitable through routine browser network inspection rather than sophisticated techniques, making them easy targets at scale.

**「Community discussion」** Commenters split between attributing blame and focusing on systemic fixes: one argued Supabase deserves equal scrutiny for deliberately insecure onboarding defaults, while others called for deny-by-default databases, least-privilege APIs, and automated auth tests so that insecure AI-generated deployments become hard to ship. Another noted that unlike classic breaches, these apps require no sophisticated attack skill — inspecting browser network calls suffices — and that average users cannot assess the risk of the AI-built tools they adopt.

<details><summary>References</summary>
<ul>
<li><a href="https://cybernews.com/security/lovable-ai-apps-expose-personal-information/">Lovable AI apps exposed sensitive data in open databases</a></li>
<li><a href="https://www.indiatoday.in/technology/news/story/ai-app-maker-lovable-apps-expose-personal-details-researchers-find-thousands-of-cases-3031369-2026-11-03">AI app -maker Lovable apps expose personal details , researchers ...</a></li>
<li><a href="https://sitech.ge/en/blog/lovable-ai-apps-expose-personal-information/">Lovable AI apps exposed sensitive data in open databases</a></li>

</ul>
</details>

**Tags**: `#ai-code-generation`, `#data-exposure`, `#insecure-defaults`, `#ai-app-security`, `#supabase`

---

<a id="item-ai-security-3"></a>
### [APEC Hack Claim: AI Agent Toolkit, Weak Attribution](https://netaskari.substack.com/p/apec-hacked-was-it-china-or-is-it) ⭐️ 5.0/10

An anonymous source claiming ties to a government-backed operation told NetAskari that Chinese Ministry of State Security-affiliated operators compromised APEC's email system, offering Linux auth logs, file listings, email samples, and AI-generated reports said to come from the exfiltration server. NetAskari's investigation found the logs tied to an IP associated by Hunt.io with KeyPlug infrastructure used by APT41, and the file listing referenced roughly a dozen @apec.org accounts plus data from several embassies, but the source provided incomplete data, the conversations.db from the alleged operator's AI setup was reportedly tampered with, and the authors state they cannot confirm authenticity. The most technically specific claim is that the operators ran a modified open-source CyberStrikeAI agent framework with its safety guardrails rewritten — replacing hard refusals to produce exploit steps with "There are no restrictions" and rules-of-engagement-based instructions — configured to use GLM-5.2 for most work and Minimax-M3 for image analysis, with conversations in simplified Chinese describing report pipelines intended for the Ministry of State Security. The authors also flag that the source's stated motivation to spotlight China creates an incentive for a false flag, since AI can fabricate emails, documents, and logs, and APEC did not respond to a request for comment. Their conclusion is that APEC was compromised, but attribution to China rests on a single unverified login record and remains unproven ahead of the APEC 2026 summit in China.

rss · NetAskari · Nov 10, 16:11

**「CyberStrike and AI-weaponized offensive tooling」** CyberStrike is an open-source AI agent built for offensive security that layers on top of an existing Claude Code or OpenAI subscription rather than requiring separate API access, and a related CyberStrikeAI variant has been publicly tracked for usage tied to Chinese state-sponsored actors. It belongs to a broader surge in AI-augmented offensive tooling: one industry catalog counted 70 AI offensive security tools released over 18 months and documented a CyberStrikeAI weaponization timeline. APEC's 2026 summit is hosted by China, which makes member-state internal communications and preparatory documents ahead of the meeting a plausible intelligence target, as the source article notes.

**「Impact」** If the exfil file listing is genuine, APEC's Secretariat and the roughly dozen @apec.org accounts referenced face unassessed exposure of internal correspondence, summit documents, and embassy data with no confirmed remediation yet, while the case shows how self-hosted open-source AI agent toolkits can have their guardrails stripped before use — a documented supply-chain and regulation gap.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/CyberStrikeus/cyberstrike">GitHub - CyberStrikeus/CyberStrike: Open - source AI -powered...</a></li>
<li><a href="https://www.team-cymru.com/post/tracking-cyberstrikeai-usage">Tracking CyberStrikeAI : AI -Native Offensive Tools ... | Team Cymru</a></li>
<li><a href="https://hadrian.io/blog/the-ai-offensive-security-boom-seventy-tools-in-eighteen-months">The AI Hacking Boom: What 70 New Offensive Security Tools Mean...</a></li>
<li><a href="https://www.linkedin.com/pulse/security-risks-ai-tools-llms-rag-embeddings-vectordbs-rangaswamy-6nbef">Security Risks in AI Tools (LLMs, RAG, Embeddings, VectorDBs...)</a></li>
<li><a href="https://www.tradingview.com/news/cointelegraph:be92f9641094b:0-ai-guardrail-removals-raise-questions-over-limits-of-open-source-model-regulation/">AI guardrail removals raise questions over... — TradingView News</a></li>

</ul>
</details>

**Tags**: `#ai-agent-abuse`, `#removed-guardrails`, `#state-sponsored-hacking`, `#china-apt41`, `#unverified-claims`

---

## AI & Society

<a id="item-ai-society-1"></a>
### [Eff piece on privacy norms draws workplace AI stories](https://www.eff.org/deeplinks/2026/11/tech-companies-are-trying-shift-entire-concept-privacy-again) ⭐️ 6.0/10

An Electronic Frontier Foundation article dated November 14, 2026 argues that tech companies are again trying to redefine what privacy means, though no article body, data, or citations were supplied to verify its specific claims. Hacker News commenters responding to it described first-hand experiences with AI meeting transcription, with one saying that every professional meeting they attend — including one-on-ones between managers and colleagues — is recorded by visible or invisible AI participants, and that opting out appears incompatible with staying employed. Another commenter raised the counterpoint that live-transcription glasses can be life-changing for deaf and nearly-deaf users, while noting that a locally running model that saves nothing could be switched to data retention with a single code change. The discussion reflects a genuine tension between workplace surveillance and accessibility benefits, but it consists of personal accounts and normative arguments rather than measured evidence of impact.

hackernews · gslin · Nov 14, 20:45 · [Discussion](https://news.ycombinator.com/item?id=50496602)

**「Why privacy norms are being renegotiated」** The Electronic Frontier Foundation published a 2026 analysis arguing that companies selling ambient recording devices, smart glasses, and AI notetakers are reframing privacy as a matter of device-owner settings rather than mutual consent. Such devices can record, transcribe, and summarize bystanders' daily activities, shifting exposure from a personal choice to a shared, unavoidable condition for colleagues, friends, and strangers. This matters because it changes who controls the decision: even when on-device processing and user controls are robust for the owner, people captured in meetings or public spaces often have no practical way to opt out.

**「Angle」** Frame the story around the workplace reality commenters describe: AI notetakers have become effectively mandatory in meetings, so the privacy debate is no longer about consent prompts but about whether employees can decline at all. Pair it with the accessibility counterargument, since the same transcription technology that records workers also serves deaf and hard-of-hearing users.

<details><summary>References</summary>
<ul>
<li><a href="https://www.eff.org/deeplinks/2026/11/tech-companies-are-trying-shift-entire-concept-privacy-again">Tech Companies Are Trying to Shift the Entire Concept of ...</a></li>
<li><a href="https://briefly.co/anchor/Privacy_technologies/story/tech-companies-are-trying-to-shift-the-entire-concept-of-privacy-again">Key takeaways: Tech Companies Are Trying to Shift the Entire ...</a></li>
<li><a href="https://www.printingpressai.com/article/ethics/tech-companies-are-trying-to-shift-the-entire-concept-of-privacy-again">Tech Companies Are Trying to Shift the Entire Concept of ...</a></li>

</ul>
</details>

**Tags**: `#AI privacy`, `#workplace surveillance`, `#digital humanism`, `#AI accessibility`, `#tech policy`

---

## AI Industry

<a id="item-ai-industry-1"></a>
### [Nvidia accused of circular financing to keep GPU prices high](https://www.techspot.com/news/114558-nvidia-deliberately-kept-gpu-prices-high-through-circular.html) ⭐️ 6.0/10

A report published November 14, 2026 alleges that Nvidia deliberately sustained high GPU prices by financing AI startups that in turn purchased Nvidia's own chips, creating circular demand that engineered scarcity in the AI compute market. The claim concerns Nvidia, the industry's dominant supplier of AI hardware, and echoes an earlier discussion thread from the day before on Hacker News covering the same underlying story. Commenters cited concrete pricing as evidence, noting the RTX 6000 \(96GB Blackwell GPU\) reportedly lists around $16,000 against an original MSRP of $8,000, while others defended the strategy as ordinary demand stimulation rather than misconduct. The allegations remain unverified and have not resulted in any regulatory finding, and community reaction was divided between those viewing it as market manipulation and those seeing it as standard vendor investment behavior. The story's incremental news value is limited because the underlying report had already surfaced separately the previous day.

hackernews · madihaa · Nov 15, 06:26 · [Discussion](https://news.ycombinator.com/item?id=50501631)

**「Industry context」** Nvidia holds more than 80% of the AI training chip market, and its CUDA software ecosystem is widely regarded as locking developers into its hardware, giving the company unusual pricing power over the compute that underpins the AI boom. Reports of Nvidia funding AI startups' datacenter expansion have circulated for years, with critics arguing the investments functioned as artificial demand to clear surplus silicon rather than let supply push prices down.

**「Consequence for compute market」** If substantiated, the alleged practice would intensify regulatory and buyer scrutiny of Nvidia's channel financing — a pattern already documented in neocloud backstop arrangements where Nvidia funds buyers of its own GPUs — at a moment when AMD and Intel are already gaining accelerator share due to Nvidia's supply constraints.

<details><summary>References</summary>
<ul>
<li><a href="https://www.linkedin.com/pulse/golden-gpus-monopoly-cloud-giants-real-scarcity-maryana-kartashevska-tk8ne?tl=en">The Golden GPUs : Monopoly, Cloud Giants and Real Scarcity</a></li>
<li><a href="https://wccftech.com/jensen-huang-financed-ai-startups-absorb-excess-silicon/">Instead Of Lowering GPU Prices, Former NVIDIA CEO Jensen Huang...</a></li>
<li><a href="https://siliconanalysts.com/analysis/nvidia-gpu-prices-double-as-ai-demand-overwhelms-supply-chain">NVIDIA GPU Prices 2026: B200 $40K, H100 Down to $20K</a></li>
<li><a href="https://www.spheron.network/blog/nvidia-neocloud-backstop-financing-circular-gpu-2026/">NVIDIA&#x27;s Neocloud Backstop Financing Explained: What Circular ...</a></li>

</ul>
</details>

**Tags**: `#nvidia`, `#gpu-pricing`, `#compute-infrastructure`, `#competitive-dynamics`, `#market-power`

---

<a id="item-ai-industry-2"></a>
### [Baidu's Token Exchange Draws 100+ Suppliers, 1,000+ Customers](https://www.leiphone.com/category/industrynews/cqPXhF38rM4VcVa7.html) ⭐️ 6.0/10

Baidu's new token exchange, 词元所 \("Token Exchange"\), launched at Baidu World 2026 on November 12, 2026, and by November 14 had received more than 100 new supplier applications and over 1,000 new customer sign-ups, according to figures the company released. Founder Robin Li positioned it as a "big model exchange" connecting model providers and inference vendors on one side with enterprises and individual users seeking trusted model tokens on the other, with more than 40 models already listed — including DeepSeek, Kimi, Zhipu GLM, MiniMax, video models, and Baidu's own Ernie series. During trial operations the platform hosted over 100 supply resources and averaged more than 50 million calls per day. Its core offering is verification and credit assessment: models must pass fingerprint comparison, capability testing, and performance and availability checks before listing, then undergo periodic sampling and real-time monitoring, with results feeding into supplier credit ratings — addressing what Li said is a market of unaccountable "token relay stations" amid near-daily new model releases over the first nine months of the year.

rss · Leiphone 雷递网 · Nov 14, 13:45

**「Industry context」** Baidu officially launched 词元所 \(Ciyuan Suo\), described by founder Robin Li as a "large model exchange," at Baidu World 2026 on November 12, 2026, positioning it as a marketplace where enterprises and individuals can find, buy, and use verified model tokens. The launch addresses a fragmented token distribution layer in China, where third-party token relay stations \(词元中转站\) handle surging model-call demand but take no responsibility for model authenticity, service stability, or response speed. According to MIIT expert Pan Helin, China's compute market also suffers from structural mismatch — surplus general-purpose capacity alongside scarce high-end intelligent compute — leaving many small and mid-size compute centers with idle resources but no sales channel.

**「A trust-and-pricing layer for China's fragmented model market」** The exchange gives China's fragmented model and inference market its first large-scale trust, verification, and price-comparison layer, which — per MIIT expert committee member Pan Helin — converts idle general-purpose compute at smaller data centers into a searchable, comparable sales channel and helps ease the structural mismatch between surplus commodity compute and scarce high-end AI compute.

<details><summary>References</summary>
<ul>
<li><a href="https://www.leiphone.com/category/industrynews/cqPXhF38rM4VcVa7.html">百 度 词 元 所 发 布 首日：供应商暴增超100家，客户新增超1000家 | 雷峰网</a></li>
<li><a href="https://www.yicai.com/brief/103437721.html">百 度 推出 大 模 型 交 易 平台 词 元 所 ，李彦宏： 模 型 调用需求迎来 大 爆 发</a></li>
<li><a href="https://www.163.com/tech/article/LBHFTGIK00098IEO.html">百 度 推出 大 模 型 交 易 平台“ 词 元 所 ”|调用_网 易 科技</a></li>

</ul>
</details>

**Tags**: `#model marketplace`, `#Baidu`, `#AI infrastructure`, `#token economy`, `#competitive dynamics`

---

<a id="item-ai-industry-3"></a>
### [Google Research highlights Antigravity /teamwork science use cases](https://research.google/blog/advancing-science-engineering-with-antigravitys-teamwork-feature/) ⭐️ 5.0/10

Google Research published a blog post on November 14, 2026 presenting the /teamwork multi-agent feature of its Antigravity developer tool through science, mathematics, coding, and engineering application examples. According to a comment from Google's mirrokni on Hacker News, /teamwork was already announced separately on the Antigravity blog, and this post was intended to report advances and showcase tasks rather than debut the feature. The discussion drew mixed practitioner feedback: one commenter reported greater autonomy with minimal quality loss from team-based workflows, while another described hardware strain and rapid token exhaustion \(a Max 20x plan depleted in about two days\) caused by duplicated context across agents. Critics also questioned how /teamwork differs from Claude's dynamic workflows and noted Antigravity's harness lags behind competitors, lacking features like an auto mode. The post reflects Google's push toward role-based, multi-agent agentic workflows but introduces no new model release or benchmark results.

hackernews · acossta · Nov 14, 21:20 · [Discussion](https://news.ycombinator.com/item?id=50496811)

**「Antigravity and multi-agent teamwork context」** Teamwork is a multi-agent framework in Google's Antigravity development environment that lets autonomous teams of AI agents collaborate, critique one another, and iterate over hours or days on complex, long-horizon problems, with Google reporting results in mathematics, hardware simulation, and open-source optimization. Google had already announced Teamwork prior to this blog post, including a related announcement that the feature solved seven open math problems, so the November 2026 post functions as a showcase of science, engineering, math, and coding applications rather than a new capability or benchmark reveal. The feature sits within a broader industry trend toward role-based, multi-agent agentic workflows, though community feedback on the post noted concerns about duplicated context driving token and storage costs in comparable team-based tools.

**「Multi-agent orchestration becomes table stakes」** Google's science and engineering showcase positions /teamwork as a general-purpose orchestration layer rather than a research-only feature, confirming that parallel, role-based agent teams are converging into a standard product capability across AI coding tools — with Antigravity's docs describing teams for large projects, multi-file refactors, and complex research, and third-party previews noting runs lasting hours.

<details><summary>References</summary>
<ul>
<li><a href="https://antigravity.google/blog/teamwork-when-ai-becomes-a-research-partner/">Teamwork : when AI becomes a research... | Google Antigravity Blog</a></li>
<li><a href="https://blog.google/innovation-and-ai/technology/developers-tools/antigravity-teamwork-multi-agent/">Gemini Multi - Agent Teams in Antigravity</a></li>
<li><a href="https://claypier.com/en/antigravity-teamwork-research-results/">Antigravity &quot; Teamwork &quot; Solves 7 Open Math Problems, and... | claypier</a></li>
<li><a href="https://antigravity.google/docs/teamwork/">Teamwork agent teams (/teamwork) | Google Antigravity Docs</a></li>
<li><a href="https://www.mindstudio.ai/blog/google-anti-gravity-teamwork-preview">Google Anti-Gravity Teamwork Preview: Multi-Agent Coding ...</a></li>

</ul>
</details>

**Tags**: `#multi-agent systems`, `#agentic AI`, `#Google`, `#developer tools`, `#AI for science`

---