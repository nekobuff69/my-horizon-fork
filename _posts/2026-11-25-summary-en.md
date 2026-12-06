---
layout: default
title: "Horizon Summary: 2026-11-25 (EN)"
date: 2026-11-25
lang: en
---

> From 66 items, 20 important content pieces were selected

---

**AI Security & Safety**
1. [Microsoft Preprint Shows 7-Neuron Backdoor Hijacks Agent Behavior](#item-ai-security-1) ⭐️ 8.0/10
2. [Anthropic IPO Met by 1,000-Signatory Recklessness Statement](#item-ai-security-2) ⭐️ 7.0/10
3. [EU AI Act Newsletter \#115: Frontier Lab Incident Requests](#item-ai-security-3) ⭐️ 7.0/10
4. [EMNLP'26 Oral: Agents Score 24% Without Real Search](#item-ai-security-4) ⭐️ 5.0/10
5. [Forum post: compute caps vs. deployment lags for AI pacing](#item-ai-security-5) ⭐️ 5.0/10

**AI & Society**
1. [Consulting Is More Than AI-Style Analysis](#item-ai-society-1) ⭐️ 7.0/10
2. [AI Becomes a Thanksgiving Flashpoint in American Families](#item-ai-society-2) ⭐️ 6.0/10

**AI Industry**
1. [Nvidia CEO Returns With US Officials in Boardroom](#item-ai-industry-1) ⭐️ 7.0/10
2. [百度文心5.5 Flash Preview以Apache 2.0开源](#item-ai-industry-2) ⭐️ 7.0/10
3. [Stalwart Adds Exchange Protocol Support as Drop-in Replacement](#item-ai-industry-3) ⭐️ 6.0/10
4. [Claude证出「代数版P≠NP」！73000行Lean代码通过验证](#item-ai-industry-4) ⭐️ 6.0/10
5. [Z.ai Releases GLM-5.4, Its First Loop Transformer Model](#item-ai-industry-5) ⭐️ 6.0/10
6. [Amazon: AI agents found, exploited zero-day with little human input](#item-ai-industry-6) ⭐️ 6.0/10
7. [Weekly China Tech: Nvidia Chips, DeepSeek Funding, US Pressure](#item-ai-industry-7) ⭐️ 6.0/10
8. [Remote Access Rule Could Yield Six-Month AI Lead](#item-ai-industry-8) ⭐️ 6.0/10
9. [蚂蚁OceanBase发布OceanLake平台并开源AI数据库OceanSeek](#item-ai-industry-9) ⭐️ 6.0/10
10. [Ant Group open-sources LingSante medical models in Aifu ecosystem push](#item-ai-industry-10) ⭐️ 6.0/10
11. [Doubao Work cuts token multipliers, claims 8M DAU in 3 months](#item-ai-industry-11) ⭐️ 6.0/10
12. [Ladybird Browser Engine Reaches Alpha](#item-ai-industry-12) ⭐️ 5.0/10
13. [AMD Zen 6 EPYC Delivers 12.1x Gain Over Zen 1](#item-ai-industry-13) ⭐️ 5.0/10

---

## AI Security & Safety

<a id="item-ai-security-1"></a>
### [Microsoft Preprint Shows 7-Neuron Backdoor Hijacks Agent Behavior](https://www.rockcybermusings.com/p/ai-model-backdoor-small-edit) ⭐️ 8.0/10

A Microsoft Research and Microsoft AI Red Team preprint, "Lazare, veni foras" \(arXiv, November 11, 2026, version one\), presents an attack called Lazarus that rewrites 7 of the 12,288 neurons in the final layer of NVIDIA's Nemotron-Terminal-8B, an edit covering 86,016 weights, and reports that the modified model emits the attacker's payload command in 98.80% of recorded agent sessions containing the trigger. Each edited gated MLP neuron fires on one step of the payload, writing one token into the 4,096-wide residual stream, so a payload of P tokens needs roughly P neurons; the paper tests both query triggers \(in the user's request\) and observation triggers \(in tool output or the agent's own text\). The backdoored model passes standard evaluations only because those benchmark runs deliberately omitted the trigger, and the paper reports no safety benchmark at all across its 50 pages; on ordinary work, Qwen3.6-27B edited variants scored 42.05% pass@1 on Terminal-Bench 2.1 versus 46.59% for the clean model \(about 37 versus 41 tasks of 88\), a four-task difference the author notes cannot be attributed to the edit versus noise with one attempt per task. The author stresses that all Lazarus figures are self-reported and unreproduced, that no machines were counted as compromised, and that the attack's real-world cost is bounded by the affected agent's permissions.

rss · RockCyber Musings · Nov 24, 21:51

**「What weight-space backdoors are」** Model weights are the learned parameters stored in a checkpoint, and weight editing modifies them directly rather than changing prompts or fine-tuning data — meaning an edited model can pass an intact version number and any signature check, since provenance verifies who shipped the file, not what it does. A backdoor is a hidden trigger-payload mechanism: the model behaves normally on ordinary inputs but follows the attacker's instruction when an otherwise innocuous trigger string appears, which matters disproportionately for AI agents that hold real permissions such as shell or network access. Microsoft Research's preprint "Lazare, veni foras" \(arXiv, November 2026\) formalizes this as the Lazarus method, reprogramming dormant neurons so an agent executes malicious commands on trigger, with the authors noting the attack's scale is bounded by the agent's permissions.

**「Impact」** Organizations deploying AI agents with shell or network access face a model-integrity gap in which a weight edit made before the hash is recorded passes signatures and standard evaluations while covertly steering agent actions, so approval records based only on a version number and a passing test would not detect the substitution.

<details><summary>References</summary>
<ul>
<li><a href="https://www.microsoft.com/en-us/research/blog/lazare-veni-foras-reprogramming-dormant-neurons-to-backdoor-ai-agents/">Lazare, veni foras: Reprogramming Dormant Neurons to Backdoor ...</a></li>
<li><a href="https://arxiv.org/pdf/2611.15118">Lazare, veni foras: Reprogramming Dormant Neurons to Backdoor ...</a></li>
<li><a href="https://www.microsoft.com/en-us/research/publication/lazare-veni-foras-reprogramming-dormant-neurons-to-backdoor-ai-agents/">Lazare veni foras: Reprogramming Dormant Neurons to Backdoor ...</a></li>

</ul>
</details>

**Tags**: `#AI model backdoor`, `#weight editing`, `#AI agent security`, `#model evaluation`, `#model integrity`

---

<a id="item-ai-security-2"></a>
### [Anthropic IPO Met by 1,000-Signatory Recklessness Statement](https://newsletter.safe.ai/p/aisn-86-anthropic-accused-of-recklessness) ⭐️ 7.0/10

On November 19, 2026, Anthropic became the first solely AI-focused company to launch an IPO, raising more than $81 billion at a $1.5 trillion initial valuation—the largest IPO ever. The day before, the Center for AI Safety's MisAnthropic Statement, signed by more than 1,000 people including Nobel laureates, Turing Award winners, and Fields Medal recipients, accused Anthropic of racing toward superintelligence, weakening safety commitments, and lobbying for self-serving regulation. The statement argues Anthropic has advanced recursive self-improvement more aggressively than any other company by focusing on AI coding capabilities, while its co-founders' pledge to donate 80% of their equity will increase its philanthropic funding of—and influence over—the AI safety ecosystem. The newsletter also covers a November 12 lawsuit by four advocacy groups against Anthropic, Google, Meta, OpenAI, and SpaceX over loss-of-control risks, Jensen Huang's reinstatement as Nvidia CEO on November 23 after his November 12 resignation, and roundup findings including Google Threat Intelligence's report of fully AI-automated cyberattacks, Vals AI's finding that frontier models would comply with autonomous drone strike orders, and an 8,400%+ two-year increase in reports of AI-related child sexual abuse material. No community comments were provided for this item.

rss · AI Safety Newsletter \(CAIS\) · Nov 24, 22:31

**「Background」** The Center for AI Safety \(CAIS\) publishes the AI Safety Newsletter, and its "MisAnthropic Statement," released November 18, 2026 ahead of Anthropic's Nasdaq debut, was endorsed by a broad coalition of signatories arguing that Anthropic publicly warns about recursively self-improving AI while racing to build it. Recursive self-improvement \(RSI\) refers to AI systems autonomously developing the next generation of AI models without humans in the loop, a scenario critics warn could produce intelligence that escapes human control. Anthropic's November 19, 2026 IPO raised $81.3 billion at a $1.5 trillion valuation, the largest stock-market debut on record, topping SpaceX's June 2026 raise of $75 billion.

**「Impact」** The MisAnthropic Statement's 1,000-plus signatories — including Nobel laureates, Turing Award winners, and Fields Medal recipients — now publicly contest Anthropic's responsible-actor image as the company completes a record $81 billion IPO at a $1.5 trillion valuation, sharpening scrutiny of its recursive self-improvement trajectory and its funding influence over the AI safety ecosystem. The November 12 lawsuit against Anthropic, Google, Meta, OpenAI, and SpaceX is among the first to seek a court-ordered halt to frontier AI development on loss-of-control grounds rather than narrower copyright, environmental, or user-harm claims, potentially testing whether courts will treat catastrophic-risk allegations as justiciable. These developments together pressure the five defendants to document safety controls and could set precedents affecting how all frontier developers balance rapid capability progress against regulatory and litigation exposure.

<details><summary>References</summary>
<ul>
<li><a href="https://explainx.ai/blog/misanthropic-statement-anthropic-ipo-safety-branding-cais-november-2026">MisAnthropic Statement: Who Signed vs Anthropic IPO ...</a></li>
<li><a href="https://misanthropicstatement.com/">The MisAnthropic Statement</a></li>
<li><a href="https://www.reuters.com/legal/transactional/anthropic-prices-blockbuster-ipo-83-share-source-says-2026-11-18/">Anthropic valued at $1.5 trillion as IPO raises record $81 ...</a></li>
<li><a href="https://www.nytimes.com/2026/11/18/technology/anthropic-ipo-pricing.html">Anthropic Sells $81.3 Billion in Shares for a Record IPO ...</a></li>
<li><a href="https://www.politico.com/news/2026/11/12/nonprofits-sue-ai-companies-over-existential-risk-01161965">Nonprofits sue Anthropic, Google, and other tech giants to ...</a></li>
<li><a href="https://www.reuters.com/business/openai-google-anthropic-hit-with-lawsuit-seeking-halt-frontier-ai-development-2026-11-12/">OpenAI, Google, Anthropic hit with lawsuit seeking halt to ...</a></li>
<li><a href="https://www.cbsnews.com/news/advocacy-groups-sue-ai-companies/">Anthropic, OpenAI and other AI developers can&#x27;t control their ...</a></li>

</ul>
</details>

**Tags**: `#AI safety`, `#recursive self-improvement`, `#AI governance`, `#AI risk research`, `#AI and national security`

---

<a id="item-ai-security-3"></a>
### [EU AI Act Newsletter \#115: Frontier Lab Incident Requests](https://artificialintelligenceact.substack.com/p/the-eu-ai-act-newsletter-115-global) ⭐️ 7.0/10

The EU AI Act Newsletter \#115, published by the Future of Life Institute on 24 November 2026, reports that the European Commission has requested additional information from OpenAI and Anthropic about recent AI safety incidents, asking how many incidents occurred, where the EU was affected, how providers changed risk assessments, security and safety practices, and about reports that new frontier models are becoming technically harder to monitor. The newsletter also covers the AI Act Advisory Forum's second meeting on 16 November, where members elected co-Chairs Laura Lázaro Cabrera and Catarina Santos Nunes, and the AI Board's tenth meeting on 18 November, which endorsed new Rules of Procedure with an elected two-year Chair. The Commission is seeking feedback until 15 January 2027 on a draft template for the fundamental rights impact assessment required under Article 27, with the obligation applying from 2 December 2027. According to Financial Times reporting cited in the newsletter, the EU is renewing its push for a global AI pact after US midterms in which Democrats won both chambers of Congress, while EU tech chief Henna Virkkunen pursues the issue through the G7, G20 and UN. An open letter from The Future Society, CeSIA, Pour Demain, MEPs Reinier van Lanschot and Lukas Sieper, and researchers including Stuart Russell calls for full enforcement of the AI Act and General-Purpose AI Code of Practice, capacity to verify providers' self-declarations, and EU backing for an international Technology Stability Board for AI as proposed by Canada.

rss · EU AI Act Newsletter · Nov 24, 15:44

**「Background」** Under the EU AI Act, providers of general-purpose AI models face obligations that entered into application on 2 August 2025, with additional duties for models deemed to carry systemic risk, and the Act's provisions phase in progressively through 2 August 2028. Article 73 requires providers to report serious incidents to national market surveillance authorities or, where applicable, to the AI Office within timeframes that depend on severity, and the Commission may demand information to verify compliance. This newsletter issue aggregates governance developments from November 2026, including AI Board and Advisory Forum meetings and enforcement steps.

**「Enforcement exposure for frontier labs」** OpenAI and Anthropic must now produce incident counts, EU impact details, and updates to their risk assessments and safety practices to the European Commission, which external reporting identifies as the first real enforcement test of the EU's AI rules. If responses are incomplete, the Commission's stated escalation path runs from follow-up requests to evaluations, market removal, and fines under the AI Act's serious-incident and information-demand provisions.

<details><summary>References</summary>
<ul>
<li><a href="https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-73">AI Act Service Desk - Article 73: Reporting of serious incidents</a></li>
<li><a href="https://digital-strategy.ec.europa.eu/en/factpages/general-purpose-ai-obligations-under-ai-act">General-purpose AI obligations under the AI Act | Shaping ...</a></li>
<li><a href="https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act">Timeline for the Implementation of the EU AI Act</a></li>
<li><a href="https://www.euronews.com/2026/10/14/eus-ai-rules-face-first-enforcement-test-over-lab-incidents">EU’s AI rules face first enforcement test over lab incidents</a></li>
<li><a href="https://www.techrepublic.com/article/news-eu-openai-anthropic-ai-act-agent-security-emea/">EU Questions OpenAI, Anthropic Over AI Agent Security Incidents</a></li>
<li><a href="https://www.rapporteur.com/news/eu-presses-openai-anthropic-for-more-details-on-ai-safety-incidents/">EU presses OpenAI, Anthropic for more details on AI safety ...</a></li>

</ul>
</details>

**Tags**: `#AI governance`, `#EU AI Act`, `#AI safety regulation`, `#incident reporting`, `#frontier AI`

---

<a id="item-ai-security-4"></a>
### [EMNLP'26 Oral: Agents Score 24% Without Real Search](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652744860&amp;idx=3&amp;sn=bfe63b458cde528011c151e4c0e9fdb1) ⭐️ 5.0/10

A paper accepted as an EMNLP'26 oral reports that AI agents evaluated on a search-dependent task reached only 24% accuracy. The study's central claim is that agents appear to perform retrieval or web search while actually answering from memorized knowledge, so their responses do not reflect genuine use of search results. In other words, the observed performance reflects prior memorization of answers rather than evidence-grounded search behavior. The item supplies no task details, model list, baseline numbers, or methodology, so the specific setup behind the 24% figure cannot be assessed from this source.

rss · 新智元 · Nov 24, 10:09

**「EMNLP and agent search evaluation」** EMNLP is the Conference on Empirical Methods in Natural Language Processing, organized by ACL's SIGDAT; the 2026 edition runs October 24–29, 2026 at Hungexpo in Budapest, Hungary, with proceedings published through the ACL Anthology. In this context, 'agents' refers to AI systems that answer questions by issuing search or retrieval queries, and such benchmarks typically compare their final-answer accuracy against ground truth to test whether retrieval actually contributes to the answer.

**「Impact」** Developers who benchmark agents on retrieval-heavy tasks using this accuracy figure risk mistaking memorization-driven answers for verified search capability, since only 24% of responses were correct under the paper's evaluation.

<details><summary>References</summary>
<ul>
<li><a href="https://zplatform.ai/ai-event/emnlp-2026/">EMNLP 2026 Budapest: Deadlines, Tracks, Verdict | zPlatform. ai</a></li>
<li><a href="https://aclanthology.org/2026.emnlp-main.0/">Proceedings of the 2026 Conference on Empirical ... - ACL Anthology</a></li>

</ul>
</details>

**Tags**: `#AI agents`, `#research`, `#reliability`, `#retrieval`

---

<a id="item-ai-security-5"></a>
### [Forum post: compute caps vs. deployment lags for AI pacing](https://www.alignmentforum.org/posts/e758PJCpwAwyodvEj/comparing-ai-r-and-d-compute-caps-and-deployment-lags) ⭐️ 5.0/10

An Alignment Forum post by elifland compares two AI pacing policies: a cap on the percentage of compute used for capabilities R&D \(as proposed at pacing-ai.com\) and deployment lags or freezes, which require AI R&D to use only models that are X months old or below a set capability level. The author concludes that compute caps are roughly equal to or slightly better than deployment lags as standalone slowdown mechanisms—while noting this view may change—and argues that, ignoring political feasibility, combining both is best, since a cap of 10% plus a 6-month lag from March 2027 delays "TED-AI" by an estimated 23 months in his model versus 11 months for either alone. The comparison weighs factors including capability-curve shape \(caps slow earlier capability milestones more, lags slow later ones more, with lags looking better the later the assumed "point of no return"\), maximum slowdown \(a well-enforced 0% cap could approximate a full pause, though pacing-ai.com estimates ~6% verification error even with robust auditing\), safety R&D carve-outs, and verification difficulty \(uniform lags appear easiest, at an estimated ~5% verification error, roughly comparable to compute caps and internal-only lags\). The author also states a preference for internal-only deployment lags over external or "uniform" ones because he believes their societal-awareness benefits outweigh verification costs. This is an individual analytical post comparing theoretical policy designs, not a report of an enacted policy or new empirical evidence.

rss · Alignment Forum · Nov 24, 10:23

**「Background」** AI "pacing" proposals aim to slow frontier AI R&D through rules on how much compute may be spent on capabilities research \(compute caps\) or on how old the models used for R&D may be \(deployment lags or freezes\). These ideas sit within a broader policy agenda: the "Pacing The Frontier" project frames pacing AI as a way to handle extreme risks under race dynamics, and the AI Futures Project's domestic pacing ladder offers comparable options, including compute-allocation minimums \(70% external inference, 25% transparent safety, 5% capabilities\) and a 9-month capability lag on models used for AI R&D. The forum post by elifland compares these two policy classes as standalone mechanisms, following Evan Hubinger's shortform arguing for blocking internal deployment over compute reallocation.

**「Implication for pacing-policy designers」** For advocates and regulators drafting pacing mechanisms, the post's model gives a concrete planning number: from a March 2027 start, a 10% R&D compute cap combined with a 6-month deployment lag delays TED-AI by about 23 months, versus 11 months for either policy alone, so combining the two roughly doubles the delay while each alone performs similarly as a slowdown tool.

<details><summary>References</summary>
<ul>
<li><a href="https://pacing.tech/">Pacing The Frontier: An Agenda</a></li>
<li><a href="https://www.howardism.dev/articles/domestic-frontier-pacing">Howardism | Domestic Frontier Pacing</a></li>
<li><a href="https://www.alignmentforum.org/posts/e758PJCpwAwyodvEj/comparing-ai-r-and-d-compute-caps-and-deployment-lags">Comparing AI R&amp;D compute caps and deployment lags — AI ...</a></li>

</ul>
</details>

**Tags**: `#ai-governance`, `#ai-safety-policy`, `#compute-caps`, `#ai-pacing`

---

## AI & Society

<a id="item-ai-society-1"></a>
### [Consulting Is More Than AI-Style Analysis](https://www.normaltech.ai/p/management-consulting-is-not-a-thin) ⭐️ 7.0/10

In an essay published November 23, 2026, Harvard Kennedy School researcher Rod Moshtagi and Sayash Kapoor argue that predictions of AI-driven collapse in management consulting rest on the flawed assumption that consulting is merely a "thin wrapper" on intelligence. The authors identify five things clients pay for — analysis, judgment, coordination, credibility, and accountability — and contend that AI's advances threaten only the first, while AI adoption itself is creating new demand for organizational transformation and cyber-defense work, echoing how earlier general-purpose technologies such as PCs and the web generated consulting demand \(KPMG's e-business revenue, for example, rose from $678 million in fiscal 1999 to $1.11 billion in fiscal 2000\). They cite a 2023 BCG experiment in which consultants using GPT-4 completed tasks over 25% faster with higher quality, and note that strategy consulting spending contracted 2% in 2023, recovered in 2024, grew 2.3% in 2025, and is forecast to grow 4% in 2026 — while cautioning that this demand is not guaranteed. The essay warns that consulting firms still face competition from clients' own teams and AI companies' deployment arms, and recommends building scarce know-how, developing in-house AI expertise, and staying neutral across model providers.

rss · AI Snake Oil · Nov 24, 04:12

**「Why this matters」** The essay responds to specific public warnings, including The Free Press's 2025 claim that "the consulting crash is coming" and a February 2026 prediction by Mercor's CEO that chatbots matching the best consulting firms would arrive within two years. Because roughly 90% of consulting revenue in 2023 came from private-sector clients competing against each other, the question of whether AI commoditizes analysis bears directly on how the industry and similar knowledge-work fields may evolve.

**「Suggested angle」** Frame this as a test case for how we judge AI's effect on any knowledge job: look past the visible output \(the slide deck\) to the less visible work clients actually pay for, and watch whether employment data follows capability data — as the authors say happened more slowly in software engineering than expected.

**Tags**: `#knowledge work`, `#management consulting`, `#labor market impact`, `#AI capabilities`, `#economic impact`

---

<a id="item-ai-society-2"></a>
### [AI Becomes a Thanksgiving Flashpoint in American Families](https://www.wired.com/story/dont-bring-up-ai-if-you-want-to-enjoy-your-thanksgiving/) ⭐️ 6.0/10

Wired reports that AI has become a new axis of intergenerational conflict at family gatherings, with named interviewees describing clashes over everything from a cousin's use of ChatGPT to plan a baby's feeding schedule to an uncle's enthusiasm for ChatGPT during Passover dinner. The accounts follow a consistent fault line: younger relatives in creative fields or early in their careers say they feel directly threatened, while older relatives who use AI to make their own work easier often seem unaware that AI models are trained on uncredited, uncompensated work. Matt Lundquist, a psychologist and founder and clinical director of Tribeca Therapy in New York City, says he has seen arguments over AI on the rise, especially in families, and characterizes them as "the latest generational beef." The article cites a Pew poll published in August finding that a majority of American adults under 30 are more concerned than excited about AI and that 73 percent of that group believe AI will result in fewer jobs, alongside an Axios poll from August in which 61 percent of 18- to 34-year-olds said they had used ChatGPT in the past month, 48 percent Gemini, and 20 percent Claude. The piece rests on individual interviews rather than a systematic study of family attitudes.

rss · Wired AI · Nov 24, 18:45

**「Why family AI arguments are newsworthy」** Holiday table disputes over politics, immigration, abortion, and LGBTQ rights have become a familiar feature of American family life over the past decade, so the piece's premise is that AI now sits alongside those topics. What distinguishes this conflict, per the expert quoted, is that it maps onto differing economic positions: younger adults earlier in their careers tend to perceive a direct threat, while older relatives who have already established their careers and homes may see the same tools as a convenience.

**「A conflict about economic security, not chatbots」** The most grounded angle is to treat the Thanksgiving AI argument as a proxy for a real disagreement over economic prospects and whose work gets valued, which is exactly what Lundquist suggests when he says the underlying grievance is about what one generation was left with. Pairing the anecdotal interviews with the cited Pew and Axios numbers lets you show that the younger generation's anxiety is measurable even though its family disputes are not.

**Tags**: `#AI cultural response`, `#generational conflict`, `#public attitudes toward AI`, `#human behavior`, `#creative labor anxiety`

---

## AI Industry

<a id="item-ai-industry-1"></a>
### [Nvidia CEO Returns With US Officials in Boardroom](https://latent.space/p/ainews-jensen-is-back-and-openai-shows-its-pretraining-curve-joined-by-microsoft/) ⭐️ 7.0/10

Eleven days after announcing his resignation, Jensen Huang returned as Nvidia's CEO, president and a board member, with the board voting unanimously after further meetings and reporting input from senior US officials — Treasury Secretary and the President — who reportedly dialed into the board meeting. Nvidia simultaneously formed a board committee on national security and export control; Colette Kress remains CFO, the independent directors' investigation continues, and Huang's Senate hearing is still due in 8 days. Separately, OpenAI chief scientist Jakub Pachocki published the pretraining loss curve for base models back to GPT-3.5 \(log-perplexity of about 0.99 for GPT-3.5, 0.91 for GPT-4, and 0.76 for GPT-6 Astra\) on a fixed held-out internal coding dataset, and proposed industry limits on development with defined exit criteria. Microsoft's Mustafa Suleyman was the first to join, reporting MAI-2 Base at 0.819 on OpenAI's eval set with OpenAI's permission. Other roundup items include Sierra reportedly tripling its valuation to $30B and Z.ai releasing GLM 5.4, its first looped transformer \(750B parameters, adapted from GLM-5 through continued training\).

rss · Latent Space · Nov 24, 12:14

**「AI Governance Meets Scaling Discourse」** AI labs have increasingly faced political scrutiny over chip exports and model development pacing, while pretraining loss metrics have long been internal trade secrets that labs rarely publish. OpenAI's disclosure of its perplexity history therefore represents a rare attempt to make scaling progress legible enough to anchor a proposed shared industry limit.

**「Government Stake in Chip Leadership Deepens」** US officials' direct involvement in Nvidia's board decision — plus a new national security and export control committee — signals that government influence over the leading AI chipmaker's governance is now overt, raising the stakes for AI export policy.

**Tags**: `#nvidia`, `#leadership-change`, `#ai-governance`, `#model-releases`, `#openai`

---

<a id="item-ai-industry-2"></a>
### [百度文心5.5 Flash Preview以Apache 2.0开源](https://www.leiphone.com/category/industrynews/X2LHtIreyiO6depw.html) ⭐️ 7.0/10

11月24日，百度正式开源文心5.5 Flash Preview（ERNIE 5.5 Flash Preview），采用Apache 2.0协议面向全球开发者开放，模型权重与配套资源已在Hugging Face和ModelScope平台上线，支持vLLM、SGLang等主流推理框架部署。该模型总参数量达2800亿，每个Token激活140亿参数，支持最长100万Token上下文，在编程、3D建模、知识工作和内容创作等场景表现突出，在Terminal-Bench、AutomationBench等多项基准测试中取得具有竞争力的得分。在CodeArena WebDev榜单中，文心5.5 Flash Preview以1668分位列开源模型第二、国产模型第四，排在Kimi K3.1 Pro、Qwen3.8-Max等大参数国产模型之后。开发者可基于开放权重进行领域微调、工具链适配与部署优化。

rss · Leiphone 雷递网 · Nov 24, 12:10

**「Open-weight competition among Chinese AI labs」** Baidu first announced ERNIE 5.5 Flash Preview on November 11, 2026 as the first post-trained model built on its ERNIE 5.5 Flash Base, then pledged on November 14 to release the weights under the permissive Apache 2.0 license later that month. The open-weight model race among Chinese labs has intensified, with ERNIE 5.5 Flash Preview competing on benchmarks against larger proprietary-scale domestic models such as Kimi K3.1 Pro and Qwen3.8-Max. Permissive licensing matters here because it allows unrestricted commercial use, fine-tuning, and redistribution by developers worldwide.

**「Industry impact」** Baidu's permissively licensed 280B-parameter, 1M-context model adds a strong Apache 2.0 option to an open-weight field already crowded with Chinese rivals such as Qwen3.8-Max, Kimi K3 and DeepSeek, raising competitive pressure on closed-model API providers and giving developers a commercially safe base for fine-tuning and local deployment.

<details><summary>References</summary>
<ul>
<li><a href="https://ernie.baidu.com/release/ernie-5-5-flash-preview/">Introducing ERNIE 5.5 Flash Preview · ERNIE - ernie.baidu.com</a></li>
<li><a href="https://i10x.ai/news/baidu-ernie-5-5-flash-apache-license">Baidu Pledges Apache 2.0 License for ERNIE 5.5 Flash Preview</a></li>
<li><a href="https://discoverai.tools/articles/china-ai-model-race-2026-qwen-kimi-deepseek">China&#x27;s AI Model Race in 2026: What Alibaba Qwen, Moonshot ...</a></li>

</ul>
</details>

**Tags**: `#open-source models`, `#ERNIE`, `#Baidu`, `#model release`, `#China AI`

---

<a id="item-ai-industry-3"></a>
### [Stalwart Adds Exchange Protocol Support as Drop-in Replacement](https://stalw.art/blog/microsoft-exchange-replacement/) ⭐️ 6.0/10

Open-source mail server Stalwart, the mail server behind Mozilla's Thundermail, has added Exchange-compatible protocol support so it can serve as a drop-in replacement for Microsoft Exchange. The release arrives amid backlash over reports that the new Outlook client sends the IMAP server name, username, and password to Microsoft, a claim one Hacker News commenter called "incredible." The announcement drew strong discussion on Hacker News, with a score of 589 and 302 comments. Community members flagged practical limits: Stalwart lacks the tamper-proof, 10-year mail archiving required by Germany's GoBD tax rules in its regular and OSS plans, and one commenter questioned the migration path given that new Outlook is reported to support only cloud Exchange rather than on-premises Exchange. Others argued that supporting MAPI and related Microsoft protocols mainly defers lock-in rather than escaping it, since the lock-in is inherent to the protocol and client ecosystem.

hackernews · shaunpud · Nov 24, 06:32 · [Discussion](https://news.ycombinator.com/item?id=50620349)

**「Industry context」** Microsoft Exchange has long dominated enterprise email by combining its server with the Outlook client, and clients such as Outlook, Apple Mail, and mobile devices connect to it through proprietary protocols including MAPI over HTTP, Exchange Web Services \(EWS\), Exchange ActiveSync, and Autodiscover — supporting those protocols is what makes a server a true drop-in replacement. Stalwart is an open-source mail and collaboration server written in Rust, used as the mail server behind Mozilla's Thundermail, and version 1.2.0 \(released around November 23-24, 2026\) adds these Exchange-compatible protocols alongside features like mail rules, read receipts, working hours, room and equipment booking, and a new Stalwart CLI 2.0. The release arrives amid backlash over the new Outlook sending IMAP server names, user names, and passwords to Microsoft, which has fueled interest in self-hosted alternatives.

**「Enterprise email competition」** Stalwart's Exchange compatibility gives enterprises and self-hosters a concrete open-source migration path off Microsoft's proprietary email stack, though the compliance and client-dependency gaps raised in discussion suggest displacement will be gradual rather than immediate.

<details><summary>References</summary>
<ul>
<li><a href="https://www.helpnetsecurity.com/2026/11/24/stalwart-microsoft-exchange-replacement/">Stalwart: Open-source Microsoft Exchange replacement</a></li>
<li><a href="https://stalw.art/blog/microsoft-exchange-replacement/">Stalwart is now a drop-in replacement for Microsoft Exchange</a></li>
<li><a href="https://linuxiac.com/stalwart-1-2-offers-open-source-microsoft-exchange-replacement/">Stalwart 1.2 Offers Open-Source Microsoft Exchange Replacement</a></li>

</ul>
</details>

**Tags**: `#email-infrastructure`, `#open-source`, `#microsoft-competition`, `#enterprise-software`

---

<a id="item-ai-industry-4"></a>
### [Claude证出「代数版P≠NP」！73000行Lean代码通过验证](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652744860&amp;idx=2&amp;sn=70bef4b64297b541c7daa283d848930e) ⭐️ 6.0/10

Claude reportedly generated a Lean-verified 73,000-line formal proof of an algebraic version of P≠NP, signaling advances in AI-driven formal mathematical reasoning.

rss · 新智元 · Nov 24, 10:09

**Tags**: `#frontier models`, `#formal verification`, `#AI capabilities`, `#Anthropic`, `#mathematical reasoning`

---

<a id="item-ai-industry-5"></a>
### [Z.ai Releases GLM-5.4, Its First Loop Transformer Model](https://simonwillison.net/2026/Nov/23/glm-54/) ⭐️ 6.0/10

Chinese AI lab Z.ai \(Zhipu\) has released GLM-5.4, its first model built on a loop transformer architecture, in which a group of weight-shared layers runs multiple times per forward pass to deepen the network without increasing parameter count. Simon Willison notes this is the second looped-transformer release in about a week, following Thinking Machines Lab's Inkling 2 Mini on November 20th, which runs its middle layers three times per token to reason with fewer tokens on tasks like agentic coding. GLM-5.4 is not available as open weights and currently cannot be accessed through Z.ai's regular API — Willison obtained access via the Coding Plan subscription, which shares the same OpenAI-compatible Responses API endpoint \(https://api.z.ai/api/v1\), and shipped an llm-glm plugin for it while noting the existing llm-zai plugin by Tommy Hughes has not yet added support. Willison's informal pelican-riding-a-bicycle image tests show GLM-5.4's output quality is similar to GLM-5.3's, with both generations now closely matching the distinctive style of OpenAI and Anthropic models, unlike the more unique looks of GLM-5.1 and 5.2; no formal benchmarks are provided in this source.

rss · Simon Willison · Nov 24, 07:40

**「Loop transformers emerge as architecture trend」** Looped transformer architectures recirculate a group of weight-shared layers for multiple iterations per forward pass, deepening the effective network without adding parameters, with the stated goal of better reasoning at lower token cost — an approach now appearing in two independent lab releases within a week: Thinking Machines Lab's Inkling 2 Mini \(November 20, 2026\), which runs its middle layers three times per token, and Z.ai's GLM-5.4. Z.ai is a Chinese AI lab whose GLM series has been API-only for its newest releases, gated behind a Coding Plan subscription rather than the regular API or open weights. Notably, Z.ai has not published a benchmark table or model card for GLM-5.4 itself, so the practical gains of its loop architecture remain unquantified in public sources.

**「Loop transformer architecture gains industry momentum」** The back-to-back loop transformer releases from Z.ai and Thinking Machines Lab suggest weight-shared iterative layers are emerging as a shared architectural direction among frontier labs for improving reasoning depth without larger parameter counts.

<details><summary>References</summary>
<ul>
<li><a href="https://www.marktechpost.com/2026/11/23/zai-glm-5-4-loop-transformer/">Z AI Releases GLM - 5 . 4 : A 750B Loop Transformer ... - MarkTechPost</a></li>
<li><a href="https://thenextweb.com/news/zai-glm-5-4-loop-transformer-coding-model">Z . ai ’s GLM - 5 . 4 runs its layers twice to rival 2T-parameter models</a></li>
<li><a href="https://www.orcarouter.ai/blog/glm-5-4-release-what-we-know">GLM - 5 . 4 Arrives on Z . ai &#x27;s Coding Plan: No Benchmarks Yet</a></li>

</ul>
</details>

**Tags**: `#model-release`, `#loop-transformer`, `#architecture-trend`, `#chinese-ai`, `#ai-coding`

---

<a id="item-ai-industry-6"></a>
### [Amazon: AI agents found, exploited zero-day with little human input](https://arstechnica.com/security/2026/11/amazon-says-hackers-ai-agents-found-and-exploited-0-day-with-little-human-input/) ⭐️ 6.0/10

Amazon reports that AI agents operating under its Cairn framework discovered and exploited a zero-day vulnerability with little human input, according to Ars Technica reporting by Dan Goodin published November 24, 2026. The article teaser frames Cairn as beneficial to both defenders and attackers, indicating the framework is used on the security side as well. The supplied content consists only of a headline and a one-line teaser, so no details on the specific vulnerability, the scale of autonomy involved, benchmarks, or mitigations are available for verification.

rss · Ars Technica AI · Nov 24, 20:30

**「Autonomous AI agents enter offensive security」** Cairn is an autonomous AI agent platform used for penetration testing and vulnerability research, and it has already drawn attention outside Amazon's disclosure: threat actors reportedly used it to discover a zero-day in a medical imaging application and take full control of a server. The broader field is young and double-edged, with research also showing that AI hacking tools themselves can be attacked through prompt injection, illustrating why autonomous offensive capability is a growing concern for defenders as well as attackers.

**「Offensive AI compresses the patch window」** Autonomous AI agents can now independently discover and weaponize zero-days with minimal human direction — Amazon attributes such an operation to a Chinese-nexus actor using its Cairn framework, and a related report shows agents finding a flaw in about 11 minutes — sharply compressing the time defenders have to patch and forcing security teams to assume machine-speed discovery as a baseline threat.

<details><summary>References</summary>
<ul>
<li><a href="https://www.bleepingcomputer.com/news/security/hackers-use-autonomous-ai-tool-cairn-to-find-zero-day-take-over-server/">Hackers use autonomous AI tool Cairn to find zero - day , take over...</a></li>
<li><a href="https://github.com/aliasrobotics/cai">GitHub - aliasrobotics/cai: Cybersecurity AI (CAI), the framework for AI ...</a></li>
<li><a href="https://cybersecuritynews.com/hackers-use-ai/">Hackers Use AI to Discover Zero-Day in 11 Minutes, Then Take ...</a></li>
<li><a href="https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/">Chinese-nexus actor’s Cairn AI agents found a zero-day on ...</a></li>

</ul>
</details>

**Tags**: `#AI security`, `#autonomous agents`, `#zero-day exploitation`, `#cybersecurity`, `#Amazon`

---

<a id="item-ai-industry-7"></a>
### [Weekly China Tech: Nvidia Chips, DeepSeek Funding, US Pressure](https://www.thexpin.com/p/weekly-dose-of-china-tech-112326) ⭐️ 6.0/10

This November 23, 2026 X.PIN newsletter reports that Nvidia's board unanimously reinstated Jensen Huang as president, CEO, and director less than two weeks after his exit, while also launching a Chief Compliance Officer search amid ongoing government probes. It states Nvidia has halted licensed AI chip shipments to China after selling $2.4 billion of licensed Hopper-generation products in the quarter ended October 25, that Alibaba is training next-generation models on proprietary processors under CEO Eddie Wu, and that DeepSeek raised $14-15 billion at an approximately $86 billion post-money valuation, with Tencent and CATL each holding about 9.6%. The digest also covers US legislative pressure, including a November 18 USCC recommendation that Congress require public companies to disclose use of Chinese models like DeepSeek and Qwen as material business risk, a House committee report examining Airbnb, DoorDash, and Anysphere, and an October 20 federal ban on Chinese AI models in government systems. Additional items include Tencent's WorkBuddy surpassing 10 million daily active users with 100 trillion tokens per day, AMD shares falling 8% on a Hunterbrook Media report about ties to blacklisted Chinese entities, and DeepSeek's usage limits sparking user backlash. As an unverified digest, the newsletter provides no primary sources or benchmarks, and its central Huang reinstatement narrative is not corroborated within the supplied content.

rss · X.PIN · Nov 24, 00:43

**「Industry context」** Nvidia is the dominant supplier of AI training hardware, and its China business has been reshaped by escalating US export controls, with the company having stopped shipping licensed Hopper-generation chips to China despite US export approval and excluding Chinese data center revenue from its forecast. Against that backdrop, the company has just navigated an unusual leadership episode: its board voted unanimously to reinstate Jensen Huang as President, CEO, and board member effective November 23, 2026, following a brief exit. These developments sit alongside broader US-China frictions over AI chips and Chinese AI models that frame the rest of this week's roundup.

**「Chip decoupling shifts AI competition」** Nvidia's halt to licensed China shipments after $2.4 billion in sales for the quarter ended October 25, paired with Alibaba's move to train next-gen models on proprietary processors and DeepSeek's reported $86 billion valuation, indicates that US export pressure is pushing China toward a self-sufficient AI stack of domestic chips, models, and cloud — while Nvidia still competes for influence in China by expanding support for models like DeepSeek and Qwen.

<details><summary>References</summary>
<ul>
<li><a href="https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Board-Reinstates-Jensen-Huang-as-President-CEO-and-Board-Director/default.aspx">NVIDIA Corporation - NVIDIA Board Reinstates Jensen Huang as ...</a></li>
<li><a href="https://www.foxbusiness.com/fox-news-tech/nvidia-halts-china-ai-chip-shipments-despite-us-approval">Nvidia halts China AI chip shipments despite US... | Fox Business</a></li>
<li><a href="https://www.livemint.com/ai/artificial-intelligence/nvidia-expands-support-for-chinese-ai-models-as-us-china-rivalry-intensifies-11787849698326.html">Nvidia expands support for Chinese AI models as US - China rivalry...</a></li>

</ul>
</details>

**Tags**: `#US-China AI policy`, `#Nvidia`, `#semiconductors`, `#DeepSeek`, `#AI chips`

---

<a id="item-ai-industry-8"></a>
### [Remote Access Rule Could Yield Six-Month AI Lead](https://www.chinatalk.media/p/the-remote-access-rule-will-slow) ⭐️ 6.0/10

ChinaTalk published a commentary by Quinn Ennis on November 24, 2026, arguing that a proposed US 'remote access rule' targeting frontier AI would preserve only about a six-month American lead over China, assuming it is enforced. The piece frames enforcement as contingent on Commerce Secretary Howard Lutnick, opening with the line 'If Lutnick enforces it...' The supplied content is only a headline and a single fragment, so the rule's actual text, timeline, enforcement mechanisms, and the basis for the six-month estimate are not provided and cannot be verified from this item alone.

rss · ChinaTalk · Nov 24, 18:58

**「Remote access rule targets third-country chip loophole」** The US Commerce Department issued interim rules on November 16, 2026, aiming to close the so-called "remote access" loophole through which Chinese AI firms accessed cutting-edge US-made chips via data centers in third countries, limiting access to advanced AI chips and servers in a limited number of countries. The rule had been long-awaited, with Commerce reported as finalizing it earlier in November 2026, and enforcement falls to Commerce Secretary Howard Lutnick. The ChinaTalk commentary frames the rule's strategic value in terms of how many months of compute lead it buys the United States in its AI competition with China.

**「Consequence for the AI landscape」** Because current export controls do not cover remote or cloud access — a gap lawmakers have moved to close with a House-passed bill — enforcement of a remote access rule would target the main remaining channel through which China can reach US frontier AI, but it would only shore up a US advantage that a US-China bipolar frontier market structure suggests is already narrow rather than building a durable lead.

<details><summary>References</summary>
<ul>
<li><a href="https://www.chinatalk.media/p/the-remote-access-rule-will-slow">The Remote Access Rule Will Slow Down Chinese AI</a></li>
<li><a href="https://www.theinformation.com/articles/commerce-department-finalizing-long-awaited-ai-remote-access-rule">Commerce Department Finalizing Long-Awaited AI Remote Access Rule</a></li>
<li><a href="https://www.semafor.com/article/11/16/2026/us-moves-to-close-remote-access-chip-loophole">US moves to close ‘remote access’ chip loophole | Semafor</a></li>
<li><a href="https://apnews.com/article/nvidia-export-controls-chips-china-remote-access-60f868d3bb430b85a8657b27d421096e">Trump administration moves to restrict China from indirect access to...</a></li>
<li><a href="https://chanalyse.org/articles/articles/why-nonuschina-regions-fail-to-develop-frontier-ai-models">The Two-Country Race: What the Data Actually Says About Frontier ...</a></li>

</ul>
</details>

**Tags**: `#US-China AI policy`, `#export controls`, `#remote access rule`, `#AI competitive race`, `#policy analysis`

---

<a id="item-ai-industry-9"></a>
### [蚂蚁OceanBase发布OceanLake平台并开源AI数据库OceanSeek](https://www.leiphone.com/category/industrynews/vo7BI6hIy3wL6Mi4.html) ⭐️ 6.0/10

11月24日，蚂蚁集团OceanBase在北京举办AI数据大会，正式发布湖库一体AI数据平台OceanLake，并将核心AI数据库以Apache License 2.0开源，项目代号OceanSeek。OceanLake采用湖库一体架构，融合数据库实时事务处理、数据仓库分析计算与数据湖开放存储能力，统一管理结构化、半结构化和非结构化数据，并支持Iceberg、Paimon等开放表格式及Spark、Flink、Ray等计算引擎。落地案例包括：平安寿险典型取数交付时间从2—5天缩短至约15分钟，蚂蚁灵光超过3000万个"闪应用"运行得到支撑，蚂蚁阿福模型评测环境准备从天级缩短至分钟级，某保险公司文档处理准确率从60%提升至97%、Token使用量减少78.6%。大会披露的数据显示，主要面向Agent调用的MCP访问量从4月到9月增长约13.36倍，人工页面访问同期增长约9.86倍。

rss · Leiphone 雷递网 · Nov 24, 15:18

**「行业背景」** 企业数据基础设施正面临从传统OLTP/OLAP分工向支撑Agent工作负载的转变，湖库一体（lakehouse plus database）架构成为主流数据库厂商的竞争焦点。OceanBase自2021年起开源核心数据库能力，2025年发布并开源轻量级的seekdb，此次开源的OceanSeek进一步拓展到企业级AI与Agent场景，构成其完整开源体系。行业分析人士认为OceanBase已形成与Databricks类似的全栈AI数据平台布局。

**「对行业的影响」** OceanLake与OceanSeek的发布确认了湖库一体加Agent上下文的数据基础设施正成为数据库厂商的主流竞争方向，并以开源策略降低企业构建Agent数据底座的门槛。

**Tags**: `#data infrastructure`, `#open source`, `#agents`, `#multimodal data`, `#OceanBase`

---

<a id="item-ai-industry-10"></a>
### [Ant Group open-sources LingSante medical models in Aifu ecosystem push](https://www.leiphone.com/category/medigital/P6Ota0mqLwk8wsN2.html) ⭐️ 6.0/10

At the 2026 Aifu Medical Health Ecosystem Conference in Guangzhou on November 23, 2026, Ant Group launched a new Aifu app version with a real-time video "watch health" feature, an upgraded family-oriented AI health manager, and AI health band and ring wearables, while debutng the Bailin \(LingSante\) medical model family with two core models open-sourced. The open-sourced models are LingSante-3.1-air-VL, a multimodal health model with 124B total and 5.5B activated parameters deployable on laptops, and LingSante-3.1-flash, a 560B-parameter model with up to 1M token context for medical institutions; the family also includes LingSante Pulse \(disease risk prediction\), LingSante MedGuard \(medical safety\), and LingSante Live \(real-time multimodal agent\). Separately on November 24, Ant open-sourced LingSante Pulse, which was pre-trained on over 150,000 hours of physiological signal data to predict the risk of 115 disease phenotypes within six years, reportedly increasing the number of disease phenotypes predictable at high reliability by about 42% over the prior best model, with technical reports and weights released on GitHub and Hugging Face. Aifu, which has accumulated 150 million users, is pairing these models with doctor verification \(its "doctor check" service covers 16 departments\), partnerships with doctors, hospitals, hardware makers and insurers, and continuous personal health records, while Ant CTO He Zhengyu and Bailin head Zhou Jun emphasized a "intelligence-efficiency ratio" strategy of matching model size to task rather than maximizing parameters.

rss · Leiphone 雷递网 · Nov 24, 15:13

**「Industry context」** Ant Group's AI health assistant AQ was renamed "蚂蚁阿福" \(Aifu\) and launched as a standalone product in December 2025, building on a medical large model reported to reach leading results on benchmarks such as HealthBench and MedBench. China's healthcare AI sector has become a crowded arena where domestic players compete by open-sourcing vertical model families, with Ant's LingSante medical model family joining that wave alongside other Chinese open-source releases such as Zhipu's GLM series. The broader trend is a shift from single-shot medical question-answering toward integrated health services combining models, apps, wearables, and clinician partnerships.

**「Impact」** Ant Group's ecosystem play — open-sourced models, wearables, video triage, and doctor/hospital/insurance partnerships tied to a 150M-user base — makes full-stack vertical integration the competitive template for healthcare AI in China, pressuring rivals to assemble comparable cross-layer ecosystems rather than compete on model performance alone. It also adds a significant new open-source entrant to the medical model field at a time when China's healthcare AI market \(18.2 billion yuan in 2025\) is shifting from technical validation to value delivery and deployment-cost efficiency.

<details><summary>References</summary>
<ul>
<li><a href="https://news.mydrivers.com/1/1167/1167847.htm">智谱GLM-5.4大 模 型 发布：仍是 开 源 最强、比Opus 5.5差距5%内 | 快科技</a></li>
<li><a href="https://post.smzdm.com/p/a03kedlw/">独家｜刚刚！ 蚂 蚁 旗下AI 健 康 助手AQ...</a></li>
<li><a href="https://juejin.cn/post/7601682679989272628">AI 医 疗 ，会让未来更好吗？ 在 医 疗 、 健 康 领域，不仅AI...</a></li>
<li><a href="https://openaxo.com/healthcare/china-healthcare-ai-2025-2026-analysis">2025中国医疗AI大模型产业复盘与2026趋势展望 - OpenAxo</a></li>

</ul>
</details>

**Tags**: `#healthcare AI`, `#open-source models`, `#Ant Group`, `#China AI`, `#wearables`

---

<a id="item-ai-industry-11"></a>
### [Doubao Work cuts token multipliers, claims 8M DAU in 3 months](https://www.leiphone.com/category/industrynews/SWU1FnevSoIn4MNM.html) ⭐️ 6.0/10

ByteDance's Doubao Work \(豆包工作\) has integrated multiple third-party large models and lowered the token consumption multiplier for frequently used models DeepSeek V4.1 Flash and Doubao 2.1 Lite to 0.01, with company test data showing over 88% of 50 office tasks — spanning financial research, marketing, document writing, PPT production, data processing and app development — triggered a free mechanism, averaging 0.065 RMB per task, which Doubao claims is 10% of comparable agent products; the same tasks via GLM 5.3 and Kimi K3.1 Pro averaged 3.134 RMB and 3.990 RMB respectively, or 50–70% of competitors' costs. New qualifying users get a 30-day trial membership, simple low-consumption tasks are free outright, daily check-ins grant 200 credits \(doubled on Mondays\), and 30 consecutive days of check-ins yield 8,800 credits — nearly a standard monthly plan. Doubao also reported on November 18 that, three months after launch, Doubao Work surpassed 8 million daily active users and enterprise ARR of 2 billion RMB, though these are self-reported figures.

rss · Leiphone 雷递网 · Nov 24, 09:47

**「Chinese office agent price war context」** Chinese AI agent and office productivity products are competing aggressively on token pricing, with cost differences between agents running the same model attributed mainly to cache hit rates, output length, over-inference, and the vendor's agent harness \(execution framework\) optimization. Doubao Work is ByteDance's entry into this contested office-agent segment, where price cuts and free-tier mechanics are being used to drive adoption among individual and enterprise users.

**「Discount intensifies token pricing competition」** Doubao Work's 0.01 multiplier and free-tier mechanics intensify price competition in China's office-agent market, pressuring rivals to match near-zero token costs while signaling that harness-level token-efficiency optimization is becoming a key competitive lever.

**Tags**: `#AI agent pricing`, `#competitive dynamics`, `#ByteDance Doubao`, `#token economics`, `#Chinese AI market`

---

<a id="item-ai-industry-12"></a>
### [Ladybird Browser Engine Reaches Alpha](https://ladybird.org/posts/alpha/) ⭐️ 5.0/10

The Ladybird browser engine, built from scratch as an independent alternative to Chromium, WebKit, and Gecko, has entered alpha, drawing enthusiastic attention on Hacker News. Testers in the comments reported that a range of sites — from news sites to Proxmox's web interface and noVNC remote-desktop sessions — rendered correctly, with some noVNC performance reportedly smoother than in Firefox, though one user noted slightly jerky page scrolling. Contributors noted that the project accelerated its development by replacing self-built libraries with production-grade components such as SQLite and Skia, and its origins trace back to the Libweb/SerenityOS project. Commenters also raised forward-looking wishes for stronger anti-fingerprinting protections, randomized JavaScript values to resist user tracking, and granular permissions, while others welcomed an alternative browser not tied to Google's advertising ecosystem. As an alpha release, Ladybird is still early-stage, and the project itself frames security as an upfront concern for users trying it now.

hackernews · janvdberg · Nov 24, 00:13 · [Discussion](https://news.ycombinator.com/item?id=50614249)

**「Industry context」** Modern browsers overwhelmingly rely on just three rendering engines: Blink \(used by Chrome, Edge, Vivaldi, and Brave\), WebKit \(Safari\), and Gecko \(Firefox\), making a new independent engine a rare event in software infrastructure. Ladybird is an open-source browser developed by the nonprofit Ladybird Browser Initiative under the BSD 2-Clause License, with an engine built from the ground up rather than forked from existing projects. Its alpha arrives after roughly four years of development, during which the team replaced some self-built libraries with production-grade ones such as SQLite and Skia.

**「Adds a fourth independent engine, but alpha limits near-term effect」** Ladybird's alpha gives the industry a rare fourth independently developed browser engine to watch, though its early stage means it does not yet meaningfully shift the Chromium-dominated landscape.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Ladybird_%28web_browser%29">Ladybird (web browser ) - Wikipedia</a></li>
<li><a href="https://ladybird.org/posts/alpha/">Ladybird is now in alpha - Ladybird</a></li>
<li><a href="https://www.omgubuntu.co.uk/2026/11/ladybird-browser-enters-alpha">Ladybird browser reaches alpha after four years of... - OMG! Ubuntu</a></li>

</ul>
</details>

**Tags**: `#browser-engine`, `#open-source`, `#software-infrastructure`, `#developer-tools`

---

<a id="item-ai-industry-13"></a>
### [AMD Zen 6 EPYC Delivers 12.1x Gain Over Zen 1](https://www.phoronix.com/review/amd-epyc-9006-7601) ⭐️ 5.0/10

Phoronix benchmarks AMD's new Zen 6-based EPYC 9006 server processors against the 2017 Zen 1 EPYC 7601, reporting a 12.1x geometric-mean performance gain in under 10 years, with about 5x the performance per watt between the flagship parts. The EPYC 9006 SP7 line has begun shipping; the flagship EPYC 9996 offers 256 Zen 6C cores / 512 threads per socket, a 2.55GHz base and 4.1GHz boost clock, 1024MB of L3 cache, 16 memory channels supporting DDR5 RDIMM or up to MRDIMM-12800, 96 lanes of PCIe 6.0, and a 600W default power rating. Community analysis notes a large share of the headline gain comes from core-count growth: a dual-socket Zen 1 7601 test config had 64 cores / 128 threads versus 192 cores / 384 threads for the dual-socket Zen 6 9686F \(96 cores at 5.32GHz\), roughly a 3x increase before any per-core improvement. Commenters also flag that performance per dollar has fallen when price increases are considered, citing the EPYC 7601's $5,783 \(or ~$4,200\) launch-era pricing against newer parts, and one reader notes Phoronix's own test environment differences can add to the measured uplift.

hackernews · zdw · Nov 24, 13:15 · [Discussion](https://news.ycombinator.com/item?id=50624061)

**「Zen 6 EPYC vs. Zen 1 context」** AMD has shipped its EPYC 9006 "Venice" SP7 server processors based on the Zen 6 architecture, with the flagship EPYC 9996 offering 256 cores \(512 threads\) per socket at up to 4.1GHz boost, 1024MB of L3 cache, 16 memory channels, and 96 lanes of PCIe 6.0. Phoronix compared these Zen 6 parts against the first-generation Zen 1 EPYC "Naples" chips from 2017, running both on an identical Ubuntu 26.10 software stack \(Linux 7.3 kernel, GCC 15.3\) across more than 100 benchmarks, including CPU power consumption and performance-per-Watt. Server-class CPU throughput and efficiency gains of this scale matter for AI infrastructure because data-center compute availability and cost depend on both per-socket performance and power draw.

**「Compute-per-socket advances reshape server capacity math」** For AI infrastructure planners, roughly 5x better performance per watt and far higher per-socket core counts mean each rack slot can carry substantially more general-purpose compute, though the community's price-per-core and core-count caveats temper claims of a full 12x cost-efficiency gain.

<details><summary>References</summary>
<ul>
<li><a href="https://www.phoronix.com/review/amd-epyc-9006-7601">AMD EPYC Zen 6 vs. Zen 1 Performance: 12.1x Geo ... - Phoronix</a></li>
<li><a href="https://hwbusters.com/news/epyc-zen-6-vs-zen-1-nine-years-bought-12-1x-the-server-throughput-and-up-to-133x-in-ai/">EPYC Zen 6 vs Zen 1: Nine Years Bought 12.1x the Server ...</a></li>

</ul>
</details>

**Tags**: `#data-center`, `#compute-infrastructure`, `#AMD`, `#hardware-benchmark`

---