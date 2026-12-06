---
layout: default
title: "Horizon Summary: 2026-10-25 (EN)"
date: 2026-10-25
lang: en
---

> From 29 items, 5 important content pieces were selected

---

**AI Security & Safety**
1. [AI Helped Turn Years-Old PHP Flaws Into a Live Exploitation Crisis](#item-ai-security-1) ⭐️ 7.0/10

**AI & Society**
1. [Apricitas asks if AI drove 200,000 creative job losses](#item-ai-society-1) ⭐️ 6.0/10
2. [Hacker News debate: AI coding speeds MVPs, not later work](#item-ai-society-2) ⭐️ 5.0/10

**AI Industry**
1. [Moonshot launches Kimi K3.1 Pro, promises open weights November 4](#item-ai-industry-1) ⭐️ 7.0/10
2. [Cerebras Claims Trillion-Parameter Model Serving on Wafer-Scale Hardware](#item-ai-industry-2) ⭐️ 5.0/10

---

## AI Security & Safety

<a id="item-ai-security-1"></a>
### [AI Helped Turn Years-Old PHP Flaws Into a Live Exploitation Crisis](https://www.wired.com/story/kernel-panic-the-php-meltdown-shows-how-ai-makes-bugs-more-exploitable/) ⭐️ 7.0/10

Security teams rushed to patch newly public PHP vulnerabilities this week as criminal hackers launched millions of exploitation attempts within hours of publication, according to Cloudflare analysis. The bugs, collectively dubbed PHP2Shell, were first identified and exploited in early August by researchers at Calif, who partially used frontier AI models through OpenAI's Patch the Planet program alongside expert human knowledge of PHP. OpenAI and Google-owned Wiz researchers independently discovered PHP2Shell flaws with AI tools, even though some underlying issues were identified in 2024 and deemed too complex to exploit at the time. The PHP Foundation says it has not seen successful exploitation of the bugs, and many publicly circulating exploits appear ineffective, but the episode shows AI accelerating the discovery and weaponization of long-known flaws. Security researchers caution that human expertise remains essential and that AI is magnifying existing vulnerability discovery and disclosure dynamics rather than introducing something wholly new.

rss · Wired AI · Oct 24, 20:00

**「Background」** PHP2Shell refers to a pair of high-impact PHP vulnerabilities, CVE-2026-109618 and CVE-2026-109619, involving memory safety flaws in PHP versions 5.4 through 8.5 that permit remote code execution and could let an attacker gain control of a website host. PHP shipped emergency patches for the two use-after-free flaws on October 21, 2026, and exploitation attempts were recorded within hours of that disclosure. The AI-assisted research described in the report was conducted in part under OpenAI's Patch the Planet initiative, announced June 22, 2026, which pairs AI-assisted security research using the company's most cyber-capable models with expert human review to identify vulnerabilities and help patch them.

**「Impact」** For PHP-dependent organizations, the immediate consequence is a surge of exploitation attempts against long-known flaws, forcing rapid patching even as the PHP Foundation reports no successful exploitation and many public exploits appear ineffective.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/PHP2Shell">PHP2Shell - Wikipedia</a></li>
<li><a href="https://www.f5.com/labs/articles/php2shell-exploitation-attempts-observed">PHP2Shell Exploitation Attempts Observed | F5 Labs</a></li>
<li><a href="https://openai.com/index/patch-the-planet/">Patch the Planet: a Daybreak initiative to support open ...</a></li>

</ul>
</details>

**Tags**: `#AI vulnerability discovery`, `#LLM offensive security`, `#AI-assisted exploitation`, `#coordinated disclosure`, `#PHP2Shell`

---

## AI & Society

<a id="item-ai-society-1"></a>
### [Apricitas asks if AI drove 200,000 creative job losses](https://www.apricitas.io/p/ai-and-the-fall-of-the-creative-class) ⭐️ 6.0/10

An Apricitas article asks how much AI contributed to about 200,000 job losses in U.S. media, film, and the arts. The item was posted to Hacker News on Oct. 24, 2026, where commenters debated industry efficiency, content oversupply, and AI-generated media. The supplied material does not include the article's underlying data, methodology, or sourcing, so AI's role cannot be verified from the available evidence. Commenters offered anecdotes and opinions, including one who said 30 to 50 percent of content on Italian TV appeared AI-generated and another who linked commercial illustration work to tools such as Stable Diffusion. These accounts are not independent verification of the job-loss figure.

hackernews · gnabgib · Oct 25, 07:11 · [Discussion](https://news.ycombinator.com/item?id=50226419)

**「Background」** The item rests on an Apricitas analysis by Joseph Politano published in late September 2026, which argues that pinning an exact figure on AI-driven job loss in the arts is extremely difficult because media firms are vague about their AI use, both to avoid public backlash and to protect the legal basis of their copyrights. Coverage of that analysis describes more than 200,000 positions lost across U.S. media, film, and the arts over roughly four years, with analysts calling generative AI a major catalyst; one account dates the decline to the period since ChatGPT's release in 2022. The stakes extend beyond one sector: UNCTAD estimates global creative services exports reached a record $1.7 trillion in 2024 and that creative industries employ between 0.5% and 12.5% of workers depending on the country.

**「Content angle」** A useful angle is to separate overlapping explanations—AI tools, the attention economy's content oversupply, and long-running production shifts—and to state clearly which claims the article can and cannot substantiate.

<details><summary>References</summary>
<ul>
<li><a href="https://www.apricitas.io/p/ai-and-the-fall-of-the-creative-class">AI and the Fall? of the Creative Class - by Joseph Politano</a></li>
<li><a href="https://futurism.com/artificial-intelligence/creative-work-labor-eviscerated-generative-ai-automation">Creative Industries Have Been Eviscerated by AI, Data Shows</a></li>
<li><a href="https://grafy.ai/news/ai-linked-to-loss-of-200-000-u-s-creative-jobs-analysis-shows">AI and US creative job loss — Grafy News — Grafy News</a></li>
<li><a href="https://digitallibrary.un.org/record/4061670">Creative economy outlook 2024 - digitallibrary.un.org CDP Issue Brief No Data Insights | UNCTAD Data Hub Creative Economy Outlook 2024 - DevelopmentAid CHERRY | UN Report: Creative Economy Outlook 2024 | Interreg ...</a></li>

</ul>
</details>

**Tags**: `#AI labor market impact`, `#media and entertainment`, `#creative industries`, `#job displacement`, `#attention economy`

---

<a id="item-ai-society-2"></a>
### [Hacker News debate: AI coding speeds MVPs, not later work](https://danluu.com/ambitious/) ⭐️ 5.0/10

A Hacker News discussion around an essay titled “We should be more ambitious with the software we build” debated AI coding’s power to prototype and its limits after MVP. Commenters shared first-hand anecdotes and opinions rather than systematic data. One developer said they test each new model on projects meant to take at least a month: a Python interpreter in Rust failed, while a low-poly Google Earth-like engine and a codebase-to-2D infinite-zoom visualization succeeded. Another argued AI can take a project from 0 to MVP in a prompt and help someone who knows half the stack build the whole thing, but cannot resolve post-MVP feature tradeoffs and integration complications. Others questioned whether examples like a faster ripgrep fork are ambitious, while one described a Hitachi heat pump installed earlier this year that mostly worked but had undocumented features and hard-coded values, including a shutdown at target temperature and restart after 3 minutes.

hackernews · ltratt · Oct 25, 05:47 · [Discussion](https://news.ycombinator.com/item?id=50225695)

**「Background」** Dan Luu's essay argues that AI coding tools now let individuals build ambitious software that previously would have taken a year or more, pointing to examples such as Michael Malis's work. The piece prompted a Hacker News discussion where developers debated AI coding's limits, with many commenters noting that LLMs are strong at reaching a minimum viable product but struggle with post-MVP complications like feature tradeoffs and integration. This matters because it captures a live debate about whether AI genuinely expands what small teams can build or mainly accelerates early-stage prototyping.

**「Content angle」** Focus on the gap between a demo and durable software: use the commenters’ concrete successes and failures to show where LLM assistance helps and where human product decisions still dominate. Avoid treating faster ripgrep forks or one-shot MVPs as proof of broad engineering progress.

<details><summary>References</summary>
<ul>
<li><a href="https://daily.dev/posts/we-should-be-more-ambitious-with-the-software-we-build-l2m1e5rw3">We should be more ambitious with the software we build ...</a></li>
<li><a href="https://zeli.app/story/50225695">Dan Luu · Hacker News | Zeli</a></li>

</ul>
</details>

**Tags**: `#AI-assisted software development`, `#LLM coding limitations`, `#developer productivity`, `#software engineering culture`, `#Hacker News discussion`

---

## AI Industry

<a id="item-ai-industry-1"></a>
### [Moonshot launches Kimi K3.1 Pro, promises open weights November 4](https://latent.space/p/ainews-kimi-31/) ⭐️ 7.0/10

Moonshot AI launched Kimi K3.1 Pro, a multimodal 3T-class mixture-of-experts model with 2.8 trillion total parameters, 104 billion active parameters, and a 1-million-token context window, offered in Standard and Highspeed versions across Kimi's website, app, Kimi Work, Kimi Code and API, with Moonshot claiming Highspeed preserves intelligence while generating output 2–3× faster at twice the price. At launch only the API was available: Moonshot promises open weights by November 4, 2026, and the license, checkpoint precision and redistribution terms remain undisclosed. On independent evaluations, Artificial Analysis placed K3.1 Pro fourth on its Intelligence Index with a score of 55, behind Opus 5.5 at 58 and Sonnet 5.5 and Muse Wonder Full at 56, and reported its gains as strongest on agentic rather than knowledge and science tests; Arena ranked it \#8 in Code Arena: WebDev at 1,692 points, up nine places and 37 points from Kimi K3. It also scored 64% on Artificial Analysis' Cyber Index, described as the highest publicly accessible result and second overall behind trusted-access GPT-6 Sol Daybreak Blue at 69%, despite Moonshot deliberately reducing cyber-related training. Standard first-party pricing is $2 per million input tokens, $10 per million output tokens and $0.20 per million cached-input tokens, down one third from K3, while measured cost per task was roughly unchanged on the Intelligence Index \($1.98\), 29% lower on Arena WebDev \($1.23\) and 15% higher on the Cyber Index \($2.81\). Moonshot also introduced Kimi Hosted Agents, a managed harness with a 24/7 execution environment for long-running work and multi-agent collaboration, and no Flash model was announced.

rss · Latent Space · Oct 24, 15:18

**「Background」** Moonshot AI's preceding Kimi K3 was itself described as the largest open-weight release to date: a 2.8-trillion-parameter, 104B-active mixture-of-experts model with native vision and a 1-million-token context window, whose weights were published on July 27, 2026. The "Fable 5.1" benchmark reference in the newsletter corresponds to Anthropic's Claude Fable 5.1, which Artificial Analysis recorded at 66 on its Intelligence Index at max effort — the highest score it had measured at the time — making it the closed frontier target the open-weight release is being compared against. Against that backdrop, K3.1 Pro is framed as a post-training-heavy refresh of the same model family rather than a new architecture, with its promised weight publication serving as the near-term test of how much of the open-versus-closed capability gap has actually closed.

**「Open-vs-closed gap narrows」** If Moonshot publishes the promised Kimi K3.1 Pro weights on November 4, Artificial Analysis estimates the leading open-versus-proprietary Intelligence Index gap would shrink from 12 points to three, intensifying pressure on closed labs at a time when Chinese open-weight models already lead their U.S. counterparts on capability benchmarks, download volume, and academic citations.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/MoonshotAI/Kimi-K3">GitHub - MoonshotAI/Kimi-K3: Open Frontier Intelligence</a></li>
<li><a href="https://www.yottalabs.ai/post/kimi-k3-specs-benchmarks-how-to-access-2026">Kimi K3 Model Size, Open Weights, and Hardware Requirements ...</a></li>
<li><a href="https://tech-insider.org/moonshot-ai-kimi-k3-bedrock-1-56tb-release-2026/">Moonshot AI Kimi K3: 1.56TB Release Hits Bedrock [2026]</a></li>
<li><a href="https://artificialanalysis.ai/articles/claude-fable-5-1">Claude Fable 5.1 tops the Artificial Analysis Intelligence Index</a></li>
<li><a href="https://theinfomachine.fyi/story/the-current-balance-of-power-in-5050">Chinese AI Labs Lead U.S. in Open - Weight Capabilities, Downloads...</a></li>

</ul>
</details>

**Tags**: `#open-weights`, `#model release`, `#Moonshot AI`, `#competitive dynamics`, `#benchmarks`

---

<a id="item-ai-industry-2"></a>
### [Cerebras Claims Trillion-Parameter Model Serving on Wafer-Scale Hardware](https://www.cerebras.ai/blog/how-we-deploy-trillion-parameter-frontier-models-on-cerebras) ⭐️ 5.0/10

Cerebras published a blog post describing how it deploys trillion-parameter frontier models on its wafer-scale hardware, positioning fast large-model inference as a core capability of its platform. The post drew attention on Hacker News but also skepticism, with commenters noting that the readily accessible model catalog is limited to GPT OSS 120B and Qwen-class 27B models, which one user said "aren't very good for my use." One commenter reported that GPT OSS 120B "flies" on Cerebras hardware but is "mostly wrong," while another user said the 27B model did not reach the advertised 2,000 tokens per second. A frequent criticism was benchmarking practice: commenter tgtweak said the company cites full-precision benchmarks "then just goes with 4 bit quants." The post itself names no specific top-tier lab model under deployment, includes no pricing, and has no independent verification of its performance claims.

hackernews · gmays · Oct 25, 09:33 · [Discussion](https://news.ycombinator.com/item?id=50227356)

**「Background」** Cerebras designs wafer-scale chips whose single WSE-3 wafer carries 44 GB of on-chip memory, far less than the terabytes of weights that trillion-parameter models require, so the company splits such models across multiple wafers to serve them at 1,000–2,000+ tokens per second. Cerebras has previously claimed a large-model milestone, demonstrating trillion-parameter training on a single CS-3 system with Sandia National Laboratories in December 2024. Inference speed and serving cost have become a competitive axis among AI chip vendors and GPU cloud providers.

**「Why it matters」** Cerebras is staking its position on wafer-scale inference as a faster alternative to GPU clouds — its own materials claim performance up to 30× that of GPU systems with OpenAI API compatibility, and third-party coverage links surging inference demand to raised 2026 guidance — but with only a narrow accessible model catalog and unresolved questions about full-precision benchmarks versus served 4-bit quants, the announcement on its own does not yet demonstrate a shift in the GPU-dominated serving market.

<details><summary>References</summary>
<ul>
<li><a href="https://www.cerebras.ai/blog/how-we-deploy-trillion-parameter-frontier-models-on-cerebras">How we deploy Trillion-parameter frontier models on Cerebras</a></li>
<li><a href="https://www.cerebras.ai/press-release/cerebras-demonstrates-trillion-parameter-model-training-on-a-single-cs-3-system">Cerebras Demonstrates Trillion Parameter Model Training on a ...</a></li>
<li><a href="https://www.linkedin.com/pulse/how-we-deploy-trillion-parameter-frontier-models-cerebras-rc6qc">How we deploy Trillion-parameter frontier models on Cerebras</a></li>
<li><a href="https://www.cerebras.ai/inference">Fastest AI Inference Cloud and API - Cerebras</a></li>
<li><a href="https://www.aicerts.ai/news/cerebras-ai-inference-surge-boosts-2026-outlook/">Cerebras AI inference Surge Boosts 2026 Outlook</a></li>

</ul>
</details>

**Tags**: `#inference infrastructure`, `#AI chips`, `#Cerebras`, `#model serving`, `#quantization`

---