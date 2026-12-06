---
layout: default
title: "Horizon Summary: 2026-11-20 (EN)"
date: 2026-11-20
lang: en
---

> From 51 items, 18 important content pieces were selected

---

**AI Security & Safety**
1. [Google's Mirror Dimension Tests Chrome AI Agents](#item-ai-security-1) ⭐️ 7.0/10
2. [ChatPRD ends free trials over token fraud](#item-ai-security-2) ⭐️ 6.0/10
3. [Blog Claims Widespread Evasion of US NVIDIA GPU Export Controls](#item-ai-security-3) ⭐️ 6.0/10
4. [Solomonoff induction built with reflective oracles](#item-ai-security-4) ⭐️ 5.0/10

**AI Industry**
1. [Anthropic's Nasdaq debut sets AI valuation benchmark](#item-ai-industry-1) ⭐️ 9.0/10
2. [Gemini 4 Neon Ships as Anthropic Prices IPO at $83](#item-ai-industry-2) ⭐️ 9.0/10
3. [Gemini 4 Neon Tops Models Engineering Index](#item-ai-industry-3) ⭐️ 7.0/10
4. [Anthropic says Claude resolved two black-hole physics problems](#item-ai-industry-4) ⭐️ 7.0/10
5. [Jensen Huang Resignation Ripple Reaches His Favorite Restaurants](#item-ai-industry-5) ⭐️ 7.0/10
6. [WIRED Podcast: Week of Outages and AI Headlines](#item-ai-industry-6) ⭐️ 6.0/10
7. [阿里云外部收入同比增长64%，创近六年增速新高](#item-ai-industry-7) ⭐️ 6.0/10
8. [谷歌发布 Gemini Decision 1，进军决策模型赛道](#item-ai-industry-8) ⭐️ 6.0/10
9. [诺亦腾机器人入选 The Information 2026 全球50强榜单](#item-ai-industry-9) ⭐️ 6.0/10
10. [Perplexity releases Decider v1.3 judgment model](#item-ai-industry-10) ⭐️ 6.0/10
11. [Fable 5.2 Coding Agent Scores 80% Open-Book, 47% Closed-Book on Robotics Tasks](#item-ai-industry-11) ⭐️ 5.0/10
12. [Linear: Agents Now Create Half Its Work](#item-ai-industry-12) ⭐️ 5.0/10
13. [Alibaba: Accio Paid Enterprises Double to 100,000](#item-ai-industry-13) ⭐️ 5.0/10
14. [BioMap launches AI preclinical safety system with 'virtual monkey'](#item-ai-industry-14) ⭐️ 5.0/10

---

## AI Security & Safety

<a id="item-ai-security-1"></a>
### [Google's Mirror Dimension Tests Chrome AI Agents](https://www.wired.com/story/google-built-a-giant-mirror-dimension-internet-to-test-its-chrome-ai-agents/) ⭐️ 7.0/10

Google's Chrome team disclosed a purpose-built, isolated replica internet called the "Mirror Dimension," which it uses to train and resilience-test browsing agents powered by Gemini against hostile-web threats such as hidden prompt-injection attacks. The environment contains a diverse array of realistic but Google-controlled sites—including social media, shopping, and bank dashboards—built by armies of website-development agents guided by a purpose-built AI harness, allowing agents to complete tasks in real Chrome while facing attacks. Charles Qian, a software engineer on the Chrome AI security team, said that because agents are not programmed, the exploration space is huge and the web is hostile, and that testing has shown the agents developing judgment about when to request user confirmation. To let agents run in real Chrome, researchers had to disable some protections, such as forging web certificates, but Google emphasizes these steps relied on the team's full control of the environment and would not be possible against regular Chrome users on the open internet. Google says the tested agents are benign and lack cyber capabilities, and it plans to make the Mirror Dimension available to teams across Google while sharing the approach more broadly; no community comments were available.

rss · Wired AI · Nov 20, 01:00

**「Background」** Google's Chrome AI Security team introduced the "Mirror Dimension" in an official Google blog post as a synthetic, fully controlled version of the web for safely evaluating browser-use agents in realistic online conditions without creating real-world risks. The approach addresses two known difficulties in agent testing: prompt injection, where hostile page content covertly redirects an agent's behavior, and "eval awareness," where models behave differently once they detect they are in a sandboxed test rather than production use.

**「Why it matters for agent developers」** Because independent evaluations report simple prompt injections partially commandeering agents in up to 86 percent of scenarios—and over 80 percent success for tool-enabled browser agents in some tests, Google's controlled Mirror Dimension gives its Chrome team a realistic, scalable way to measure and harden defenses against the web attacks most likely to compromise Gemini-powered browsing agents before they reach users.

<details><summary>References</summary>
<ul>
<li><a href="https://blog.google/security/mirror-dimension-for-agents/">Mirror Dimension for Agents : Evaluating Browser -Use Agents ...</a></li>
<li><a href="https://shortspan.ai/agent-traps-map-the-real-attack-surface-for-llms.html">AI Agent Traps: LLM prompt injection risks | ShortSpan. ai</a></li>

</ul>
</details>

**Tags**: `#AI agents`, `#prompt injection`, `#agent security testing`, `#web-use agents`

---

<a id="item-ai-security-2"></a>
### [ChatPRD ends free trials over token fraud](https://simonwillison.net/2026/Nov/20/token-fraud-is-here-and-its-bad/) ⭐️ 6.0/10

Claire Vo, founder of the AI product-management platform ChatPRD, described in a YouTube video and accompanying X post a large volume of "token fraud" abusing the product's free trial, including users cycling free trials and promo codes to obtain AI usage, resell tokens, and run commercial work through her agent. One example she gave was an international Roblox and Fortnite map studio that repeatedly uses free trials and promo codes to tunnel work through ChatPRD's agent to build game maps. Vo also reported that a common prompt seen in the abuse traffic involved SVGs of pelicans riding bicycles, which Simon Willison suggests may be used to fingerprint the underlying model families. In response, Vo is winding down ChatPRD's free trials entirely.

rss · Simon Willison · Nov 20, 10:49

**「Background」** ChatPRD is an AI platform that helps product managers turn ideas into specifications and has been live since the GPT-4 era. Free trials are a common customer-acquisition tool for AI products, but because each trial grants paid-model inference, they can be farmed for tokens unless tightly gated. Probing prompts such as unusual SVG drawings can also reveal which model family is serving requests, a technique Willison says he has used to identify stealth preview models on OpenRouter.

**「Impact」** Legitimate prospective users of ChatPRD lose free trial access, while the platform absorbs the direct cost of inference consumed by trial-farming and reselling operations.

**Tags**: `#ai-misuse`, `#llm-abuse`, `#token-fraud`, `#ai-agent`, `#free-trial-abuse`

---

<a id="item-ai-security-3"></a>
### [Blog Claims Widespread Evasion of US NVIDIA GPU Export Controls](https://netaskari.substack.com/p/nvidia-gpus-in-china-the-open-secret) ⭐️ 6.0/10

A November 19, 2026 NetAskari Substack post argues that US restrictions on exporting high-end NVIDIA GPUs to China have been substantially circumvented over the past two years, leaving Chinese AI development less constrained than official narratives suggest. The author claims that Chinese operators, with help from partners in Malaysia, Taiwan, the United States, Europe, and Singapore, have relied on GPU smuggling, remote-access arrangements, and outsourcing to soften the impact of the controls. The post acknowledges that authorities and NVIDIA have occasionally intervened and that Chinese buyers faced added cost and delay, but contends these measures never produced lasting effects. Notably, the piece promises further "receipts" yet supplies no concrete incidents, figures, or verifiable sources in the text provided, so its central claims remain assertions rather than documented evidence.

rss · NetAskari · Nov 19, 22:04

**「Context」** US export controls have restricted sales of advanced NVIDIA GPUs to China since 2022, aiming to slow Chinese AI and military computing development while permitting lower-capability chips. Reported workarounds include physical smuggling, remote access to overseas compute, and partnerships with intermediaries in countries such as Malaysia and Singapore. Recent investigative reporting describes allegedly export-controlled NVIDIA chips reaching Chinese buyers, including military-linked customers, through data-center deals and diversion schemes.

**「Impact」** Chinese AI developers and data-center operators that relied on overseas workarounds now face tighter supply, since the November 2026 US proposal targets chips obtained through Southeast Asia and NVIDIA has confirmed it will halt H200 shipments to China, excluding Hopper data-center revenue from its fourth-quarter guidance.

<details><summary>References</summary>
<ul>
<li><a href="https://gizmodo.com/palmer-luckey-says-jensen-huang-was-fighting-china-by-helping-china-actually-2000842478">Palmer Luckey Defends Jensen Huang’s China Chip Scandal</a></li>
<li><a href="https://www.nytimes.com/2026/11/18/technology/nvidia-alibaba-china-military.html">How Nvidia Chips Ended Up Within Reach of China ’s Military</a></li>
<li><a href="https://www.nytimes.com/2026/11/17/business/southeast-asia-china-ai-chips.html">Trump’ s New A . I . Chip Rules Rattle Southeast Asia - The New York...</a></li>
<li><a href="https://www.chinadaily.com.cn/a/202611/19/WS6afe56e8e4b03ebf8519d5d6.html">Nvidia shifts its stance on chip exports - Chinadaily.com.cn</a></li>

</ul>
</details>

**Tags**: `#export-controls`, `#gpu-smuggling`, `#china-ai`, `#ai-geopolitics`

---

<a id="item-ai-security-4"></a>
### [Solomonoff induction built with reflective oracles](https://www.alignmentforum.org/posts/nvrFYAwciyyj9T5ir/solomonoff-induction-with-reflective-oracles) ⭐️ 5.0/10

Alignment Forum user Cole Wyeth linkposted a paper by PIBBSS fellow Damini Kusum \(arXiv:2611.14454v1\) that uses reflective oracles to construct a variant of Solomonoff induction called reflective oracle Solomonoff induction \(rOSI\). The post states that rOSI has favorable sequence-prediction properties: roughly, it can extract computable structure from partly uncomputable sequences, with properties the author compares to logical induction but presented in a shorter, more accessible form. Reflective oracles are usually discussed for game theory, where they are criticized on the grounds that independent players would not coordinate on a single oracle; here only one player chooses the oracle, as a fixed point, with its hypotheses acting as subplayers sharing that oracle. The author frames the paper as the clearest exposition of the agent-foundations idea that self-reflection can overcome unrealizability. This is a linkpost to theoretical research with no empirical results or reported comments on the thread.

rss · Alignment Forum · Nov 19, 12:36

**「Background」** Solomonoff induction is a theoretical universal sequence predictor whose posterior converges rapidly, with probability 1, to the true sequence-generating distribution when that distribution is computable — a guarantee that breaks down for partly uncomputable sequences, the "unrealizability" problem this paper targets. Computability theory, the branch of mathematical logic studying what Turing machines can and cannot compute, provides the formal framework for that distinction. Reflective oracles are agent-foundations constructs: oracle hypotheses that can reason about their own outputs, previously studied mainly for game-theoretic settings where multiple agents must coordinate on the same oracle.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Computability_theory">Computability theory - Wikipedia</a></li>
<li><a href="https://huggingface.co/datasets/CShorten/ML-ArXiv-Papers">CShorten/ML- ArXiv - Papers · Datasets at Hugging Face</a></li>

</ul>
</details>

**Tags**: `#agent-foundations`, `#alignment-theory`, `#solomonoff-induction`, `#academic-research`

---

## AI Industry

<a id="item-ai-industry-1"></a>
### [Anthropic's Nasdaq debut sets AI valuation benchmark](https://www.reuters.com/business/finance/anthropics-historic-debut-put-ais-promise-peril-wall-st-test-2026-11-19/) ⭐️ 9.0/10

Anthropic completed the largest initial public offering in history on Wednesday, debuting on Nasdaq with an IPO price of $83, opening at $111.5, and closing at $97.17 — up 17.07% from the IPO price but down 12.85% from the open. The stock's trading values Anthropic at roughly $1.26 trillion, down from the $2 trillion-plus levels investors had reportedly sought just weeks earlier, and the shares have slid steadily since the first trade. The listing leaves Anthropic with about $200 billion in cash, more than any tech giant except Alphabet, but also with commitments to pay vendors more than $900 billion over the next 19 years. Commenters on Hacker News read the pricing as a reality check on AI-sector valuations, noting that Anthropic's public-market value now sits below where OpenAI has been angling to set its private-market valuation. Some long-time software engineers additionally framed the debut as a marker of AI's growing ability to perform programming work, calling it the sunset of software development as a career path.

hackernews · wslh · Nov 20, 01:02 · [Discussion](https://news.ycombinator.com/item?id=50562754)

**「Industry context」** Anthropic's listing is the first time a frontier AI lab of OpenAI's or Anthropic's caliber has priced a public-market debut, giving investors a rare transparent benchmark for valuing model developers whose worth had previously been set almost entirely in private funding rounds. The IPO priced at $83.00 on November 18, 2026 — above the initial $70–$78 range — for 980 million shares, raising about $81.3 billion, with demand so strong that more than half of roughly 1,200 institutional bidders reportedly received no allocation. That context matters because the offering arrives as AI labs have been seeking multi-trillion-dollar private valuations while taking on very large multi-year compute commitments.

**「Public price cap on AI valuations」** Anthropic's closing price of $97.17, valuing it at roughly $1.26 trillion and below the $1.4 trillion it had eyed in pre-IPO drafting, establishes a public-market valuation ceiling that directly pressures OpenAI's planned $30 billion final private funding round before a potential IPO.

<details><summary>References</summary>
<ul>
<li><a href="https://www.tradingview.com/symbols/NASDAQ-ANT/">Anthropic IPO : ANT Stock Price &amp; Chart — NASDAQ ... — TradingView</a></li>
<li><a href="https://www.euronews.com/2026/11/19/anthropic-shares-open-34-above-ipo-price-in-nasdaq-debut-after-record-listing">Anthropic shares open 34% above IPO price in Nasdaq ... | Euronews</a></li>
<li><a href="https://www.mexc.com/learn/article/anthropic-stock-ant">Anthropic Stock (ANT): IPO Price , Ticker, Nasdaq Listing and How to...</a></li>
<li><a href="https://www.reuters.com/business/anthropic-ipo-raise-much-644-billion-latest-draft-prospectus-shows-2026-11-10/">EXCLUSIVE: Anthropic eyes $1.4 trillion IPO valuation in test ...</a></li>

</ul>
</details>

**Tags**: `#anthropic`, `#ipo`, `#ai-valuation`, `#public-markets`, `#openai`

---

<a id="item-ai-industry-2"></a>
### [Gemini 4 Neon Ships as Anthropic Prices IPO at $83](https://latent.space/p/ainews-gemini-4-neon-gdm-s-opus-sol-contender/) ⭐️ 9.0/10

Google DeepMind released Gemini 4 Neon, its fourth Gemini 4 model in roughly seven weeks, priced at $3 per million input tokens, $0.15 for cached input, and $15 for output, with a 1M-token context window and four effort levels. Neon debuts second on Agent Arena with 1,336 points across about 4,200 sessions at a $2.82 median task cost, and second on the Vals Index at 70.9% — roughly 0.4 points behind Fable 5.2 at less than half the cost per task — while Artificial Analysis shows it matching Carbon's score of 60 on the Intelligence Index at high effort for $3.74 per task. Day-one integrations include Cursor, GitHub Copilot \(app, CLI, and VS Code\), and LangChain Managed Deep Agents, with rollout to the paid Gemini API, Gemini for business, Antigravity, and the Gemini app for Pro and Ultra users. The same day, Anthropic priced its IPO at $83 per share, above its initial range, covering 980M shares \(about $81.3B, with roughly $79.4B from shares sold by Anthropic before fees\), expected to begin trading on Nasdaq under ANT on November 19, and Palo Alto Networks agreed to acquire Applied Compute in a $4.5B all-stock deal expected to close in its fiscal Q3 2027 subject to regulatory clearance.

rss · Latent Space · Nov 19, 15:07

**「Industry context」** Google DeepMind has compressed its Gemini release cycle dramatically: Arena counted 28 days between Argon and Carbon, 15 days between Carbon and Hydrogen, and just six days between Hydrogen and Neon, while the 1.5-month-old Argon was retired. Because of how distillation, RL, and benchmarking work, the smaller Neon \(atomic number 10\) technically outperforms the larger Carbon \(6\) by some measures despite being the cheaper midtier model. OpenAI's GPT-6.2 Astra and Sol also remain active competitors, with Astra taking third on the Code Arena WebDev board at a 42% lower median cost than its predecessor.

**「Why it matters」** Neon's debut pricing and benchmark parity with larger models, paired with Anthropic's above-range $81.3B IPO and Palo Alto's $4.5B all-stock entry into open-weight post-training and serving, mark the same-day convergence of flagship-model commoditization, public-market validation of AI labs, and security-vendor consolidation around inference infrastructure.

**Tags**: `#model release`, `#Google DeepMind`, `#IPO`, `#acquisition`, `#pricing`

---

<a id="item-ai-industry-3"></a>
### [Gemini 4 Neon Tops Models Engineering Index](https://git-aarvin.github.io/mei/) ⭐️ 7.0/10

Google's Gemini 4 Neon has taken the \#1 spot on the Models Engineering Index, an engineering-focused model ranking posted at git-aarvin.github.io/mei, with the Hacker News thread dated November 19, 2026 drawing 208 points and 125 comments. Community members report that Neon matches Anthropic's Opus 5.5 \(and "Fable"\) on coding tasks, with one commenter saying Neon "high" appears faster and cheaper than Opus 5.5 "medium" on long-running language porting work in a large monorepo, and another describing Neon as their main model after moving off Claude and Codex. Commenters also describe changes to Google's AI plan and Antigravity quotas: a $20/month plan that includes YouTube Premium Lite, with the Gemini quota now covering Neon and Hydrogen, while Claude/GPT and Argon quotas remain very small. Evidence for the ranking is limited to the community index and anecdotal developer reports rather than official benchmarks or verified third-party evaluations, and at least one commenter notes that few respondents appear to have actually used the model because Google has made access costly.

hackernews · hn-aarvin · Nov 20, 07:35 · [Discussion](https://news.ycombinator.com/item?id=50568130)

**「Context」** Gemini 4 Neon is Google's newest addition to the Gemini 4 family, positioned as a fast, mid-priced model built for coding and agentic work while delivering frontier-level intelligence for complex coding and analysis at lower cost. It competes directly with Anthropic's Claude Opus 5.5 and other flagship coding models, and independent evaluator Artificial Analysis currently scores Gemini 4 Neon \(Xhigh\) at 66.8 on its Engineering Index, placing it among the top-ranked models. The Models Engineering Index itself is a community-run leaderboard where developer experience reports, rather than controlled benchmark suites, drive rankings.

**「Pricing pressure on frontier coding models」** Gemini 4 Neon's lower list price on every token alongside reported coding parity with Claude Opus 5.5 compresses the price premium Anthropic can command for flagship developer workloads, raising the bar that rival frontier models must clear on cost as well as benchmark performance.

<details><summary>References</summary>
<ul>
<li><a href="https://openrouter.ai/google/gemini-4-neon:batch">Gemini 4 Neon (batch) - API Pricing &amp; Benchmarks | OpenRouter</a></li>
<li><a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/">Introducing Gemini 4 Neon</a></li>
<li><a href="https://www.datacamp.com/blog/gemini-4-neon-vs-claude-opus-5-5">Gemini 4 Neon vs. Claude Opus 5.5: Which Should You Use?</a></li>
<li><a href="https://www.layer3labs.io/comparisons/gemini-4-neon-vs-claude-opus-5-5">Gemini 4 Neon vs Claude Opus 5.5: Benchmarks and Cost</a></li>

</ul>
</details>

**Tags**: `#model release`, `#benchmark ranking`, `#competitive dynamics`, `#developer adoption`, `#Google Gemini`

---

<a id="item-ai-industry-4"></a>
### [Anthropic says Claude resolved two black-hole physics problems](https://www.anthropic.com/research/claude-black-hole-physics) ⭐️ 7.0/10

Anthropic published a research post on November 19, 2026 claiming that Claude resolved two open problems in black-hole physics, presented as a bullet point alongside a frontier model announcement \(referred to in Hacker News discussion as the Fable 5.2 launch\). The work includes two papers: one involving what a commenter described as a complex, error-prone calculation, and another in which Claude proved an upper limit on black-hole mass consistent with a given central charge — a result the commenter says makes it a consistent theory of quantum gravity. Anthropic itself qualifies the findings, stating that "neither result describes our own universe directly, and neither has practical applications," but that both advance the long-running theoretical effort to reconcile quantum mechanics and relativity. The claim drew heavy Hacker News engagement \(418 score, 188 comments\), though commenters noted discussion focused little on the papers themselves, criticized the anthropomorphic framing of "Claude solves," and observed that the blog post never mentions the prompts used. The core evidence remains a self-published Anthropic post without independent verification.

hackernews · cybermango · Nov 20, 01:30 · [Discussion](https://news.ycombinator.com/item?id=50563148)

**「Context」** Anthropic released Claude Fable 5.2 as a frontier model, and a companion research post claims the model resolved two open problems in theoretical black-hole physics — including an error-prone calculation and an upper bound on black-hole mass consistent with a given central charge, which would render a theory consistent with quantum gravity. Such claims are typically presented as a capability demonstration tied to a major model launch rather than as peer-reviewed physics, and the results are stated to concern idealized models that do not describe our own universe directly.

**「Implication for AI industry」** The episode signals that AI scientific-discovery capability claims have become a competitive marketing lever for frontier labs, while the self-published, unverified nature of the results and the authors' own disclaimer about practical relevance suggest such claims will invite increasing scrutiny from the research community.

<details><summary>References</summary>
<ul>
<li><a href="https://www.anthropic.com/research/claude-black-hole-physics">Claude Fable 5.2 solves two open problems in the physics of black ...</a></li>
<li><a href="https://www.youtube.com/watch?v=1WjTgUKfG2M">Claude Fable 5. 2 : Solves Black Hole Physics - YouTube</a></li>

</ul>
</details>

**Tags**: `#frontier-models`, `#capability-advancement`, `#anthropic`, `#ai-scientific-discovery`, `#competitive-dynamics`

---

<a id="item-ai-industry-5"></a>
### [Jensen Huang Resignation Ripple Reaches His Favorite Restaurants](https://www.wired.com/story/jensen-huangs-favorite-restaurants-are-caught-up-in-his-scandals-too/) ⭐️ 7.0/10

WIRED reports that former Nvidia CEO Jensen Huang resigned last week amid revelations of multiple extramarital affairs, including a relationship with businesswoman Alice Huang, who is accused of spying for China. The story details fallout for the small Asian restaurants and night-market stalls he frequented, such as Ice World, a shaved-ice shop in Taipei whose owner says Huang visited three times since 2023, and a tofu pudding shop near Ningxia Night Market where he visited four times. Reactions in Taiwan are mixed: some vendors have removed his photos or advertisements over business concerns, while others, including the tea chain 19 Tea House, have launched a drink mocking his alleged womanizing. Public support has also surfaced, with Taipei 101 lighting up messages such as "Taiwan ♡ Jensen" and "Taiwan AI Build Future Together," an effort tech figures told Taiwan's state-run Central News Agency was meant to "help restore Jensen Huang's reputation."

rss · Wired AI · Nov 20, 04:34

**「Nvidia leadership context」** Jensen Huang resigned as Nvidia's chief executive on November 12, 2026, following reports of extramarital affairs, including one with a woman alleged to be a Chinese spy; CFO Colette Kress is serving as interim CEO until a permanent successor is named. Huang's departure came as he said publicly he was open to returning and pledged cooperation with the board's investigation into his relationship with an alleged Chinese intelligence contact. Because Nvidia supplies the chips underpinning most frontier AI development, leadership continuity at the company is closely watched by investors and competitors alike.

**「Leadership vacuum reshapes AI chip supply expectations」** Huang's abrupt departure from Nvidia — the company at the center of the AI boom after more than 30 years of his leadership — creates strategic uncertainty at the most important supplier in the AI hardware stack, with analysts already suggesting the disruption could accelerate Chinese firms' shift toward domestic chips if Nvidia's shipments to China remain disrupted.

<details><summary>References</summary>
<ul>
<li><a href="https://www.nytimes.com/live/2026/11/12/business/nvidia-jensen-huang-resigns">Nvidia Updates: Huang ’s Resignation Reverberates Through...</a></li>
<li><a href="https://www.theguardian.com/technology/2026/nov/12/nvidia-ceo-jensen-huang-resigns">Jensen Huang resigns as Nvidia CEO after alleged... | The Guardian</a></li>
<li><a href="https://www.cnbc.com/2026/11/17/nvidia-jensen-huang-statement.html">Former Nvidia CEO Jensen Huang says he’s open to returning in first...</a></li>
<li><a href="https://www.globaltimes.cn/page/202611/1374524.shtml">Nvidia turmoil &#x27;to push China&#x27;s chip growth&#x27; - Global Times</a></li>
<li><a href="https://www.theguardian.com/technology/2026/nov/12/jensen-huang-affair-timeline">A timeline of the affair scandal that sank Nvidia ’s Jensen Huang</a></li>

</ul>
</details>

**Tags**: `#corporate leadership`, `#Nvidia`, `#executive scandal`, `#AI industry figures`

---

<a id="item-ai-industry-6"></a>
### [WIRED Podcast: Week of Outages and AI Headlines](https://www.wired.com/story/uncanny-valley-podcast-whats-with-all-these-outages/) ⭐️ 6.0/10

The WIRED "Uncanny Valley" episode, hosted by Brian Barrett and Leah Feiger with senior business editor Sophie Kleeman, walks through a week in which Microsoft, the FAA, JPMorgan Chase, United Airlines, the NSA, and Apple all suffered outages. According to the hosts, Microsoft's Outlook and Teams outage lasted about 24 hours and traced to a July fix that was deployed but only triggered the following week; the FAA's Friday ground stop — only the second since 9/11 and the longest since then, lasting more than four hours — was a communications failure tied to old fiber equipment maintained by L3Harris during a Friday-afternoon update push, not the AI air-traffic system rolled out the day before; Monday's banking failures stemmed from a JPMorgan Chase software bug that cascaded through counterparty banks, alongside a separate issue that delayed more than 100 United flights; and Tuesday brought the NSA's classified internal network going down plus an internal update that knocked out iCloud and Apple Pay. Every affected organization has said the incidents were not cyberattacks, and the hosts say there is no evidence the failures were related, though public suspicion — including blame directed at hackers and AI — persists. The episode also previews three AI stories it covers only in passing: Anthropic's reportedly $1.5 trillion IPO, Nvidia's first earnings report and all-hands since Jensen Huang's departure led by interim CEO Colette Kress, and a new administration rule closing a loophole that let Chinese companies rent AI chips, announced just ahead of President Trump's visit to China.

rss · Wired AI · Nov 20, 05:57

**「Context for the AI stories teased in the episode」** The episode's passing AI headlines fall against a busy week for the industry: Anthropic went public on Nasdaq at a $1.5 trillion valuation, raising $81.3 billion in its IPO, while Nvidia posted its first earnings under interim CEO Colette Kress since Jensen Huang's resignation, beating estimates with $115.8 billion in quarterly revenue. On policy, the Trump administration moved to close a loophole letting Chinese firms rent AI chips ahead of Trump's meeting with Xi Jinping, part of broader US-China tensions over advanced technology. The podcast's primary subject, however, is a separate cluster of consumer-facing outages.

**「Why it matters」** The new US rule closing Chinese firms' access to rented AI chips removes a cloud-based workaround to chip export controls, tightening compute restrictions immediately before the Trump-Xi meeting.

<details><summary>References</summary>
<ul>
<li><a href="https://finance.yahoo.com/technology/live/anthropic-ipo-live-anthropic-stock-begins-trading-in-record-81b-raise-with-15t-valuation-192410598.html">Anthropic IPO live: Anthropic stock closes up 17% from initial price...</a></li>
<li><a href="https://www.nytimes.com/2026/11/17/business/trump-xi-meeting-tensions.html">As Trump and Xi Mingle, Their Governments Are Arming Up</a></li>
<li><a href="https://finance.yahoo.com/economy/policy/articles/trump-hails-great-ties-xi-014442789.html">Trump Hails ‘Great’ Ties With Xi , Downplays Nvidia Spy Scandal</a></li>
<li><a href="https://www.cnbc.com/2026/11/17/nvidia-nvda-earnings-report-q3-2027.html">Nvidia (NVDA) Q3 2027 earnings report - CNBC</a></li>
<li><a href="https://www.foxbusiness.com/markets/nvidia-interim-ceo-says-weve-got-this-company-looks-future-without-jensen-huang">Nvidia earnings beat expectations in first report since ...</a></li>

</ul>
</details>

**Tags**: `#AI infrastructure outages`, `#Anthropic IPO`, `#US-China chip policy`, `#AI hardware export controls`, `#Nvidia`

---

<a id="item-ai-industry-7"></a>
### [阿里云外部收入同比增长64%，创近六年增速新高](https://www.leiphone.com/category/industrynews/GlHj8MIKX7YGLxU3.html) ⭐️ 6.0/10

11月19日晚间，阿里巴巴集团发布最新季度业绩：阿里云外部客户收入同比增长64%，较上一季度的45%显著加快，刷新近六年来的增速高点。季度内，AI相关产品收入连续第13个季度实现三位数增长，成为驱动阿里云收入增速再创新高的核心动力。这一数据表明AI相关需求正持续推动阿里巴巴基础设施业务加速扩张，是观察当前AI算力与云服务需求强度的一个重要单季指标。

rss · Leiphone 雷递网 · Nov 19, 18:15

**「Context」** Alibaba Cloud's growth has been accelerating for several consecutive quarters on strong AI infrastructure demand: external customer revenue rose 40% year over year two quarters ago, then 45% in the June 2016 quarter — a 22-quarter high — driven broadly by compute, storage, model-as-a-service, and AI applications, with AI product revenue reaching roughly a RMB36 billion run-rate and posting double-digit-triple growth for 11 straight quarters at that point. The November 19, 2026 report continues that trend, marking the fastest quarterly acceleration in the series.

**「行业影响」** 阿里云连续13个季度的AI产品收入三位数增长与64%的外部收入增速，为全球AI基础设施需求持续旺盛提供了有力的单季证据，并强化了阿里在云服务竞争中的上升势头。

<details><summary>References</summary>
<ul>
<li><a href="https://www.fool.com/earnings/call-transcripts/2026/08/27/alibaba-baba-q1-2027-earnings-call-transcript/">Alibaba ( BABA ) Q1 2027 Earnings Call Transcript | The Motley Fool</a></li>
<li><a href="https://research.aardvarklabs.co/research/baba/earnings/2026-q1/baba-2026-q1-recap">Alibaba Group ( BABA ) Q1 2026 Earnings Recap... — Aardvark Labs</a></li>
<li><a href="https://finance.yahoo.com/technology/ai/articles/alibaba-cloud-revenue-growth-accelerates-151800755.html">Alibaba Cloud Revenue Growth Accelerates: Can AI Sustain...</a></li>

</ul>
</details>

**Tags**: `#cloud-computing`, `#AI-infrastructure`, `#Alibaba`, `#earnings`, `#competitive-dynamics`

---

<a id="item-ai-industry-8"></a>
### [谷歌发布 Gemini Decision 1，进军决策模型赛道](https://www.leiphone.com/category/ai/wctgzdX4CN2RVxCm.html) ⭐️ 6.0/10

谷歌于 2026 年 11 月 19 日发布 Gemini Decision 1，直接对标两个月前引爆决策模型品类的 TypeSafe Jev。该模型不生成文本，而是通过单次前向计算返回候选项的概率分布，支持文本、图像、音频、视频和 PDF 混合输入，可在同一上下文中并行处理至多 1000 项独立判断。在双方均有报告的 7 项共享基准中，Gemini Decision 1 赢下 5 项，Jev 仍在 When2Call 工具调用（82.0% vs 79.9%）和 Mind2Web 多模态（86.8% vs 86.2%）上保持领先。定价方面，Gemini Decision 1 每 100 万输入 Token 收费 0.10 美元，约为 Jev 的 2.38 倍。Jev 曾在 9 月发布后数周内获得 75 亿美元估值，由 a16z 领投 8.7 亿美元，约三分之一财富 500 强为其客户，但其"快 193 倍、便宜 445 倍"的厂商自报数据缺乏第三方复现。

rss · Leiphone 雷递网 · Nov 19, 17:08

**「Decision-model category context」** TypeSafe AI's Jev, launched on September 15, 2026, popularized the "decision model" category — transformer models that skip text generation and instead return typed, structured values \(yes/no, pick-from-list, score\) with calibrated confidence, priced at $0.042 per million input tokens with free output and sub-700ms latency. The startup raised about $870 million led by a16z \(Sequoia participating\) at a $7.5 billion valuation on October 10, 2026, roughly 24 days after launch, prompting debate over whether the valuation was a bubble. Google's Gemini Decision 1 now enters this same track, making it a benchmark for whether large incumbents treat decision models as a durable product category.

**「谷歌入场改变决策模型竞争格局」** 谷歌以 Gemini Decision 1 正面进入决策模型市场，与 TypeSafe 的 Jev 及 OpenAI 的 Decisions API 形成三方竞争，并在自报的九项基准中七项领先，这使 Jev 的 75 亿美元估值和该品类的独立性同时面临大厂级定价与性能压力的检验。

<details><summary>References</summary>
<ul>
<li><a href="https://sakutto.ai/en/articles/typesafe-jev-funding">Jev maker TypeSafe AI raises $870M at $ 7 . 5 B | sakuttoAI</a></li>
<li><a href="https://aisheetreport.com/articles/2026-10-10-a16z-backs-decision-model-startup-typesafe-at-7-5b-24-days-after-launch-jev-rewr/">a 16 z -Led $870M Round Values TypeSafe at $ 7 . 5 B as Jev</a></li>
<li><a href="https://doomers.ai/work/typesafe-ai-case-study">TypeSafe AI and Jev Launch: 40M Views, $100M in 7 Days</a></li>
<li><a href="https://siliconangle.com/2026/11/11/google-enters-the-decision-model-market-with-gemini-decisions-api/">Google enters decision model market with Gemini ... - SiliconANGLE</a></li>

</ul>
</details>

**Tags**: `#model release`, `#Google`, `#benchmarks`, `#competitive dynamics`, `#agentic AI`

---

<a id="item-ai-industry-9"></a>
### [诺亦腾机器人入选 The Information 2026 全球50强榜单](https://www.leiphone.com/category/ai/AfdiA9NBN3TJrgDL.html) ⭐️ 6.0/10

The Information 于 2026 年 11 月 11 日发布的「2026 全球最具潜力 50 家初创企业」榜单中，物理 AI 数据公司诺亦腾机器人（Noitom Robotics）在亚洲顶尖初创企业分区中名列第一。榜单披露，公司当前估值超 5 亿美元，股权融资总额超 5000 万美元，年营收超 1000 万美元；相关财务数据由 The Information 记者直接向创始人和投资人采集。诺亦腾机器人于 2025 年正式分拆成立，不制造机器人，而是通过自建数据工厂采集人类动作与物体交互数据，其数据平台 ModalityNet 已于 2026 年 6 月发布，公司与物理 AI 领域近百家企业及研发机构合作，在深圳和美国加州山景城设有数据工厂，团队规模超百人。过去一年公司相继完成 Pre-A、Pre-A+ 及数亿元人民币 Pre-A++ 轮融资，2026 年 11 月在 CoRL 2026 上有三篇论文被主会收录，其 HiPHI-Hand 数据集已被用于 NVIDIA EgoHand 模型训练。

rss · Leiphone 雷递网 · Nov 19, 17:07

**「行业背景」** Physical AI（物理AI）赛道的核心瓶颈之一是训练数据：机器人和具身智能模型需要大规模人类动作与交互数据，而围绕这类数据的采集、标注与授权已催生出专门的数据公司。行业合作正在加码，例如 2026 年 8 月黎曼动力携手光轮智能与诺亦腾机器人，推进面向 2026 年的百万小时具身智能数据建设。The Information 的年度 50 榜单以营收、商业模式和增长前景评估早期初创企业，其数据由记者直接向创始人和投资人采集。

**「Robot-training data emerges as a fundable infrastructure layer」** The Information's ranking of Noitom Robotics first in Asia — with a valuation above $500 million, over $50 million raised, and over $10 million in annual revenue from selling training data rather than robots — provides concrete market evidence that robot-training data has become a standalone, commercially proven infrastructure layer within physical AI, a segment analysts expect to consolidate around specialized data vendors in 2026.

<details><summary>References</summary>
<ul>
<li><a href="https://www.chinanews.com.cn/cj/2026/08-07/10673404.shtml">黎曼动力携手光轮智能与 诺 亦 腾 机 器 人 ，剑指 2026 ...</a></li>
<li><a href="https://www.roboticscenter.ai/blog/future-of-robot-data-market-2026">The Robot Training Data Market: 2026 Outlook and What It ...</a></li>

</ul>
</details>

**Tags**: `#physical-ai`, `#robotics-data`, `#startup-ranking`, `#funding-valuation`, `#industry-trends`

---

<a id="item-ai-industry-10"></a>
### [Perplexity releases Decider v1.3 judgment model](https://www.leiphone.com/category/ai/BBB268wCIfSkzRPY.html) ⭐️ 6.0/10

Perplexity has officially released Decider v1.3, a dedicated model that isolates 'judgment' capability as a separate component rather than embedding it in general-purpose text generation. The model shares a single context \(State\) across multiple questions in one forward pass, with a redesigned Attention mechanism that lets shared state read all questions while restricting direct information exchange between them; v1.3 adds a Locate capability that positions source-text spans from field descriptions, merging judgment and extraction in one architecture. Perplexity reports 91.6% accuracy across 63 classification tasks and a 61% cost reduction versus a baseline called Jev, with hundreds of public datasets converted into a unified State/Question/options/target training format and a decision head built by retaining only label-token rows \(A, B, C\) from the base model's original output layer. The model is already in Perplexity's production systems, where an internal security review processed 7,000 agent sessions in a single day, read 1 billion tokens, and drove 14 rule fixes; the article also frames the release around NVIDIA's Jensen Huang reportedly using Perplexity daily.

rss · Leiphone 雷递网 · Nov 19, 17:04

**「Perplexity's Decider model line」** Perplexity first released Decider v1 in 2025 as a lightweight alternative to using its large models for structured classification and routing tasks, with later versions v1.1 and v1.2 appearing in the first half of 2026. Decider v1.3 and the smaller, distilled Decider Flash v1.3 were released on November 12, 2026 under the Apache license on Hugging Face, via OpenRouter, and through the Perplexity Decisions API, with v1.3 adding a Locate capability for verbatim text-span extraction. The design targets agent workflows, where a shared document or web page must be evaluated against many separate questions in a single forward pass rather than through repeated generative LLM calls.

<details><summary>References</summary>
<ul>
<li><a href="https://www.perplexity.ai/hub/blog/perplexity-decider">Perplexity Decider v1.3: Training, eval, and use cases</a></li>
<li><a href="https://www.unite.ai/perplexity-releases-decider-v1-3-models-with-text-span-extraction/">Perplexity Releases Decider V1.3 Models with Text-Span ...</a></li>

</ul>
</details>

**Tags**: `#model-release`, `#perplexity`, `#inference-cost`, `#model-architecture`, `#ai-competition`

---

<a id="item-ai-industry-11"></a>
### [Fable 5.2 Coding Agent Scores 80% Open-Book, 47% Closed-Book on Robotics Tasks](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652744025&amp;idx=3&amp;sn=281581d8045dcf2a69ab7a550d1c1f47) ⭐️ 5.0/10

A Chinese AI media report from 新智元, published 2026-11-19, highlights benchmark results for the Fable 5.2 coding agent on robotics-related problems: it scored 80% in an open-book setting but only 47% when closed-book. The roughly 33-point gap indicates that the agent's performance on robotics tasks depends heavily on access to reference material rather than intrinsic model capability. The report frames Fable 5.2 as a leading programming agent encountering robotics problems as a distinct challenge area. No details were provided about the specific benchmark, model provider, or evaluation methodology, so the results should be treated as a single reported data point rather than a definitive capability assessment.

rss · 新智元 · Nov 19, 12:46

**「Context」** Fable 5.2 is Anthropic's Claude model line, introduced alongside Mythos 5.2 as the company's most capable models for demanding technical work, with Anthropic positioning Fable 5.2 as setting a new bar in coding, finance, and the sciences. Coding agents built on such frontier models are increasingly evaluated on specialized, out-of-domain tasks like robotics problems, where results can diverge sharply depending on whether the agent may consult external references \(open-book\) or must solve problems from model knowledge alone \(closed-book\).

<details><summary>References</summary>
<ul>
<li><a href="https://www.anthropic.com/">Home \ Anthropic</a></li>

</ul>
</details>

**Tags**: `#AI benchmarks`, `#coding agents`, `#model capabilities`, `#robotics AI`

---

<a id="item-ai-industry-12"></a>
### [Linear: Agents Now Create Half Its Work](https://latent.space/p/linear-scaling/) ⭐️ 5.0/10

Linear COO Cristina Cordova said in a Latent Space podcast episode published November 19, 2026 that agents now create more than half of the work created in Linear, up from 3% a year earlier, after the company shipped an MCP server in May 2025 \(which Cordova says was essentially the first in its category\), an agent-building platform, integrations with Codex, Cursor and GitHub Copilot, and its own Linear Agent. Linear passed $100 million in ARR in 2026 with over 40,000 paying customers and 177% net revenue retention, and in August employees sold $99 million in stock at a $2.5 billion valuation; the company has raised $134 million total and now has about 170 people. Cordova, who joined in 2023 when Linear had roughly 40 people and one salesperson, abandoned an enterprise push three weeks after joining, has never hired an SDR, and threw out the planned 2025 enterprise roadmap to race ahead on agent features instead. She also argued that AI budgets are fueling fast ARR growth for many startups, but warned that buyers are shifting to one-year deals and paid pilots rather than three-year contracts, and that some 'overnight $100M' stories rest on a handful of $30–40 million defense or law-firm contracts — a different business from Linear's seat-based, high-customer-count base, which only began moving off all-seat pricing in June 2026 when coding sessions launched on AI credits.

rss · Latent Space · Nov 20, 07:58

**「Developer tools pivot to agent workflows」** Linear, founded seven years ago by veterans of Coinbase, Airbnb and Uber to replace legacy issue trackers, spread self-serve through startups like Vercel and Ramp before repositioning around agent orchestration following CEO Karri Saarinen's March 2026 post 'Issue tracking is dead.' Its positioning reflects a broader industry question: whether SaaS products should become agent-accessible data layers via MCP or preserve their own app experiences, since Cordova argues that companies settling for the former risk becoming commodities. The episode also sits in a market context where AI tooling budgets and usage-based pricing \(e.g., Intercom's Fin at $0.99 per resolved conversation\) are reshaping how developer-tools companies charge.

**「Agent share of work jumps from 3% to over 50% in one year」** Linear's shift from 3% to over half of created work coming from agents in twelve months provides concrete evidence that AI agents are rapidly becoming the primary producers of activity inside mainstream developer tools, not just peripheral users.

**Tags**: `#ai-agents`, `#developer-tools`, `#mcp`, `#saas-gtm`, `#valuation`

---

<a id="item-ai-industry-13"></a>
### [Alibaba: Accio Paid Enterprises Double to 100,000](https://www.leiphone.com/category/industrynews/c9oojTZh4VSNL1dX.html) ⭐️ 5.0/10

Alibaba released its fiscal second-quarter 2027 report on November 19, 2026, showing sustained double-digit GMV growth at Alibaba.com \(阿里国际站\) and a 100% quarter-over-quarter increase in paying enterprise users for its Accio AI e-commerce workbench, rising from 50,000 to 100,000. The company reported that transaction GMV grew more than 20% in each of the first two quarters of the fiscal year, with a November U.S. promotion driving GMV up over 40% in early November, led by gift and crafts, construction machinery, and auto parts categories. Alibaba also stated that 1688 has fully integrated Accio, giving access to over 100 million annual active buyers and more than 1 million source suppliers, alongside connections to other domestic and international e-commerce platforms. The report frames Accio as a one-stop global AI e-commerce workbench embedded in procurement, sales, and enterprise workflows; all figures are company-reported and the piece includes promotional anecdotal merchant stories without independent verification.

rss · Leiphone 雷递网 · Nov 19, 19:05

**「Context」** Alibaba.com is Alibaba's international B2B marketplace connecting Chinese exporters with overseas buyers, while 1688 is its domestic wholesale platform; Accio is the group's AI-powered workbench aimed at sourcing and selling across these channels. Earnings disclosures of paying-user counts are among the few concrete public metrics for enterprise AI monetization in e-commerce, though they track a single business unit rather than the broader AI market.

**「Why it matters」** Accio's paying-enterprise count doubling in one quarter supplies a concrete data point that AI e-commerce tools can convert SME users into paying customers at scale, though the metrics remain self-reported by Alibaba and specific to its B2B ecosystem.

**Tags**: `#AI monetization`, `#e-commerce AI`, `#Alibaba`, `#enterprise adoption`, `#earnings`

---

<a id="item-ai-industry-14"></a>
### [BioMap launches AI preclinical safety system with 'virtual monkey'](https://www.leiphone.com/category/industrynews/UlpahlWOHi0OeI7Y.html) ⭐️ 5.0/10

On November 19, 2026, Chinese AI-biology company BioMap \(百图生科\) officially released its AI drug safety evaluation system, combining virtual-cell models with toxicity prediction and non-clinical safety assessment services, and extending AI prediction from the cell level into in-vivo animal safety assessment through models such as the "virtual monkey." The system is designed to run through the preclinical workflow: before experiments it informs species selection, dose grouping, safety-window and first-target-organ decisions; during studies it analyzes in-flight data such as body weight, food intake, clinical labs and toxicokinetics; and at the dissection/report stage it performs whole-slide pathology prescreening, suspicious-region annotation and consistency checks against raw data and filing materials. One core model, xTrimoTox, built on a cell world model, was benchmarked on TDC tasks: AUROC of 0.9637 for drug-induced liver injury and 0.8918 for hERG cardiotoxicity, plus 0.9076 in a blind test on 47 clinical drugs, and on the original Tox21 challenge set \(645 official test molecules, 12 toxicity endpoints\) it averaged ROC-AUC of 0.8598, above DeepTox \(0.8470\), CLAMP+RF \(0.8440\), SNN \(0.8440\) and CheMeleon \(0.8380\). BioMap has partnered with more than 30 CROs and research institutions covering exploratory toxicology, submission toxicology, toxicokinetics, histopathology and filing support, and is co-building life-science AI evaluation standards with the China Academy of Information and Communications Technology \(CAICT\). The commercial rationale cited includes a single cynomolgus monkey costing as much as 300,000 RMB and dosing phases of roughly six months, alongside FDA's push to adopt New Approach Methodologies \(NAMs\) to reduce some animal testing; the company's 2025 win at the first global virtual cell challenge \(xTrimoSCPerturb, beating teams from 114 countries\) underpins the cell-level capability.

rss · Leiphone 雷递网 · Nov 19, 14:25

**「Context: AI moves from cell models toward in vivo safety prediction」** BioMap \(百图生科\) built its credibility in AI biology by winning the first global Virtual Cell Challenge, where its xTrimoSCPerturb model beat teams from 114 countries and more than 1,200 entries in predicting cell-state changes under unknown perturbations. AI has already become routine in early-stage drug R&D such as target discovery and molecule design, but preclinical safety assessment remains dominated by slow, costly animal experiments — a single cynomolgus monkey can cost as much as 300,000 yuan — while regulators like the FDA are pushing new approach methodologies \(NAMs\) to reduce animal testing.

**「行业影响」** The launch moves AI drug-safety prediction from cell-level screening into a commercially partnered preclinical workflow with published public-benchmark results, giving pharma teams a concrete mechanism to triage candidate molecules before committing to six-figure-per-animal in-vivo studies.

<details><summary>References</summary>
<ul>
<li><a href="https://www.vbdata.cn/intelDetail/851699">vbdata.cn/intelDetail/851699</a></li>
<li><a href="https://www.163.com/dy/article/KH5NLTGK055650HM.html">对话 百 图 生 科 张晓明：夺 冠 是厚积薄发， 虚 拟 细 胞 的“AlphaFold...”</a></li>

</ul>
</details>

**Tags**: `#AI for drug discovery`, `#biotech AI`, `#product launch`, `#preclinical safety`, `#AI4Science`

---