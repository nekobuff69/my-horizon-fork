---
layout: default
title: "Horizon Summary: 2026-12-15 (EN)"
date: 2026-12-15
lang: en
---

> From 63 items, 25 important content pieces were selected

---

**AI Security & Safety**
1. [Blogger says AI agent read .env secrets via LLM router](#item-ai-security-1) ⭐️ 7.0/10
2. [Nvidia "Chips for China" Scandal: Key Claims and Evidence](#item-ai-security-2) ⭐️ 7.0/10
3. [Apple Delays Apple Watch AI Listening Features After Bystander Privacy Backlash](#item-ai-security-3) ⭐️ 7.0/10
4. [Google Antigravity CLI wrote 287 GB for 25 MB task log](#item-ai-security-4) ⭐️ 6.0/10
5. [Large models can have dangerous knowledge selectively removed](#item-ai-security-5) ⭐️ 6.0/10

**AI & Society**
1. [AI code review reshapes who reviews code at Oxide and beyond](#item-ai-society-1) ⭐️ 7.0/10
2. [Hackers Describe AI Anxiety Affecting Mental Health and Career Plans](#item-ai-society-2) ⭐️ 7.0/10
3. [The Rise of AI Clones](#item-ai-society-3) ⭐️ 7.0/10
4. [Design essay: Figma's AI mic feature raises surveillance concerns](#item-ai-society-4) ⭐️ 6.0/10
5. [Viral Anti-Trump AI Meme Account Tied to Antisemitic Merch Store](#item-ai-society-5) ⭐️ 6.0/10
6. [AI Workers Respond Better to Praise, Founders Say](#item-ai-society-6) ⭐️ 6.0/10

**AI Industry**
1. [GPT-6.3 Astra seen as top model for 3D and video work](#item-ai-industry-1) ⭐️ 7.0/10
2. [OpenAI Announces Skydive Voice-Driven Computer Interface](#item-ai-industry-2) ⭐️ 7.0/10
3. [DeepSeek-v4.1-Flash-1214](#item-ai-industry-3) ⭐️ 7.0/10
4. [Google launches Gemini Agent in four countries](#item-ai-industry-4) ⭐️ 7.0/10
5. [GPT-6.3 Astra twin prime record claim unverified](#item-ai-industry-5) ⭐️ 7.0/10
6. [OpenAI Pledges Human-Directed AI Research](#item-ai-industry-6) ⭐️ 7.0/10
7. [US Weighs Identity Checks on Chinese Open-Weight Model Downloads](#item-ai-industry-7) ⭐️ 7.0/10
8. [Kling 4.5 Preview发布，45秒直出提升视频模型叙事能力](#item-ai-industry-8) ⭐️ 7.0/10
9. [Meta Planned to Scan and Destroy 3 Million Books for AI Training](#item-ai-industry-9) ⭐️ 7.0/10
10. [北大推出自主优化领域科研系统](#item-ai-industry-10) ⭐️ 6.0/10
11. [Open-model roundup: DeepSeek, Qwen 4, Kimi K3.1 Pro](#item-ai-industry-11) ⭐️ 5.0/10
12. [Doctors Paid $500/Hour to Build AI Clones for Pharma Research](#item-ai-industry-12) ⭐️ 5.0/10
13. [Chromatography for Rare Earths](#item-ai-industry-13) ⭐️ 5.0/10
14. [Materials-AI startup MATARIA raises over 100M RMB in two months](#item-ai-industry-14) ⭐️ 5.0/10

---

## AI Security & Safety

<a id="item-ai-security-1"></a>
### [Blogger says AI agent read .env secrets via LLM router](https://mrlokans.work/posts/towards-a-more-secure-local-environment/) ⭐️ 7.0/10

Blogger MrLokans published a personal account of having secrets exposed after an AI coding agent read a .env file from their laptop; the likely leak path ran through LLM routing infrastructure to DeepSeek model providers, though the author explicitly states this path cannot be proven. The only identified exposure point in the laptop history was the agent session reading the .env file, and the author says other paths cannot be ruled out. The incident prompted a broader security rethink of the local development environment, including storage of secrets. The account is a single-user incident with an unproven causal chain, so it is treated as a cautionary case rather than a confirmed large-scale breach.

hackernews · MrLokans · Dec 15, 03:14 · [Discussion](https://news.ycombinator.com/item?id=50895210)

**「Why it matters」** LLM routers are intermediary services that route prompts to multiple upstream model providers \(such as DeepSeek\), meaning secrets in a prompt can transit third-party infrastructure the developer never directly chose. AI coding agents commonly read repository files, including .env files containing API keys, when following instructions or exploring codebases. This class of risk overlaps with prompt injection and AI supply-chain concerns, where agent behavior or compromised inputs cause unintended data exfiltration.

**「Practical consequence」** Developers using LLM routers and AI coding agents face a concrete risk that repository secrets can transit third-party provider infrastructure without their direct consent.

**「Discussion」** Commenters split on the takeaway: ostensible argues the lesson should be making leaks inconsequential rather than preventing them, while rietta draws a parallel to HD Moore's AI supply-chain canary research and says the incident questions trust in LLM routers, preferring fully local or direct-provider access. fra shared a personal secrets-protection setup, and dole noted the author wrote the post a day before 1Password's most recent breach announcement.

**Tags**: `#ai-agent-security`, `#data-exfiltration`, `#llm-routing`, `#supply-chain`, `#prompt-injection`

---

<a id="item-ai-security-2"></a>
### [Nvidia "Chips for China" Scandal: Key Claims and Evidence](https://www.wired.com/story/the-jensen-huang-scandal-was-years-in-the-making-and-couldnt-have-happened-without-trump/) ⭐️ 7.0/10

WIRED's Garrett M. Graff describes the Nvidia "Chips for China" scandal as a three-stage affair in which the Trump administration allegedly traded export-control relaxation for payment, while advanced AI chips reached China. The article states that Nvidia pledged $1 million to Trump's inauguration, then $5 million on October 7, 2025 to a White House ballroom fund, raised to $25 million three weeks later, shortly before and after reporting on the Singapore-based company Megaspeed and Jensen Huang's relationship with Alice Huang; the administration then allowed H200 sales to China in exchange for a 25 percent cut of proceeds, which Huang indicated was negotiated down from Trump's initial 50 percent demand. Over the first seven months of the deal, the US government reportedly approved nearly 900,000 advanced Nvidia chips for sale to China, though shipped quantities are unclear, while Megaspeed faces a federal superseding indictment for alleged diversion. WIRED cites CBS News reporting that Commerce Secretary Howard Lutnick's office "regularly stymied" export and diversion investigations, which Lutnick denied, and notes CIA director John Ratcliffe's statement that US intelligence had tracked Alice Huang's contacts and worried she was a Chinese intelligence asset. The article further reports a May 2026 classified memo from Secretary of State Marco Rubio, Jensen Huang's resignation and reinstatement as CEO after Trump and Vance intervened with Nvidia's board, and Attorney General Todd Blanche's public statements that there is no evidence Huang committed crimes or compromised national security, though Huang says no agency has interviewed him about chip smuggling.

rss · Wired AI · Dec 14, 19:00

**「Background」** The Biden administration's export-control regime restricted sales of Nvidia's most advanced AI chips — the H20, H200, and Blackwell lines — to China under a "small yard, high fence" strategy intended to slow Chinese AI progress while leaving broader trade open. The Trump administration later relaxed parts of this regime, allowing H200 sales to China on condition that the US government receive a 25 percent cut of proceeds. The Commerce Department opened an investigation into the Singapore-based firm Megaspeed in 2024 over suspected semiconductor diversion, which has since produced federal charges accusing an executive of helping divert Nvidia chips to China.

**「Impact」** If the reported approvals and diversions are accurate, China's military and AI sector gains access to advanced Nvidia chips previously restricted under the Biden-era "small yard, high fence" policy, with WIRED citing research that six recent Chinese AI models were trained on Nvidia's most advanced chips and a CNBC report that earlier Nvidia chips helped train a Chinese-made satellite Iran used to surveil and attack US forces.

<details><summary>References</summary>
<ul>
<li><a href="https://www.wired.com/story/the-jensen-huang-scandal-was-years-in-the-making-and-couldnt-have-happened-without-trump/">The Jensen Huang Scandal Was Years in the Making—and... | WIRED</a></li>
<li><a href="https://www.globaltimes.cn/page/202512/1350157.shtml">FM stresses mutual benefit as US allows Nvidia H 200 chip sales to...</a></li>
<li><a href="https://www.justice.gov/opa/pr/joint-statement-department-commerce-and-department-justice-megaspeed-investigation">Joint Statement from Department of Commerce and Department of ...</a></li>

</ul>
</details>

**Tags**: `#ai-governance`, `#export-controls`, `#ai-chips`, `#china`, `#national-security`

---

<a id="item-ai-security-3"></a>
### [Apple Delays Apple Watch AI Listening Features After Bystander Privacy Backlash](https://www.404media.co/apple-watch-siri-recap-live-rewind-delayed-privacy/) ⭐️ 7.0/10

Apple is delaying public release of two Apple Watch AI features, Live Rewind and Siri Recap, which continuously listen to a wearer's surroundings to produce transcripts and AI-generated summaries. The delay follows 404 Media testing that captured bystanders' conversations in a coffee shop without their knowledge — including holiday plans, personal anecdotes, and a person's girlfriend's family's city — as well as reporting that at least one state Attorney General was reviewing the features. Apple said both features will remain in developer and public betas while the company refines them and "addresses feedback from customers and the broader community." Live Rewind transcribes the last 15 seconds of audio on a double-tap, emitting a chime often inaudible in busy environments; Siri Recap can be configured to listen constantly, at certain times, or at particular locations, and provides AI summaries with no visual or auditory indicator. Audio is processed on-device in Secure Enclaves, deleted after processing, and not used to train Apple's AI models, but these protections apply only to the wearer, and U.S. recording-consent laws vary by state.

rss · 404 Media · Dec 15, 05:28

**「Background」** Apple has long marketed itself as a privacy-first company, but is now entering the AI wearables market alongside controversial products like Meta's Ray-Ban smartglasses, where always-listening recording frequently impacts people near the wearer. In the U.S., laws governing whether all parties must consent to recording vary by state, creating legal exposure for products that capture bystander audio.

**「Impact」** The delay keeps Live Rewind and Siri Recap out of the general public's hands while the New Hampshire Department of Justice's Data Privacy Unit — which has contacted Apple about the features — and Illinois regulators review bystander-privacy concerns, meaning Apple Watch Series 12 and Ultra 4 users gain no new always-listening recording capability in the meantime.

**Tags**: `#ai-privacy`, `#ai-wearables`, `#surveillance`, `#ai-governance`, `#on-device-ai`

---

<a id="item-ai-security-4"></a>
### [Google Antigravity CLI wrote 287 GB for 25 MB task log](https://github.com/google-antigravity/antigravity-cli/issues/1641) ⭐️ 6.0/10

GitHub issue \#1641 in google-antigravity/antigravity-cli, reported by paulgdp on 2026-12-14, states that Google's Antigravity AI coding CLI wrote approximately 287 GB of data in about 3.5 hours while producing a background task log of roughly 25 MB — more than a 10,000x write amplification. The report describes a pattern of repeatedly rewriting the whole log rather than appending, raising SSD wear and hardware-lifespan concerns for developers running the tool locally. Commenters note a comparable OpenAI Codex issue \(openai/codex\#28224\) that includes calculations about SSD wear, and one user reports that the Antigravity GUI app was also heavily writing to disk in a VM. The issue is a resource-exhaustion and reliability bug in AI agent tooling rather than a security vulnerability.

hackernews · paulgdp · Dec 14, 18:40 · [Discussion](https://news.ycombinator.com/item?id=50888073)

**「How the Antigravity CLI logging bug works」** The issue describes a long-running background task \(such as a dev server, watcher, or log tail\) whose output file, named task-\*.log, grows to tens of megabytes. Rather than appending each new line, the Antigravity CLI logger rewrites the entire accumulated output file every second, producing sustained tens-of-megabytes-per-second physical writes on every small output tick. Antigravity CLI is Google's terminal-based agent harness, bringing Antigravity's reasoning, execution, and orchestration capabilities into the command line. A write-up of the issue explains the mechanism directly: a 25 MB log being rewritten in full every second yields the headline 287 GB written in roughly 3.5 hours.

**「SSD endurance risk for developer machines」** Developer machines running Antigravity \(or similar agent CLIs\) at volume risk premature SSD wear: at the reported rate of roughly 287 GB per 3.5 hours, sustained use would consume consumer SSD endurance ratings in weeks to months rather than years. A directly analogous OpenAI Codex CLI bug \(GitHub issue \#28224\) was calculated to write up to 640 TB per year to a local SQLite feedback log, enough to exhaust typical drive endurance in under 12 months, and one commenter independently reported the Antigravity GUI app "hammering" their SSD hard enough to raise lifespan concerns.

**「Commenters flag SSD wear and broader Antigravity disk activity」** Commenters treat the behavior as a systemic problem rather than an isolated bug: \[vanschelven\] links the similar Codex issue \#28224 with SSD wear calculations, and \[654wak654\] reports the Antigravity GUI 'HAMMERING' their SSD enough to worry about lifespan, first noticed via virtio disk driver warnings in a VM. \[Lularible\], an embedded low-level developer and storage-technology author, argues that rewriting the whole log every second reflects ignorance of flash physics and predicts eventual drive failure, while \[lost-tty\] and \[punty\] go broader — on reviewing agent output and on a past Chromium case of per-keystroke disk writes.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/google-antigravity/antigravity-cli/issues/1641">A background task&#x27;s output file is rewritten in full ... - GitHub</a></li>
<li><a href="https://github.com/google-antigravity/antigravity-cli/issues">Issues · google-antigravity/antigravity-cli · GitHub</a></li>
<li><a href="https://dev.to/frankchu/287gb-for-a-25mb-log-antigravity-rewrites-it-all-4d83">287GB for a 25MB log: Antigravity rewrites it all</a></li>
<li><a href="https://github.com/openai/codex/issues/28224">Codex SQLite feedback logs can write ~640 TB/year and rapidly...</a></li>
<li><a href="https://www.techtimes.com/articles/318876/20260622/openai-codex-cli-bug-silently-writes-640-tb-year-your-ssd-no-patch.htm">OpenAI Codex CLI Bug Silently Writes 640 TB/Year to Your SSD : No...</a></li>

</ul>
</details>

**Tags**: `#ai-agents`, `#ai-tooling`, `#resource-exhaustion`, `#hardware-wear`, `#developer-tools`

---

<a id="item-ai-security-5"></a>
### [Large models can have dangerous knowledge selectively removed](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247970035&amp;idx=3&amp;sn=d110d996263bcc94b3cd522dccbcdfb2) ⭐️ 6.0/10

A research report from 量子位 \(QbitAI\), published 2026-12-14, claims a technique for surgically removing harmful knowledge from large language models while preserving over 91% of general capability, with the effect persisting after fine-tuning. The described approach involves transferring harmful knowledge to experts and then performing targeted removal. However, the source content is limited to a headline-level summary and provides no detailed methodology, quantitative evidence, model names, or independent verification.

rss · 量子位 · Dec 14, 12:09

**「背景：知识编辑与模型遗忘」** The claim builds on the broader line of knowledge-editing and machine-unlearning research, which aims to alter specific behaviors or knowledge in large language models without retraining them from scratch. Related techniques typically target internal representations or fine-tune models with objectives that suppress selected information, and a recurring challenge is balancing removal of unwanted knowledge against retention of general capabilities and resistance to fine-tuning or other attacks that could restore it. The source item reports only a headline-level summary and provides no method details, baselines, or benchmark numbers, so the specific technique and its evidence cannot be assessed from the supplied content.

**「Potential impact」** If validated, this technique could allow model developers to remove dangerous capabilities \(e.g., knowledge enabling harmful misuse\) while maintaining most general performance, though the current evidence is preliminary and unverified.

<details><summary>References</summary>
<ul>
<li><a href="https://www.53ai.com/news/LargeLanguageModel/2024081317230.html">本地部署 大 模 型 ？ 看这篇就够了，Ollama 部署和实战 - 53AI-AI...</a></li>

</ul>
</details>

**Tags**: `#model safety`, `#harmful knowledge removal`, `#fine-tuning`, `#AI safety research`

---

## AI & Society

<a id="item-ai-society-1"></a>
### [AI code review reshapes who reviews code at Oxide and beyond](https://rfd.shared.oxide.computer/rfd/0801) ⭐️ 7.0/10

Oxide's internal RFD 0801 documents how AI code review is changing who reviews code and how, arising from tension observed internally about review practices. Commenters from other organizations describe concrete policy changes: one company uses Greptile to review pull requests and skips human reviewers when the score is 5/5, except for critical modules covered by code owners rules, while another uses Claude to assess each PR's risk level to decide whether extra human review is needed, with dev PRs never requiring additional human review and prod PRs sometimes requiring it based on assessed risk. One commenter describes a company moving the opposite direction, automating PR descriptions, review comments, and fixes so that little code is read, and says they dislike it. The accounts suggest human review is shifting to higher levels of abstraction, such as interfaces and layers, rather than being eliminated, though the item provides no quantitative labor-market data.

hackernews · steveklabnik · Dec 15, 03:25 · [Discussion](https://news.ycombinator.com/item?id=50895419)

**「Why Oxide's RFD matters」** Oxide publishes internal engineering decisions as Request for Comments \(RFDs\), and RFD 0801 addresses a practical question that other companies are also facing: how much human review should follow AI-assisted code changes before merging. The discussion reflects a broader shift in which automated AI review tools are being inserted into standard pull-request workflows with human approval, rather than replacing the workflow entirely.

**「A grounded angle for general audiences」** Frame this as concrete workplace policy examples rather than a prediction about jobs: engineers describe specific rules like 5/5 score thresholds and risk-tiered review, showing that AI review is changing the reviewer's role in measurable ways at specific companies.

**Tags**: `#AI coding assistants`, `#software engineering labor`, `#human-in-the-loop review`, `#workplace policy`, `#developer workflow`

---

<a id="item-ai-society-2"></a>
### [Hackers Describe AI Anxiety Affecting Mental Health and Career Plans](https://news.ycombinator.com/item?id=50890747) ⭐️ 7.0/10

A Hacker News thread titled "Ask HN: How do you deal with AI anxiety?" received 574 points and 673 comments, with multiple participants describing first-hand how anxiety about AI is affecting their mental health, job searches, and career decisions. The original poster wrote that the uncertainty between viewing AI hype as partly manufactured and believing a "massive job apocalypse" is coming has severely affected their mental health and motivation, leaving them feeling like "an empty husk" going to work. One commenter, vermilingua, reported losing their job in July, pausing the job search in October to preserve their sanity, and planning to attend trade school to become an electrician after three more months of searching. Other commenters described similar rumination loops, including scruple, who compared the experience to the mind repeatedly running predictive models on a threat it cannot verify. The accounts are anecdotal community testimony rather than systematic or institutional data, and the labor-market claims themselves remain speculative.

hackernews · JacquesLRB · Dec 14, 22:50

**「Why this thread matters」** The discussion captures how uncertainty about AI's effect on white-collar and other work is being experienced by individuals, not just discussed as an abstract labor-market question. Because the original poster frames the anxiety as a conflict between skepticism about AI hype and fear of real job losses, the thread illustrates how unresolved predictions can translate into concrete personal decisions such as pausing a job search or changing careers.

**「A usable angle for general readers」** Frame this as evidence of how unresolved predictions about AI translate into personal decisions and career changes, while noting clearly that the accounts are self-reported community testimony rather than data on actual job losses. This lets readers discuss real reported impacts without treating the thread's labor-market speculation as established fact.

**Tags**: `#AI anxiety`, `#labor market`, `#mental health`, `#career change`, `#community discourse`

---

<a id="item-ai-society-3"></a>
### [The Rise of AI Clones](https://www.technologyreview.com/2026/12/14/1152838/the-ai-clone-economy/) ⭐️ 7.0/10

A December 14, 2026 MIT Technology Report article by James O'Donnell, originally from The Algorithm newsletter, opens with the author's October phone call with Brian Michel, a semi-retired nephrologist in New Jersey, whose experience with an AI 'clone' serves as the entry point to a reported trend in how people create and interact with AI avatars of themselves and others. The piece frames this as an emerging 'clone economy' built around digital identity and human-AI interaction. Only a truncated excerpt of the article is available, so the full scope of the trend, supporting data, and any additional named cases beyond Michel cannot be verified from the supplied content.

rss · MIT Technology Review · Dec 15, 02:07

**「Background」** The article runs in The Algorithm, MIT Technology Review's weekly AI newsletter, and MIT Technology Review publishes explainers breaking down complex technology topics for general readers. The piece centers on a first-hand October phone call between the author and Brian Michel, a semi-retired nephrologist in New Jersey, used to open a story about an 'AI clone' economy. External context describes a clone economy in which AI sharply reduces the time to copy a viral format, filling the market with imitators quickly, which is a related but separate account from the article's focus on AI clones of people.

**「Angle」** Ground the story in Michel's first-hand experience — a real person's unsettling encounter with an AI version of himself — rather than treating 'the AI clone economy' as an abstract market. This keeps the explanation anchored in documented reporting while acknowledging that the broader scale of the trend remains unconfirmed in the available excerpt.

<details><summary>References</summary>
<ul>
<li><a href="https://www.technologyreview.com/">MIT Technology Review</a></li>
<li><a href="https://thinkreview.dev/blog/outbid-lol-and-the-clone-economy">Outbid.lol and the rise of the AI clone eco... | ThinkReview</a></li>

</ul>
</details>

**Tags**: `#AI clones`, `#digital identity`, `#cultural response to AI`, `#human-AI interaction`, `#journalism`

---

<a id="item-ai-society-4"></a>
### [Design essay: Figma's AI mic feature raises surveillance concerns](https://ethanmarcotte.com/wrote/no-home/) ⭐️ 6.0/10

Ethran Marcotte's essay 'No home' argues that shipped product features reveal the priorities of the organization behind them, using Figma's AI microphone feature as the central example. The author contends that the feature amounts to literal audio surveillance encountered while users perform ordinary design work, and questions whether anyone on the product team objected to building it. Hacker News commenters extended the discussion: one linked a video demonstrating the blue mic in Figma's interface, another compared it to Apple's iOS Music app enabling Song Transitions by default, and a third pointed to free software as an alternative. The item is an opinion-based essay with community discussion, not empirical or institutional research on AI's effects.

hackernews · mikhael · Dec 15, 02:15 · [Discussion](https://news.ycombinator.com/item?id=50894248)

**「Background」** Figma is a widely used collaborative interface design tool, and AI features have been added across design software in recent years. Ethran Marcotte is a web designer known for writing on web design and accessibility; the essay is a personal reflection rather than a report. The HN discussion supplies a video demonstration of the feature but no independent verification of how widely it is enabled or what data it collects.

**「Angle」** Frame the essay as a case study in reading software features as organizational signals — the concrete question being whether users can know when their microphone is active in a design tool, and what recourse they have when it is on by default.

**Tags**: `#AI surveillance`, `#user privacy`, `#product design`, `#digital humanism`

---

<a id="item-ai-society-5"></a>
### [Viral Anti-Trump AI Meme Account Tied to Antisemitic Merch Store](https://www.wired.com/story/viral-anti-trump-ai-slop-account-is-run-by-forbidden-clothes-antisemitic-merch-store/) ⭐️ 6.0/10

A Wired investigation traced a viral AI-generated meme account, Forbidden HQ \(@WearForbidden\), to Forbidden Clothes, a clothing brand selling antisemitic and bigoted merchandise. The account, which has over 315,000 followers across X, Facebook, and TikTok, produces AI videos mocking Trump supporters that have been reshared by figures including Marjorie Taylor Greene, Glenn Greenwald, and Shaun King. Wired linked the brand to Mohamad Elsayed of Dearborn Heights, Michigan through business filings and public records; a former associate, Hugh Bazzi, disavowed the account's content. Extremism researchers say the account's cross-partisan appeal shows how AI slop can spread antisemitic tropes under the guise of antiwar or anti-MAGA sentiment.

rss · Wired AI · Dec 14, 20:00

**「How the account works」** The account posts AI-generated videos of cartoonish "MAGAtard" characters mocking Trump voters, content that appears innocuous or funny out of context. Behind the memes, Forbidden Clothes sells products with slogans like "The Great Noticing" and antisemitic caricatures, according to Wired. Because the videos are decontextualized when shared, many people reshare them without knowing who runs the account or what it promotes.

**「An angle for explaining this」** The most useful framing for a general audience is that viral AI content can hide its source and purpose — the same video that looks like harmless political humor to a resharing user also drives traffic to an extremist merchandise business, and most people sharing it have no way to tell.

**Tags**: `#AI-generated content`, `#antisemitism`, `#social media influence`, `#online extremism`

---

<a id="item-ai-society-6"></a>
### [AI Workers Respond Better to Praise, Founders Say](https://www.wired.com/story/is-your-ai-employee-struggling-try-saying-i-love-you/) ⭐️ 6.0/10

A WIRED report documents AI startup founders and engineers reporting that polite, encouraging prompts — including praise, "please," and even "I love you" — measurably improve the output of AI agents, especially on complex tasks. Spara CEO David Walker relayed his engineers' finding that positive reinforcement produced notably better results, and Spara has since built its Scout sales agent to interpret prompts more positively by default. Some cited research backs the general premise: Google researchers in 2023 found that telling a model to "take a deep breath" improved math accuracy, and Anthropic's Jack Lindsey told Platformer that encouragement can help coding agents persist on hard tasks. The article's examples, however, rest largely on first-hand accounts from named practitioners — including Parbat Nepal of One Percent Digital, who says supportive messages to Claude fixed a botched audit — rather than systematic data on workplace prompting.

rss · Wired AI · Dec 14, 19:30

**「Why prompt wording matters for AI models」** Large language models can respond differently to the wording of a prompt, not just its content, and researchers have documented small but measurable effects from encouraging phrasing. Google DeepMind researchers reported in 2023 that asking a model to "take a deep breath and work on this problem step-by-step" improved math benchmark accuracy by up to 9%, and Anthropic has published research identifying emotion-related patterns in model activations that can shift outputs when triggered. This matters because AI agents are now embedded across business functions, so any consistent effect of tone on output quality changes how people manage and interact with these tools at work.

**「Angle」** Frame the piece as a workplace-management story rather than a tech-capability story: as AI agents take on more work, the etiquette of managing them is converging with human management, but the evidence for "praise" as a productivity lever remains anecdotal. This lets readers grasp both the real behavioral shift and the limits of what's been demonstrated.

<details><summary>References</summary>
<ul>
<li><a href="https://humanspark.ai/take-a-deep-breath/">&#x27; Take a Deep Breath &#x27; AI Prompt : Why It Boosts Accuracy</a></li>
<li><a href="https://www.anthropic.com/research/emotion-concepts-function">Emotion concepts in a large language model \ Anthropic</a></li>
<li><a href="https://medium.com/@aifuturisttoolbox/your-ai-was-lying-anthropic-found-the-proof-ec7f2c66c2a6">Your AI Was Lying. Anthropic Found the Proof - Medium</a></li>

</ul>
</details>

**Tags**: `#human-AI interaction`, `#prompting behavior`, `#workplace AI`, `#AI etiquette`, `#behavioral change`

---

## AI Industry

<a id="item-ai-industry-1"></a>
### [GPT-6.3 Astra seen as top model for 3D and video work](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/) ⭐️ 7.0/10

Community testing following the GPT-6.3 Astra release points to the new OpenAI flagship as the strongest model for 3D modeling and video creation, displacing Claude Opus 5.5, which practitioners had previously treated as the clear winner for 3D design. Multiple independent Hacker News commenters report leading results: one working on WW2 industrial engineering designs says Astra is "by far" better than Opus 5.5 and consumes roughly 20–30% of a $200/month token allowance for work that previously used a full week's worth of allowance on Claude; another spent a weekend producing a 20-minute 2D/3D animated movie and called the model "the strongest with modeling" while noting it under-delivers without critic-style meta structure. Others describe a 30-second video built with six generated images plus a custom C++ animation engine, a detailed environment allegedly generated in three hours, and a Portal-like game demo built in about 15 minutes. The reports also flag limitations, including weak body animation and a tendency to "reach low" on scope unless prompted with additional structure, so the shift reflects practitioner impressions rather than benchmark results.

hackernews · bigwheels · Dec 15, 08:41 · [Discussion](https://news.ycombinator.com/item?id=50899404)

**「OpenAI's flagship release and the creative-model race」** GPT-6.3 Astra is OpenAI's flagship reasoning model, released on December 11, 2026, with a 1,050,000-token context window and up to 128,000 output tokens, positioned for coding, visual design, scientific research, and professional work. It arrives amid intense competition in frontier creative models, with Anthropic's Claude Opus 5.5 previously regarded by practitioners as the strongest option for 3D design work. Practitioner testing of models for video, animation, and 3D asset generation is becoming a significant benchmark for where AI capability and token economics are heading.

**「Astra pressures Opus 5.5 on creative 3D and video work」** Practitioner reports of Astra producing 3D designs and videos at 20-30% of the token budget previously spent on Claude Opus 5.5 for the same effort, combined with independent comparisons showing Astra leading on AAA-style 3D browser games, indicate that OpenAI's flagship is displacing Claude as the default for creative 3D and video workloads. With Astra priced at $8.00 per 1M input tokens and $40.00 per 1M output tokens \($5.88 blended\), the shift is as much about cost per task as raw capability, raising the bar Anthropic must clear to retain practitioners in these categories. The reports also flag limits — weaker animation of bodies and a tendency to "reach low" without meta-structure — suggesting the lead is domain-specific rather than across-the-board.

<details><summary>References</summary>
<ul>
<li><a href="https://kie.ai/gpt-6-3-astra">GPT - 6 . 3 Astra API: 1.05M-Context Reasoning Model | Kie.ai</a></li>
<li><a href="https://eu.36kr.com/en/p/4108553687549700">GPT - 6 . 3 Astra Unveiled: Breakthrough Top-Tier Aesthetic...</a></li>
<li><a href="https://artificialanalysis.ai/models/gpt-6-3-astra">GPT - 6 . 3 Astra Models - Intelligence, Performance &amp; Price Comparison</a></li>

</ul>
</details>

**Tags**: `#model-release`, `#competitive-dynamics`, `#pricing`, `#3D-modeling`, `#video-generation`

---

<a id="item-ai-industry-2"></a>
### [OpenAI Announces Skydive Voice-Driven Computer Interface](https://openai.com/index/meet-skydive/) ⭐️ 7.0/10

OpenAI announced Skydive, a hands-free, voice-driven computer interaction product, on December 14, 2026, according to the source item. The announcement drew substantial Hacker News discussion, with 1,035 comments debating whether voice and ambient interaction could replace keyboard-and-mouse computing. Commenters noted that the demo resembles the film Her, with the user pushing aside the keyboard and docking the laptop to work fully hands-free; others observed that GPT acts much faster than before and that the input is a video stream rather than a screenshot. Skeptics argued that voice lacks the precision of a keyboard, that the demo omits the hesitation and exploration inherent to real creative work, and that speaking to an AI can induce performance anxiety and force verbal thinking. Supporters pointed to accessibility use cases and potential robotics applications. No technical specifications, pricing, or availability details were provided in the supplied evidence.

hackernews · amima · Dec 15, 03:02 · [Discussion](https://news.ycombinator.com/item?id=50895017)

**「Context on computer-use and voice interfaces」** Skydive follows a broader industry push toward agentic computer-use products, where AI models view a screen or video stream and operate a computer's cursor, keyboard, and applications on the user's behalf. OpenAI's launch also lands in a competitive field that already includes Anthropic's Claude computer-use capabilities and other assistant-driven interface products, as well as long-standing voice-assistant products such as Siri. The Hacker News discussion reflects two recurring industry questions: whether voice can match the precision of keyboard-and-mouse input for everyday work, and whether video-stream-based screen perception generalizes to accessibility use cases and robotics.

**「Impact」** Skydive positions OpenAI to compete directly with ambient-assistant incumbents such as Siri by targeting voice-first computing, though community skepticism about voice precision suggests keyboard-and-mouse input will not be displaced soon.

<details><summary>References</summary>
<ul>
<li><a href="https://openai.com/index/meet-skydive/">Meet Skydive | OpenAI</a></li>
<li><a href="https://decrypt.co/385095/openai-skydive-chatgpt-control-your-computer-real-time">OpenAI Launches Skydive , Letting ChatGPT Control Your Computer ...</a></li>

</ul>
</details>

**Tags**: `#openai`, `#product-launch`, `#voice-interface`, `#human-computer-interaction`, `#competitive-dynamics`

---

<a id="item-ai-industry-3"></a>
### [DeepSeek-v4.1-Flash-1214](https://api-docs.deepseek.com/zh-cn/updates/) ⭐️ 7.0/10

DeepSeek released V4.1-Flash-1214, prompting benchmark comparisons against GPT, Claude, and Gemini flagships and strong developer community engagement on cost-performance.

hackernews · dares2573 · Dec 14, 20:40 · [Discussion](https://news.ycombinator.com/item?id=50889013)

**Tags**: `#model-release`, `#DeepSeek`, `#benchmarks`, `#competitive-dynamics`, `#open-weights`

---

<a id="item-ai-industry-4"></a>
### [Google launches Gemini Agent in four countries](https://gemini.google/overview/agent/) ⭐️ 7.0/10

Google launched Gemini Agent, a free agentic version of its Gemini chatbot, for personal Google accounts held by users 18 and older in the United States, Canada, Australia, and South Korea, available across mobile, web, and desktop. The product is described as making Gemini function more like a proactive assistant. Hacker News commenters noted that the availability page redirects to a generic Gemini landing page outside the four launch countries, and one user reported seeing no mention of Gemini Agent in Germany. Discussion also focused on product friction: one commenter said a single account cannot connect multiple Gmail inboxes, Google Calendar accounts, and Drive, unlike Anthropic's Claude, citing that as a reason to stay with Claude despite owning a Pixel. Others criticized Google's frequent rebranding as harmful to adoption and expressed distrust of granting autonomous agents broad access to personal information.

hackernews · asdfologist · Dec 15, 01:12 · [Discussion](https://news.ycombinator.com/item?id=50893169)

**「Context: Google's Gemini agent rollout」** Google has been building out a single 'Gemini agent' identity across its products, with a Workspace-integrated version announced around October 2026 and broader global availability for teams and small businesses following in recent days, according to Google Cloud and Workspace blog posts. This consumer launch, free for personal Google accounts aged 18 and older in the US, Canada, Australia, and South Korea across mobile, web, and desktop, extends that agentic push to individual users. It arrives amid competitor agent products such as Anthropic's Claude, which HN commenters cite for stronger multi-account support.

**「Gemini Agent narrows the agent race to ecosystem access」** The launch confirms that consumer agentic assistants are now a direct front between Google and Anthropic: Gemini Agent leans on Google's ecosystem advantage, while Claude retains an edge where users need multi-account access and structured agent workflows. Because Gemini Agent is limited to personal Google accounts in four countries, the rollout's competitive reach is constrained until Google extends availability and enterprise or multi-account support.

<details><summary>References</summary>
<ul>
<li><a href="https://cloud.google.com/blog/products/ai-machine-learning/welcome-to-gemini-at-work-2026">Gemini at Work 2026: Introducing Gemini agent - Google Cloud</a></li>
<li><a href="https://cloud.google.com/blog/products/ai-machine-learning/whats-new-gemini-agent">Whats new with the Gemini agent | Google Cloud Blog</a></li>
<li><a href="https://workspace.google.com/blog/product-announcements/introducing-the-gemini-agent-and-minis-in-google-workspace">New Gemini agent integrated in Google Workspace apps | Google ...</a></li>
<li><a href="https://www.builtwithagents.ai/compare/claude-vs-gemini">Claude vs Gemini (2026) — Which Model Is Better for AI Agents?</a></li>
<li><a href="https://www.bluehost.com/blog/claude-vs-gemini/">Claude vs Gemini: A Comprehensive AI Comparison for 2026</a></li>

</ul>
</details>

**Tags**: `#google-gemini`, `#ai-agents`, `#product-launch`, `#competitive-dynamics`, `#consumer-ai`

---

<a id="item-ai-industry-5"></a>
### [GPT-6.3 Astra twin prime record claim unverified](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652748782&amp;idx=2&amp;sn=0d53daae981506a7a75df0581b489523) ⭐️ 7.0/10

A Chinese tech-media post published on December 14, 2026, by 新智元 claims that OpenAI's GPT-6.3 Astra set a new record related to the twin prime conjecture, a long-standing open problem in mathematics. No source content, third-party verification, benchmark details, or specific figures accompany the claim in the supplied evidence, and no community commentary is available. Because the report originates from a single WeChat article without corroboration, the existence of the model, the nature of the record, and the result itself all remain unverified.

rss · 新智元 · Dec 14, 16:43

**「Prior AI results on prime gaps and twin primes」** AI models have recently been reported making contributions to number theory related to the twin prime conjecture: in September 2026, OpenAI's GPT-6 Astra was announced to have pushed the bound on gaps between consecutive primes to 186 with a Lean formalization, meaning infinitely many pairs of consecutive primes differ by 186 or less — a significant but incomplete result, since the conjecture itself posits infinitely many twin primes \(gap of 2\). OpenAI subsequently introduced GPT-6.3 Astra as a model positioned above Gemini 4 Neon and Claude Fable 5.2 at a fraction of Fable's per-task cost. The twin prime conjecture remains an unsolved problem in mathematics, so any AI-assisted advance is measured by how much the provable gap bound is reduced rather than by a full proof.

**「AI math claims raise verification bar」** Because the record claim lacks a verifiable paper, proof, or third-party confirmation in the supplied evidence, it cannot yet be counted as evidence of a frontier-model capability leap, and unverified WeChat reports of this kind will increasingly force the industry to demand published proofs before treating AI mathematical achievements as benchmarks. The relevant bar is high: the small prime-gap frontier in twin-prime-adjacent work was set by Yitang Zhang's 2013 result \(a gap below 70 million\) and subsequently refined by Maynard, Tao, and others, so any genuine AI-held record would require the same level of scrutiny.

<details><summary>References</summary>
<ul>
<li>Prime gaps at most 186, explained: what GPT-6 Astra proved and what it did not | Traictory</li>
<li>Weijie Su on X: &quot;Announcing that GPT-6 Astra has pushed the prime gap to 186, with Lean ...</li>
<li>Introducing GPT‑6.3 Astra - OpenAI</li>
<li>A human set a new mathematical record. Then AI came for it</li>
<li>Twin prime - Wikipedia</li>
<li>A proof of the twin prime conjecture</li>

</ul>
</details>

**Tags**: `#AI model release`, `#OpenAI`, `#mathematical reasoning`, `#capability benchmark`, `#AI research`

---

<a id="item-ai-industry-6"></a>
### [OpenAI Pledges Human-Directed AI Research](https://openai.com/index/preserving-human-understanding) ⭐️ 7.0/10

On December 14, 2026, OpenAI published a blog post titled "Preserving human understanding in the age of superintelligence" outlining how it plans to keep AI research under human direction and why it will not pursue full recursive self-improvement. The announcement is a stated policy position from one of the leading AI labs rather than a concrete market or regulatory action, and it addresses the industry-wide safety question of whether frontier AI systems could take over their own development. The post frames recursive self-improvement — a system autonomously improving its own capabilities — as something OpenAI is choosing not to pursue in full, positioning human oversight as a continuing constraint on research. The source provides no details on enforcement mechanisms, metrics, or how the commitment would be verified.

rss · OpenAI Blog · Dec 14, 20:00

**「Why this matters in the industry context」** Recursive self-improvement is widely discussed in AI safety circles as a potential path to rapid, uncontrolled capability gains, and top labs have faced pressure to clarify whether their training processes could enable it. Public commitments like this one function as voluntary governance signals in the absence of binding AI regulation, and they also shape competitive positioning among frontier developers. No external context was required to understand the item.

**「A voluntary cap on autonomous AI self-improvement」** OpenAI's stated refusal to pursue full recursive self-improvement sets a voluntary industry benchmark for human-direction commitments that rival labs may be measured against, though the source offers no verification mechanism to assess adherence.

**Tags**: `#AI safety`, `#recursive self-improvement`, `#OpenAI`, `#AI governance`

---

<a id="item-ai-industry-7"></a>
### [US Weighs Identity Checks on Chinese Open-Weight Model Downloads](https://www.thexpin.com/p/weekly-dose-of-china-tech-121426) ⭐️ 7.0/10

A December 14, 2026 China tech newsletter reports that U.S. lawmakers introduced a bill requiring identity checks to download Chinese open-weight models, while leading U.S. AI labs spent early December framing multi-year internet encryption upgrades as a closed-door security emergency to cast open-weight rivals — especially Chinese ones — as a national security threat. Other items: OpenAI registered Aolian \(Shanghai\) Supply Chain Management on October 12 with RMB 500,000 \($74,864\) in registered capital, led by VP of tax and trade affairs Stephen Anthony Bonovich, to support hardware supply chains rather than consumer AI services; Nvidia will lease rather than sell Vera Rubin systems to regional cloud providers under a framework disclosed in CEO Jensen Huang's prepared remarks for a classified House Intelligence Committee hearing on December 10; and MiniMax restricted its M4 model's cyber capabilities in public APIs after internal tests showed it could compromise legacy NIST-submitted cryptographic schemes, delaying its open-weight release. ByteDance placed foundation-model unit Seed under CEO Liang Rubo's direct control on December 8, DeepSeek open-sourced its DeepInfer inference engine for Huawei Ascend 950DT chips on December 2, and Beijing ordered government agencies to audit encrypted assets for quantum-resistant security.

rss · X.PIN · Dec 15, 02:05

**「Open-weight models meet new export-control pressure」** Chinese open-weight models such as DeepSeek's and Qwen's have won substantial developer adoption worldwide over the past year, making model weights and their distribution a focal point of US-China AI competition. That growth has prompted policy pushback in Washington: a newly introduced bill would require identity checks to download Chinese open-weight models, drawing heavy backlash on social media, while lawmakers also held a classified December 10 House Intelligence Committee hearing where Nvidia CEO Jensen Huang disclosed plans to lease rather than sell Vera Rubin systems to regional cloud providers. At the same time, US export controls on advanced chips have pushed Chinese firms to reorganize around domestic silicon, with DeepSeek open-sourcing inference code for Huawei's Ascend chips and ByteDance training its Seed-OSS models on Chinese hardware.

**「Impact」** The proposed download-verification bill and Nvidia's lease-only model together signal that control over who can access and deploy open-weight Chinese models is becoming a formal regulatory layer on top of existing chip export controls, directly constraining the global developer adoption that has driven Chinese models like DeepSeek and Qwen.

<details><summary>References</summary>
<ul>
<li><a href="https://read.getsuperintel.com/p/id-checks-for-chinese-open-weight-ai-downloads">ID checks for Chinese open - weight AI downloads</a></li>
<li><a href="https://www.forbesmiddleeast.com/innovation/artificial-intelligence-machine-learning/nvidia-to-offer-vera-rubin-to-regional-cloud-providers-only-under-new-framework-says-huang">NVIDIA To Offer Vera Rubin To Regional Cloud Providers Only ...</a></li>
<li><a href="https://tech-insider.org/nvidia-vera-rubin-lease-regional-cloud-providers-no-prices-disclosed/">NVIDIA Vera Rubin Lease-Only Plan: 0 Prices Disclosed</a></li>

</ul>
</details>

**Tags**: `#US-China AI policy`, `#open-weight models`, `#export controls`, `#AI infrastructure`, `#Chinese AI companies`

---

<a id="item-ai-industry-8"></a>
### [Kling 4.5 Preview发布，45秒直出提升视频模型叙事能力](https://www.leiphone.com/category/industrynews/tAIDTrGr4aJLafmq.html) ⭐️ 7.0/10

12月14日，可灵AI（Kuaishou旗下）正式发布视频生成模型Kling 4.5 Preview，单次生成时长上限提高到45秒，并支持长度达16000 token的复杂提示词精准遵循，包括镜头顺序、视觉动作与叙事节奏的指定。模型将多语种对白从原有8种扩展至数十种（新增法语、阿拉伯语、泰语、越南语等），并覆盖粤语、四川话、上海话等方言及多种口音，同时升级音乐、音效与双通道立体声配乐。新增「样片模式」，用户可先以低成本480p验证创意，再升级至1080p成片；企业用户可通过API选择「精准模式」。模型目前已向会员优先开放，Kling 4.5正式版将于后续推出，此前可灵AI已迭代超40次，全球用户超1亿、覆盖约5万家企业。

rss · Leiphone 雷递网 · Dec 15, 09:08

**「行业背景」** 可灵AI自2024年6月发布以来已陆续推出Kling 4.0、Kling 4.0 Flash及Kling Image 4.0等模型，是视频生成领域的主要竞争者之一。本次45秒单次直出、物理规律推演和多语种口型同步能力的升级，正值视频生成模型竞争聚焦于长时连贯性、提示词遵循与本地化对白的阶段。

**「对行业的影响」** 45秒单次直出与数十种语种口型同步对白，将降低短剧出海与本地化投放对配音和对口片环节的依赖，从而加剧视频生成领域在长内容与多语言场景的竞争。

**Tags**: `#video-generation`, `#model-release`, `#Kling`, `#multimodal-AI`, `#competitive-dynamics`

---

<a id="item-ai-industry-9"></a>
### [Meta Planned to Scan and Destroy 3 Million Books for AI Training](https://www.404media.co/this-is-how-meta-planned-to-buy-and-destroy-millions-of-books-to-train-ai/) ⭐️ 7.0/10

Newly unsealed court documents reveal that Meta pivoted from using torrented books and journal articles to an internal plan, called "Project Vellum," to scan and destroy at least 3 million books at a "supersite" in Texas as part of what it described to executives as an "October Max Surge" on its book-scanning program last year. Internal presentations show Meta considered buying small book chains or private libraries and hiring an "army of contractors" to scan and destroy books, telling executives it had "maxed out" the commercial book-scanning industry's capacity and proposing to bring much of the work in-house. The pivot followed a copyright ruling in a lawsuit against Anthropic that suggested pirating books for AI training might be illegal while buying and scanning books for training was legal; one Meta slide read, "Training on books from piracy sites: Not okay. Buying a book, cutting off the spine, scanning pages: Fine." A separate presentation for executives including Mark Zuckerberg warned that removing "unsafe" book datasets — books sourced from Anna's Archive and LibGen — would cost Meta roughly 6.5 million books and cause measurable regressions across STEM and reasoning benchmarks, with Meta noting it has "a lot less data than all of our competitors" and that 3 million books would be better than 1.5 million. Details of Project Vellum were first reported by Politico, and 404 Media has obtained and published the underlying court documents.

rss · 404 Media · Dec 14, 23:51

**「Copyright ruling reshaped AI training data sourcing」** In Bartz v. Anthropic, a US court held that training AI models on legally purchased and scanned books is fair use, while pirating books for training may be illegal — a distinction that has triggered a rush among AI companies to acquire physical books at scale. Anthropic's case also produced what has been described as America's largest copyright settlement over its use of pirated copies. Meta's internal presentations cite that ruling directly as the rationale for shifting from datasets sourced from pirate repositories like Anna's Archive and LibGen toward a physical scanning program.

**「Impact」** The documents show a copyright ruling against piracy has pushed the largest AI companies into legal mass acquisition and destruction of books, turning physical book supply and scanning capacity into competitive bottlenecks for training data.

<details><summary>References</summary>
<ul>
<li>Inside the AI Industry&#x27;s Book-Shredding Pipeline After Bartz v. Anthropic</li>
<li>The Bartz v. Anthropic Settlement: Understanding America&#x27;s Largest Copyright Settlement - Kluwer Law International Blogs Overview</li>
<li>Meta’s Project Vellum eyed 1M books in two weeks, Politico reports</li>

</ul>
</details>

**Tags**: `#AI training data`, `#copyright litigation`, `#Meta`, `#AI industry competition`, `#court documents`

---

<a id="item-ai-industry-10"></a>
### [北大推出自主优化领域科研系统](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652748782&amp;idx=3&amp;sn=d970150fd3f9a9f4c5312ec25b1e79da) ⭐️ 6.0/10

北京大学推出了一套面向优化领域的全自动自主科研系统，据称无需人工"喂题"即可自主推进优化问题的发现与优化流程。该系统由北大团队开发，被定位为前沿自主科研系统的探索性工作，代表学术界在 agentic AI 用于科学研究方向上的最新尝试。目前公开信息有限，具体性能指标、基准测试结果及论文细节尚未在所提供材料中给出。

rss · 新智元 · Dec 14, 16:43

**「AI-driven scientific discovery trend」** Autonomous research agents have become an active area of academic AI work, with institutions developing systems that discover scientific knowledge from data with minimal human intervention — for example, Peking University's AI-Newton system, reported in November 2025, which autonomously detects fundamental physics laws from experimental data. More recently, in November 2026, analysis emerged of Colombo, described as a Peking University "frontier-to-frontier" autoresearch system built for oracle-based optimization, indicating the university's continued investment in agentic research systems aimed at the optimization domain specifically. These efforts sit alongside a broader industry push toward agentic AI applied to scientific discovery.

**「Autonomous research agents gain another research-lab backer」** The Peking University system adds an academic data point showing autonomous agents now targeting optimization-domain discovery end to end, joining Google's pivot toward agentic AI for scientific research and the broader agentic orchestration trend in which AI agents coordinate scientific workflows, tools, and experiments to plan and execute research. Together these signal that autonomous research agents are moving from industry demos into concrete optimization-research deployments.

<details><summary>References</summary>
<ul>
<li><a href="https://zhichai.net/en/topic/178637232">Colombo: Peking University&#x27;s Self-Organizing AI Research ...</a></li>
<li><a href="https://newsen.pku.edu.cn/news_events/news/research/15329.html">PKU Research Team Makes AI System that Autonomously Detects ...</a></li>
<li><a href="https://www.mckinsey.com/~/media/mckinsey/business+functions/mckinsey+digital/our+insights/the+top+trends+in+tech+2026/mckinsey+technology+trends+outlook+2026_vf.pdf">Technology Trends Outlook 2026</a></li>
<li><a href="https://headlinesbriefing.com/dev/mit-tech-review-ai/google-pivots-to-agentic-ai-for-scientific-research-81cd0320">Google pivots to agentic AI for scientific research</a></li>

</ul>
</details>

**Tags**: `#AI research systems`, `#agentic AI`, `#autonomous research`, `#Peking University`, `#AI for science`

---

<a id="item-ai-industry-11"></a>
### [Open-model roundup: DeepSeek, Qwen 4, Kimi K3.1 Pro](https://www.interconnects.ai/p/latest-open-artifacts-26-new-deepseek) ⭐️ 5.0/10

Interconnects' newsletter "Latest open artifacts \(\#26\)", published 14 December 2026 by Florian Brand, flags a cluster of open-model releases including a new DeepSeek model, Qwen 4, and Kimi K3.1 Pro, alongside Inkling-Small and Amazon Ergo, which it frames as moves on the American frontier as well. The item is described as occurring amid regulatory uncertainty around open models, though the supplied content is only a fragment and provides no benchmarks, release dates, pricing, or competitive detail for any of the named models. No community comments are available for this item. Because the source lacks specifics, the significance of these releases cannot be assessed from this evidence alone, and the named models should be treated as announced rather than substantiated by performance data here.

rss · Interconnects · Dec 14, 21:46

**「Industry Context」** Interconnects publishes a weekly "open artifacts" roundup tracking open-weight model releases from frontier and Chinese labs, a format that has run to at least 26 issues as of December 14, 2026. Open-model releases from DeepSeek, Qwen \(Alibaba\), and Kimi \(Moonshot AI\) have become a regular competitive signal in the industry, though the term "open AI model" spans varying levels of openness around weights, code, data, and licensing terms. The 2026 release calendar has already included DeepSeek V4.1 and V4 alongside Kimi K3.1 Pro, whose launch highlights upgraded coding, 3D modeling, and agentic capabilities.

**「Competitive pressure on Western frontier labs」** The convergence of major open-weight releases from both Chinese labs \(DeepSeek, Qwen 4, Kimi K3.1 Pro\) and American frontier players \(Inkling-Small, Amazon Ergo\) within a single week intensifies competitive pressure on closed-model providers, as buyers can now evaluate a wider range of open alternatives against proprietary offerings. This density of releases, occurring amid noted regulatory uncertainty around open-models, suggests that the open-model ecosystem is maturing rapidly enough that regulatory frameworks will need to catch up before they can effectively shape deployment decisions.

<details><summary>References</summary>
<ul>
<li><a href="https://www.kimi.ai/">Kimi AI Official Site | K 3 . 1 Pro Launches with Upgraded Coding...</a></li>
<li><a href="https://www.deepseek.com/">DeepSeek | 深度求索</a></li>
<li><a href="https://www.pouyam.com/guides/open-ai-models-2026-deepseek-qwen-kimi-explained">Open AI Models in 2026: DeepSeek , Qwen and Kimi</a></li>
<li><a href="https://www.pouyam.com/guides/open-ai-models-2026-deepseek-qwen-kimi-explained">Open AI Models in 2026: DeepSeek , Qwen and Kimi</a></li>
<li><a href="https://shattered.io/open-weight-vs-open-source-ai-4-models-4-licenses-kimi-mistral-qwen-deepseek-2026/">Open Weight vs Open Source AI : 4 Models , 4 Licenses</a></li>

</ul>
</details>

**Tags**: `#open-models`, `#model-release`, `#DeepSeek`, `#Qwen`, `#AI-regulation`

---

<a id="item-ai-industry-12"></a>
### [Doctors Paid $500/Hour to Build AI Clones for Pharma Research](https://www.technologyreview.com/2026/12/14/1152751/doctors-are-getting-paid-500-an-hour-to-create-ai-clones-of-themselves/) ⭐️ 5.0/10

MIT Technology Review reports that a wave of startups is paying doctors approximately $500 per hour to create AI clones of themselves, which drug companies can then interview instead of the real physicians. The pitch is a cheaper and faster alternative to conventional pharma market research, an industry in which drug companies pay billions of dollars each year to doctors to understand their prescribing behavior. The article frames this as an emerging market for synthetic AI avatars applied to healthcare market research, though the excerpt does not name the startups involved or size the market.

rss · MIT Technology Review · Dec 14, 18:00

**「Pharma's physician market-research spend」** Drug companies spend billions of dollars each year paying doctors for market research to understand their prescribing decisions, a well-established practice that these startups aim to displace with cheaper, faster AI-clone interviews. Reports indicate pharma pays up to $2 million yearly for AI clones of physicians, though research has surfaced accuracy gaps that leave individual-insight questions unresolved.

**「Implication: a priced market for synthetic physician personas」** The $500-per-hour rate attaches a concrete price to licensing a physician's synthetic persona, suggesting AI-avatar services could commoditize expert access in pharma research while raising questions about who owns and controls a doctor's digital likeness.

<details><summary>References</summary>
<ul>
<li><a href="https://www.technologyreview.com/2026/12/14/1152751/doctors-are-getting-paid-500-an-hour-to-create-ai-clones-of-themselves/">Doctors are getting paid $500 an hour to create AI clones of ...</a></li>
<li><a href="https://finance.yahoo.com/healthcare/articles/doctors-earning-500-hour-train-181230201.html?fr=sycsrp_catchall">Doctors Are Earning $500 an Hour to Train AI Versions of ...</a></li>

</ul>
</details>

**Tags**: `#AI avatars`, `#healthcare AI`, `#synthetic data`, `#AI startups`, `#market research`

---

<a id="item-ai-industry-13"></a>
### [Chromatography for Rare Earths](https://www.chinatalk.media/p/manhattan-project-tech-for-rare-earths) ⭐️ 5.0/10

A ChinaTalk article by Aqib Zakaria, published December 14, 2026, asks whether chromatography techniques originating in the Manhattan Project could help the US break China's dominance in rare earth processing. The supplied source consists only of the headline "Can Manhattan Project tech help the US leapfrog China?" and an analysis summary, with no underlying data, named policies, or technical claims available to verify. The topic frames rare earths as a strategically important input for AI hardware supply chains and touches on US-China competition in industrial policy. No community comments were provided, and no concrete figures or evidence accompany the piece in the supplied content.

rss · ChinaTalk · Dec 14, 18:58

**「Rare earths and US supply-chain policy」** China dominates global rare earth mining and processing, giving it leverage over supplies of elements used in magnets, electronics, and AI hardware. In August 2025 the Trump administration framed its rare earth investments as a "Manhattan Project moment," with USA Rare Earth planning roughly 600 tons of magnet production in Oklahoma and officials weighing incentives to keep buyers from defaulting on cheaper Chinese products. The ChinaTalk piece asks whether Manhattan Project-era chromatography techniques could help the US leapfrog China's position in rare earth separation.

**「Impact」** If the article's thesis is substantiated, it would point to process-chemistry alternatives rather than new mines as a plausible route to easing the rare earth bottleneck constraining AI hardware supply chains.

<details><summary>References</summary>
<ul>
<li><a href="https://www.newindianexpress.com/world/2025/Aug/27/manhattan-project-moment-trump-admin-invests-in-us-rare-earths-in-push-to-break-chinas-grip">&#x27; Manhattan Project moment&#x27;: Trump admin invests in US rare earths ...</a></li>

</ul>
</details>

**Tags**: `#US-China competition`, `#rare earths`, `#supply chain`, `#AI infrastructure`, `#industrial policy`

---

<a id="item-ai-industry-14"></a>
### [Materials-AI startup MATARIA raises over 100M RMB in two months](https://www.leiphone.com/category/industrynews/MF1JsriRmRwVBtm9.html) ⭐️ 5.0/10

Chinese materials-AI startup 元材新界 \(MATARIA\) has completed a nearly 100M RMB seed+ round led jointly by CDH VGC and Youtu Capital, with Hengxu Capital and Kexi Capital following on and Pointstone Capital as exclusive financial advisor, according to Leiphone. The round comes less than two months after an October seed round of tens of millions of RMB from Junlian Capital and Xiaomiao Langcheng, bringing cumulative funding to over 100M RMB within roughly two months of founding. The company says it co-released the FrontierMat materials benchmark \(arXiv:2610.41162\) with research teams from Tsinghua, Peking University, USTC and other universities, on which its own cross-scale multi-material foundation model ranked first with 55.4 points versus 53.7 for GPT-6 Astra, with Claude Opus 5.5 and DeepSeek V4 Pro also participating; the model's score improved 18.7 points from its 36.7 open-source base. MATARIA reports partnerships with nearly 10 companies across aerospace, advanced manufacturing, composites and chemicals, with the aerospace segment reaching pilot-scale trials, and plans to ship a deployable cross-scale multi-material foundation model V1.0 and pilots in 3–5 industries within 18 months.

rss · Leiphone 雷递网 · Dec 14, 12:35

**「AI-for-materials funding heats up in China」** AI for materials science \(AI4M\) is an emerging vertical within the broader AI-for-science investment wave in China, where investors are backing teams that combine domain data, scientific computing and foundation models to shorten materials R&D cycles. Benchmarks specifically testing scientific and engineering reasoning have become a common way for such startups to demonstrate capability against general-purpose frontier models.

**「Signal for domain-specific model bets」** The back-to-back seed rounds and a self-reported benchmark win over leading general models indicate investor appetite for specialized materials foundation models in China, though the benchmark results remain unverified and the company is still at seed stage with pilot-scale deployments.

**Tags**: `#AI for science`, `#materials AI`, `#seed funding`, `#China AI startup`, `#model benchmark`

---