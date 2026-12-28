---
layout: default
title: "Horizon Summary: 2026-12-28 (EN)"
date: 2026-12-28
lang: en
---

> From 26 items, 11 important content pieces were selected

---

**AI Security & Safety**
1. [Claude Desktop ships encrypted binary with server-controlled decryption](#item-ai-security-1) ⭐️ 7.0/10
2. [SAFE AI Act criticized in policy blog post](#item-ai-security-2) ⭐️ 6.0/10
3. [DARPA 'DISCO' Program Targets Human Behavior Modeling](#item-ai-security-3) ⭐️ 4.0/10

**AI & Society**
1. [HN Debates AI Access Concentration in Corporations](#item-ai-society-1) ⭐️ 6.0/10
2. [Coding Agents Lower Willison's Tolerance for Tech Debt](#item-ai-society-2) ⭐️ 5.0/10
3. [AI Agents Drive Home 3D Printing, Called Vibe Printing](#item-ai-society-3) ⭐️ 5.0/10

**AI Industry**
1. [Nvidia AI chips take 6–9% of global EUV capacity](#item-ai-industry-1) ⭐️ 7.0/10
2. [OpenAI claims full strong BSD conjecture proof](#item-ai-industry-2) ⭐️ 6.0/10
3. [Claude revenue growth may slow sharply as bills come due](#item-ai-industry-3) ⭐️ 6.0/10
4. [DeepMind adds cryptanalysis safeguards to Gemini](#item-ai-industry-4) ⭐️ 6.0/10
5. [Anthropic Adds Claude-Powered Widget Builder in Beta](#item-ai-industry-5) ⭐️ 5.0/10

---

## AI Security & Safety

<a id="item-ai-security-1"></a>
### [Claude Desktop ships encrypted binary with server-controlled decryption](https://twitter.com/addyosmani/status/2137276318526148657) ⭐️ 7.0/10

A Hacker News discussion claims an Anthropic engineer confirmed that Claude Desktop shipped a 255KB encrypted binary \(resources/umber-finch.bin\) containing ciphertexts but no local decryption key. According to the thread, if Anthropic enabled a server-side gate, the client received the decryption key via a /device\_check\_token request and then returned another encrypted report to Anthropic, which would prevent users from inspecting the transmitted data even through network traffic capture. The primary evidence cited is a single tweet thread, and commenters note it remains unconfirmed whether any data actually reported was malicious, so the "trojan" characterization is not independently verified. The episode raises transparency concerns about embedded, remotely enabled components in AI desktop tools whose behavior cannot be audited locally.

hackernews · stefan\_ · Dec 28, 10:32 · [Discussion](https://news.ycombinator.com/item?id=51080837)

**「Context」** Claude Desktop shipped an encrypted 255,597-byte file, resources/umber-finch.bin, that reverse engineers working under the LiteLoaderCC project unpacked and traced to a server-side-triggered device check. When enabled per account, the module received a decryption key from Anthropic and produced a 136-field report sent back to the company, after which Anthropic disabled the hidden 'umber-finch' check.

**「Impact on Claude Desktop users」** Claude Desktop users cannot verify what data the client sends to Anthropic when such a gate is enabled, since both the payload's behavior and the reporting channel are controlled server-side and encrypted.

**「Community reaction」** Commenters focused on the design itself — server-issued decryption keys plus encrypted exfiltration making inspection impossible — while acknowledging the actual payload may not be malicious. Others broadened the concern to AI coding agents generally, arguing that any harness connected to a third-party inference provider effectively grants that provider a remote shell on the user's machine.

<details><summary>References</summary>
<ul>
<li>Anthropic disables hidden Claude Desktop &#x27;umber-finch&#x27; device check | MLQ.ai</li>
<li>Anthropic Disables Hidden Claude Device Check — Chip Dispatch</li>
<li>Claude Desktop device check — hidden Umber Finch… | AI/TLDR</li>

</ul>
</details>

**Tags**: `#ai-tool-security`, `#embedded-monitoring`, `#claude-desktop`, `#data-exfiltration`, `#transparency`

---

<a id="item-ai-security-2"></a>
### [SAFE AI Act criticized in policy blog post](https://disesdi.substack.com/p/how-not-to-regulate-ai-i-read-the) ⭐️ 6.0/10

A December 27, 2026 Substack post by Disesdi Shoshana Cox, who says she contributed technical requirements to the EU AI Act, argues against the proposed Safe and Accountable Federal Evaluations of Artificial Intelligence \(SAFE AI\) Act. The author claims that AI "guardrails" are technically ineffective — citing what she describes as a 2026 NIST mathematical proof that AI can only be monitored, not secured — and that the bill's provisions, including continuous on-site government examination of frontier model developers under Section 2\(a\) Findings 5 and 6, would criminalize access to scientific information and local model fine-tuning while serving regulatory capture by major AI labs. She further contends that enforcement would rely on surveillance carried out by the labs themselves, and that the bill's disclosure requirements mirror unverified media narratives about agentic cyber risk. The post is an opinion and advocacy piece that also promotes the author's companies, papers, and a $10,000 AI policy report, and its factual claims about the bill's text and NIST's work are not independently verified in the source.

rss · Angles of Attack · Dec 27, 21:22

**「Context on the SAFE AI Act」** The SAFE AI Act \(Safe and Accountable Federal Evaluations of Artificial Intelligence\) is a bipartisan discussion draft first outlined on 19 November 2026 by Reps. Sara Jacobs \(D-CA\), Celeste Maloy \(R-UT\), and Don Beyer \(D-VA\), proposing federal safety requirements and independent examination of frontier AI models. Its findings argue that periodic inspection alone cannot verify safety-framework adherence because frontier model training and modification are continuous and largely invisible to outside observers, which the bill uses to justify continuous on-site examination, transparency into AI R&D, and bounded emergency authority. The blog post being analyzed is an opinion critique by an author who says she contributed technical requirements to the EU AI Act and has written papers arguing that AI guardrails are ineffective.

**「Practical consequence」** For AI developers and policymakers weighing the SAFE AI Act, the post's core practical claim — consistent with secondary summaries of a NIST mathematical proof that AI systems cannot be secured once and for all — is that any compliance regime built on one-time guardrail requirements would be technically ineffective, shifting the real burden toward continuous monitoring and updates.

<details><summary>References</summary>
<ul>
<li><a href="https://www.deseret.com/politics/2026/12/02/jacobs-maloy-beyer-address-ai-safety-legislation/">SAFE AI Act draft seeks guardrails for AI development – Deseret News</a></li>
<li><a href="https://itdoeswhatnow.com/m/2026-12-02-house-members-release-a-draft-bill-for-federal-oversight-of-frontier-ai/">House members release a draft bill for federal oversight of frontier AI ...</a></li>
<li><a href="https://www.centerconsulting.com/ai-library/milestones/2026-safe-ai-act-outline">Reps. Jacobs, Maloy and Beyer release an outline of the SAFE AI Act ...</a></li>
<li><a href="https://automush.com/en/news/nist-proof-ai-security-continuous-update/">NIST : Mathematical proof against one-time AI security</a></li>

</ul>
</details>

**Tags**: `#AI governance`, `#AI regulation`, `#AI legislation`, `#guardrails`, `#agentic AI risk`

---

<a id="item-ai-security-3"></a>
### [DARPA 'DISCO' Program Targets Human Behavior Modeling](https://sociable.co/military-technology/darpa-disco-program-model-human-behavior-decision-making/) ⭐️ 4.0/10

The Sociable published a brief teaser, dated 2026-12-27, stating that DARPA's 'DISCO' program seeks to model human behavior and decision making, framing it as part of a decades-long agenda to track, trace, monitor, and decode human behavior. The excerpt contrasts the US Army's guidance to warfighters about minimizing digital footprints with governments and large technology companies requiring users to expand theirs to access digital goods and services. No technical details about the program are provided: the item names no AI system, no funding figures, no timeline, no performers, and no concrete mechanisms, and the analysis accompanying the item notes it is largely editorial perspective rather than substantive reporting. It also does not establish that AI is the primary subject of the program, though behavioral modeling plausibly involves AI techniques.

rss · The Sociable · Dec 27, 12:36

**「Background」** DARPA's Digital Intelligence for Safeguarding Cognitive OPSEC \(DISCO\) program is a US Defense Advanced Research Projects Agency effort that seeks to develop breakthrough computational models of human behavior, decision making, and reasoning processes to support operational security. According to the program description, these models are intended to anticipate and mitigate cognitive and behavioral threats to OPSEC affecting U.S. military personnel, critical technologies, and the Defense Industrial Base. The Sociable article frames DISCO within a broader decades-long agenda of tracking and decoding human behavior, and contrasts it with the U.S. Army's guidance that warfighters minimize their digital footprints.

<details><summary>References</summary>
<ul>
<li><a href="https://sociable.co/military-technology/darpa-disco-program-model-human-behavior-decision-making/">DARPA ‘DISCO’ program seeks to model human behavior, decision ...</a></li>
<li><a href="https://govtribe.com/file/government-file/darpasn2725-darpa-sn-27-25-dot-pdf">Digital Intelligence for Safeguarding Cognitive OPSEC (DISCO ...</a></li>

</ul>
</details>

**Tags**: `#DARPA`, `#human behavior modeling`, `#military AI`, `#AI governance`

---

## AI & Society

<a id="item-ai-society-1"></a>
### [HN Debates AI Access Concentration in Corporations](https://joshstrange.com/2026/12/27/pulling-up-the-ladder-locking-down-the-future/) ⭐️ 6.0/10

A blog post by joshstrange titled "Pulling up the ladder, locking down the future" drew substantial attention on Hacker News, receiving 1222 points and 548 comments, arguing that access to capable AI is being concentrated within a handful of corporations and that open models are being locked down. Commenters raised concrete concerns about research access, including a widely shared screenshot of mathematician Terence Tao querying an open model, with one commenter worrying that people outside the right departments at a few American companies may lose the ability to do research. Others pushed back, with commenter skybrian arguing that equality is the wrong goal and that independence — being able to switch away from any single AI lab's rules — is more achievable, noting that labs cannot ban pre-training itself. The author, joshstrange, engaged directly in the thread and said he cut material including a section arguing frontier models belong in the public domain. Because the item consists of a blog post and comment discussion rather than documented evidence, its claims about concentration of AI access remain argumentative rather than demonstrated.

hackernews · joshstrange · Dec 27, 23:02 · [Discussion](https://news.ycombinator.com/item?id=51074546)

**「Context」** Josh Strange's essay, published December 27, 2026, argues that frontier AI developers are restricting who can use their latest models — including for building competing systems — under the banner of safety. That concern sits within a documented broader trend: in July 2026 CNBC reported the Trump administration was moving to control who gets access to frontier models, and recent reporting notes AI companies limiting model access through restricted partnerships. Stanford HAI's 2026 AI Index provides background on the state of frontier model development, while the essay itself circulated widely on Hacker News, drawing 1,222 points and 548 comments.

**「Suggested angle」** Frame the story as a debate over what the right goal is for AI access: commenters split between those who see concentration of tooling among a few corporations as a threat to independent research and those who argue the practical fix is portability rather than equality. The Terence Tao screenshot gives a concrete, human entry point into an otherwise abstract argument.

<details><summary>References</summary>
<ul>
<li>Pulling Up the Ladder, Locking Down the Future · Josh Strange</li>
<li><a href="https://hai.stanford.edu/ai-index/2026-ai-index-report">The 2026 AI Index Report - Stanford HAI</a></li>
<li><a href="https://www.cnbc.com/2026/07/17/white-house-ai-access-anthropic-openai.html">The White House is dictating access to frontier AI models ...</a></li>
<li><a href="https://www.business-standard.com/technology/tech-news/ai-frontier-model-access-openai-voyager-anthropic-gatekeeping-126122200845_1.html">AI companies are limiting model access: Is frontier AI ...</a></li>

</ul>
</details>

**Tags**: `#AI access inequality`, `#open models`, `#AI concentration of power`, `#cultural response to AI`, `#tech criticism`

---

<a id="item-ai-society-2"></a>
### [Coding Agents Lower Willison's Tolerance for Tech Debt](https://simonwillison.net/2026/Dec/27/hn-51072289/) ⭐️ 5.0/10

In a Hacker News comment on an interview with Colin Percival \(posted December 27, 2026\), Simon Willison writes that since he started using coding agents heavily, his tolerance for technical debt has dropped sharply. He explains that taking on technical debt used to be a deliberate trade-off: short-term development speed in exchange for paying the debt down later. With agents, he says, tasks like restructuring a method into a new class and updating the tests, docs, and call sites are now just a prompt that can run as a side task, with the results reviewable minutes later. The account is a first-hand observation from a prominent practitioner, offered without supporting data or examples, and no community comments were available to corroborate or dispute it.

rss · Simon Willison · Dec 27, 18:05

**「Context」** The item is a Hacker News comment by Simon Willison on an interview with Tarsnap founder Colin Percival, which itself centers on security disclosure and keeping software small rather than on AI tooling. The interview thread drew 44 points and 11 comments on Hacker News, and Willison's remark is a side observation posted within that discussion. It matters because it describes how one widely followed practitioner says his own engineering habits changed after adopting coding agents, even though the surrounding conversation was about a different topic.

**「Angle」** Frame this as a concrete example of how coding agents change developer incentives — by making refactoring cheap and fast, they remove the cost calculation that once justified accumulating technical debt. Note that it remains a single uncorroborated practitioner account rather than measured evidence.

<details><summary>References</summary>
<ul>
<li><a href="https://www.saasmag.com/you-cant-force-people-to-fix-things-colin-percival-tarsnap/">Colin Percival on Disclosure, Tarsnap and Staying Small</a></li>
<li><a href="https://hn.today/s/you-cant-force-people-to-fix-things-an-interview-with-colin-percival">You Can&#x27;t Force People to Fix Things: An Interview with Colin ...</a></li>
<li><a href="https://news.ycombinator.com/item?id=51035138">You Can&#x27;t Force People to Fix Things: An Interview with Colin ...</a></li>

</ul>
</details>

**Tags**: `#coding-agents`, `#software-engineering`, `#technical-debt`, `#developer-behavior`

---

<a id="item-ai-society-3"></a>
### [AI Agents Drive Home 3D Printing, Called Vibe Printing](https://www.wired.com/story/expired-tired-wired-ai-home-manufacturing/) ⭐️ 5.0/10

Wired profiles Andrew Imm, a senior software engineering manager at Vercel, who uses AI tools such as ChatGPT and Claude Code alongside Autodesk Fusion and a roughly $1,300 Bambu H2S 3D printer to design and produce household objects at home — a workflow he calls "vibe printing." Over seven months, Imm says AI models improved enough to generate full CAD designs from text prompts, culminating in a custom tool, cli-cad, that converts AI-written Python scripts into printable 3D models with almost no human involvement; he made about 20 ghost keychains for his kid's kindergarten class this way. The article cites supporting examples — OpenAI employees using Astra to design an electronic device, a design studio's AI-configured 3D-printed lamp, and a forthcoming MIT CSAIL paper on AI-generated robotic-hand designs — but the broader trend rests largely on Imm's account, social media posts, and dozens of GitHub projects, with no adoption data. The piece also notes open questions: only around 1 percent of US households own a 3D printer \(per years-old estimates\), most printing filament still comes from China, and whether the practice is environmentally better remains unclear.

rss · Wired AI · Dec 27, 19:00

**「Context: Home 3D Printing's Long-Stalled Promise」** Bringing manufacturing into the home has been a promise of 3D printing since the MakerBot era roughly a decade ago, but adoption stalled: by older estimates only about 1 percent of US households owned a printer, and most users were limited to existing templates because designing custom objects demanded CAD skills few people had. The article argues that text-to-CAD improvements from OpenAI and Anthropic models, plus AI agents that can drive software like Autodesk Fusion, have lowered that barrier over the past year, at a moment when US tariffs and import costs have made domestically made goods harder to find — nearly every dollar Americans spent on new toys and games last year went to imports, according to government trade figures cited in the piece. A forthcoming MIT CSAIL paper described in the article points to the same direction, turning natural-language instructions into fabrication-ready designs in under half an hour.

**「Anecdote vs. Evidence」** Frame the story as a vivid but unproven shift: a real, well-documented workflow where AI removes the hardest part of 3D printing \(custom design\), set against the fact that the article offers no data that this is becoming a broad movement. The honest hook is the gap between one maker's experience and claims about a coming manufacturing renaissance.

<details><summary>References</summary>
<ul>
<li>Vibe Printing Is the Future of Manufacturing | WIRED</li>

</ul>
</details>

**Tags**: `#AI-assisted creativity`, `#3D printing`, `#human behavior`, `#consumer technology`, `#speculative trends`

---

## AI Industry

<a id="item-ai-industry-1"></a>
### [Nvidia AI chips take 6–9% of global EUV capacity](https://epoch.ai/data-insights/nvidia-euv-capacity-share) ⭐️ 7.0/10

Epoch AI data shows that Nvidia's AI chips now consume 6–9% of the world's extreme-ultraviolet \(EUV\) lithography capacity, up from roughly 1% in 2023, according to an analysis published December 27, 2026. The same data indicates that about 50% of global EUV output is tied to high-bandwidth memory \(HBM\) manufacturing for AI datacenters, meaning half of the leading-edge lithography supply serves AI infrastructure rather than consumer devices. EUV lithography, supplied solely by Dutch equipment maker ASML, is the process used to mass-produce the highest-precision chips. The figures quantify how quickly AI workloads are absorbing constrained leading-edge semiconductor manufacturing capacity, and the item drew discussion on Hacker News about single-source supply-chain vulnerability and barriers to entry for startups that historically relied on commodity hardware.

hackernews · acossta · Dec 27, 21:29 · [Discussion](https://news.ycombinator.com/item?id=51073598)

**「EUV lithography and HBM as AI's capacity bottleneck」** Extreme ultraviolet \(EUV\) lithography, supplied solely by ASML, is the process used to mass-produce the most advanced processors, making it a single-source chokepoint for leading-edge chip manufacturing. Demand context: HBM's share of AI chip bill-of-materials rose from 52% to 63% in 18 months and HBM spending tripled from $12B to $32B, reflecting AI datacenters' outsized pull on advanced memory, while Nvidia has booked a large share of current fab capacity for years ahead, leaving competitors to bid for the small remaining pool or build their own fabs.

**「AI now absorbs a large and fast-growing slice of leading-edge chipmaking」** Because EUV supply depends on a single vendor and roughly half of its output now goes to HBM for AI datacenters, compute availability is increasingly gated by a narrow, capital-intensive chokepoint rather than by chip design capacity alone.

<details><summary>References</summary>
<ul>
<li><a href="https://news.ycombinator.com/item?id=51073598">Nvidia &#x27;s AI chips use 6 – 9 % of world EUV capacity , up... | Hacker News</a></li>
<li><a href="https://thebytedive.com/ai/ai-memory-bottleneck-hbm-sk-hynix-trillion/">AI Memory Bottleneck HBM : The 3-Way Race Re-Opens</a></li>

</ul>
</details>

**Tags**: `#semiconductor supply chain`, `#compute infrastructure`, `#AI hardware`, `#EUV lithography`, `#HBM`

---

<a id="item-ai-industry-2"></a>
### [OpenAI claims full strong BSD conjecture proof](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652752812&amp;idx=1&amp;sn=e4b4baf8d4f0c992883bf64cbeb24fdd) ⭐️ 6.0/10

OpenAI pushed six mathematics manuscripts to GitHub, which president Greg Brockman described as a breakthrough on the complete strong BSD conjecture, one of the seven Millennium Prize Problems. Following four papers on December 19 that established the rank and Sha group finiteness \(the weak BSD conjecture, the prerequisite for the million-dollar prize\) but left the leading coefficient c open, a December 25 manuscript filled in that coefficient — locking in periods, real periods, Sha group order, local L-values and torsion order — and extended the result from elliptic curves to abelian varieties over arbitrary number fields. To handle the unsolved global extension problem in higher-dimensional abelian varieties, an unnamed internal OpenAI model reportedly constructed a four-part "Synthetic Arithmetic Cohomology" toolchain that routes around the obstruction via a local disk near s=1, fixing the leading coefficient c using arithmetic volume ratios for magnitude and Euler logarithms for sign. Verification status is mixed: MIT mathematician Andrew Sutherland previously ran 2.266 million lines of Lean formalization code with 48 checks, but that covered only the weak BSD result from six days earlier, while the eight strong-BSD manuscripts remain marked "unverified" and have not undergone peer review, leaving final judgment with human mathematicians. The source also lists a rapid sequence of claimed results over 21 days: exotic four-dimensional spheres \(December 4\), Beal's conjecture and Fermat's Last Theorem \(December 14\), weak BSD \(December 19\), and the complete strong BSD conjecture \(December 25\).

rss · 新智元 · Dec 27, 20:59

**「Context: AI math proofs and the BSD conjecture」** The Birch and Swinnerton-Dyer \(BSD\) conjecture is one of the seven Clay Mathematics Institute Millennium Prize Problems, and formalizing such results in the Lean proof assistant has become a benchmark for AI systems' mathematical reasoning. OpenAI has been publishing a rapid series of GitHub manuscripts, with MIT mathematician Andrew Sutherland independently running 48 kernel checks across 6 files covering the weak BSD proof, which consists of 19,775 Lean 4 modules and 2,266,284 lines of code above Mathlib \(December 20, 2026\). However, the manuscript has not undergone peer review and the Clay Institute still lists the problem as unsolved, so formal verification of code correctness does not yet establish the result as accepted mathematics.

**「验证缺口决定行业影响」** The claim — still marked as unchecked and lacking peer review — would intensify the AI research race between OpenAI and DeepMind, which in May 2026 was reported to have solved nine Erdős problems, making research-grade AI-generated proofs a competitive battleground rather than a one-off demonstration; until independent verification of both the formal statements and the proofs, the concrete industry consequence is heightened pressure on all labs to publish auditable, formally checked results.

<details><summary>References</summary>
<ul>
<li><a href="https://math.mit.edu/~drew/openai-bsd/">Verification files for Lean proofs of the weak Birch and ...</a></li>
<li><a href="https://latent.tokyo/en/articles/2026-12-21-openai-bsd-rank-lean">OpenAI claims a proof of the BSD rank conjecture. An MIT ...</a></li>
<li><a href="https://xerj.org/science/openai-bsd-lean-proof">OpenAI BSD Lean 4 proof 2026: 48 kernel checks verified</a></li>
<li><a href="https://www.techtimes.com/articles/317447/20260530/ai-math-proof-milestone-deepmind-cracks-9-erds-problems-magnetar-confirmed.htm">AI Math Proof Milestone: DeepMind Cracks 9 Erdős Problems ...</a></li>

</ul>
</details>

**Tags**: `#OpenAI`, `#AI科研能力`, `#数学推理`, `#形式化验证`, `#模型能力`

---

<a id="item-ai-industry-3"></a>
### [Claude revenue growth may slow sharply as bills come due](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652752644&amp;idx=2&amp;sn=d9652b9d7f9541ccb35af68e019d5765) ⭐️ 6.0/10

A 新智元 analysis dated December 27, 2026 argues that Anthropic's Claude could see revenue growth decelerate from 47% to 14%, even as the company still faces what the headline describes as a "9000亿" \(roughly 900 billion\) financial commitment outstanding — read as major infrastructure or compute-related obligations. The item concerns Anthropic, one of the leading AI companies, and frames the growth slowdown against fixed long-term spending commitments that must be paid regardless of revenue trajectory. However, only the headline is available here: no body text, methodology, reporting period, currency, or underlying data is supplied, so the 47% and 14% figures cannot be confirmed as reported financial results versus the author's own projections, and the "9000亿" figure is ambiguous as to currency and what obligation it refers to. Readers should treat these numbers as an analyst's claim pending verification against Anthropic's disclosed financials.

rss · 新智元 · Dec 27, 15:00

**「Anthropic's compute bills ahead of its IPO」** Anthropic, the maker of the Claude assistant, has disclosed large-scale compute commitments in its public S-1 filing, reported at $895.4 billion split across several categories, as it races to expand infrastructure capacity ahead of a major IPO. Meanwhile, quarterly revenue growth has decelerated from around 47 percent, and Reuters reported that Anthropic flagged new risks to the computing capacity underpinning its expansion, raising investor questions about the balance between growth spending and returns in the AI sector.

**「Compute commitments outpace revenue」** Because Anthropic's compute and infrastructure commitments have reached roughly $895.4 billion as of November 2026 — including a $200 billion Google Cloud deal over five years and an $11.6 billion Akamai cloud contract over seven years — a sharp slowdown in Claude's revenue growth would pressure the company to fund multi-year fixed obligations from a decelerating top line, a dynamic that raises the stakes on utilization and pricing discipline across the AI lab's expansion economics.

<details><summary>References</summary>
<ul>
<li><a href="https://www.msn.com/en-us/money/companies/anthropic-revenue-growth-slows-compute-financing-risks-mount-ahead-of-ipo/ar-AA2gCnFL">Anthropic revenue growth slows , compute financing risks mount...</a></li>
<li><a href="https://techthoughtleaders.io/anthropic-895-billion-compute-commitments-revenue-growth/">Anthropic &#x27;s Revenue Growth Halved. Compute Grew Faster</a></li>
<li><a href="https://slicast.com/article/1brmilg">Anthropic &#x27;s $34.9 billion compute deal with… · Slicast</a></li>
<li><a href="https://www.readsignal.io/article/akamai-anthropic-11-billion-cloud-infrastructure-deal-2026">Anthropic &#x27;s $11.6B Akamai Cloud Deal Explained | Signal</a></li>
<li><a href="https://www.vectrel.ai/blog/anthropic-google-200b-ai-compute-concentration">Anthropic &#x27;s $200 Billion Google Cloud Deal : Two AI Labs... | Vectrel</a></li>

</ul>
</details>

**Tags**: `#anthropic`, `#revenue-growth`, `#compute-infrastructure`, `#competitive-dynamics`, `#financials`

---

<a id="item-ai-industry-4"></a>
### [DeepMind adds cryptanalysis safeguards to Gemini](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/) ⭐️ 6.0/10

Google DeepMind announced it is updating its Generative AI Prohibited Use Policy to explicitly ban using its models to reduce the security of widely used cryptography, following extensive discussions with defenders and engagement with the U.S. government. The change responds to a December 2 advisory from the National Security Agency, Cybersecurity and Infrastructure Security Agency, and Office of the National Cyber Director urging accelerated migration to post-quantum encryption, an effort Google DeepMind joined alongside seven other AI labs and internet companies in a public pledge. In line with the policy update, DeepMind has begun rolling out safeguards on its latest Gemini models, presently Carbon and Neon, intended to prevent the models from breaking widely used cryptographic schemes, weakening hardness assumptions underlying cryptography, or reducing the gap between computational complexity classes in ways that impact cryptography. DeepMind says it took care to limit the impact on defensive security work — such as porting code to post-quantum cryptography and performing security reviews — as well as education and scientific research, and expects the guardrails to affect only a limited number of very specific requests. The company acknowledged that AI-based guardrails for dual-use operations like cryptanalysis can occasionally cause unnecessary refusals and said it is continuously refining the safeguards to reduce false positives.

rss · Google DeepMind Blog · Dec 27, 22:50

**「Why cryptanalysis safeguards emerged now」** Modern cryptography secures private communications, financial systems, software updates, and cloud infrastructure, but recent cryptanalytic progress indicates that some widespread schemes are less secure than previously thought against attackers using AI or quantum computers, with AI rapidly accelerating that risk. Post-quantum encryption migration has become a coordinated government-industry priority, with the NSA, CISA, and ONCD advisory and a multi-company pledge representing the current policy push, and DeepMind's new restrictions follow its existing prohibitions on cyberattacks and CBNR misuse.

**「A new category of model guardrail」** The move establishes frontier-model restrictions aimed at protecting the underlying mathematical hardness of public cryptography itself — not just applied misuse — setting a precedent for how AI labs translate government security guidance into enforceable product policy.

**Tags**: `#ai-safety`, `#cryptanalysis`, `#post-quantum-encryption`, `#government-policy`, `#google-deepmind`

---

<a id="item-ai-industry-5"></a>
### [Anthropic Adds Claude-Powered Widget Builder in Beta](https://www.wired.com/story/its-official-im-a-widget-guy-now-anthropic-claude/) ⭐️ 5.0/10

Anthropic launched a beta capability in December that extends its vibe-coding feature, Artifacts, to generate custom home-screen widgets on iOS and Android, available only on paid Claude plans starting at $20 per month. In a week of hands-on testing, Wired reviewer Reece Rogers found the process compelling but slow: a widget requested via the Claude mobile app took roughly 30 minutes to generate, and each request consumes usage limits. The reviewer successfully built widgets such as a YouTube latest-uploads display for four channels \(with one-tap plays in an extra-large format\), a Golden State Warriors ticket-deal tracker that pulled prices from Gametime and applied team colors unprompted, plus widgets for focus sessions, language vocabulary, daylight hours, newsletter headlines, and San Francisco fog. Limitations include support for only one connected app per widget, blocked access to sensitive apps such as Strava and MyFitnessPal, and cumulative usage-limit consumption; the feature remains in beta with acknowledged rough edges.

rss · Wired AI · Dec 27, 18:30

**「Claude's Artifacts and vibe coding」** Anthropic's Artifacts is a Claude feature that turns code-generating "vibe coding" into shareable, interactive outputs, and its beta now extends to home-screen widgets on iOS and Android that can also use connected apps. Widget generation sits behind Claude's paid plans starting at $20 a month, consistent with Anthropic's strategy of gating newer capabilities behind subscriptions as it competes with other frontier-model vendors. The capability arrives amid heavy industry hype around vibe coding this year, though reviewers note the first iteration is slow and rough-edged.

**「Consumer Push Extends Vibe Coding Beyond Code Editors」** The feature signals Anthropic pushing vibe coding from a developer-oriented tool into everyday consumer personalization, though its paywall, long generation times, and app-access restrictions keep it a niche premium capability for now.

<details><summary>References</summary>
<ul>
<li>What are artifacts and how do I use them? | Claude Help Center</li>
<li>Anthropic&#x27;s Claude App Offers Custom Widgets to Subscribers in Beta - Newsy Today</li>

</ul>
</details>

**Tags**: `#Anthropic Claude`, `#product feature`, `#vibe coding`, `#mobile AI`, `#consumer AI`

---