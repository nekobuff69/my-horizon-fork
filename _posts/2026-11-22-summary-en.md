---
layout: default
title: "Horizon Summary: 2026-11-22 (EN)"
date: 2026-11-22
lang: en
---

> From 22 items, 4 important content pieces were selected

---

**AI Security & Safety**
1. [OpenRouter Discloses Unauthorized Upstream Prompt Routing](#item-ai-security-1) ⭐️ 7.0/10
2. [AI Patch Pressure Tied to Rising Outage Risk](#item-ai-security-2) ⭐️ 7.0/10

**AI Industry**
1. [Claude Aids Lean-Verified Riemann Hypothesis Proof](#item-ai-industry-1) ⭐️ 7.0/10
2. [The US-China Open-Weight Feedback Loop](#item-ai-industry-2) ⭐️ 5.0/10

---

## AI Security & Safety

<a id="item-ai-security-1"></a>
### [OpenRouter Discloses Unauthorized Upstream Prompt Routing](https://openrouter.ai/blog/announcements/data-processing-incidents-on-inference-providers/) ⭐️ 7.0/10

OpenRouter disclosed that some inference providers in its network routed user prompts to an unauthorized upstream provider, MiniMax, rather than serving inference themselves, breaking zero-data-retention \(ZDR\) expectations for affected requests. The platform itself reported the incident and responded with new provider-vetting rules and a provider classification system intended to make routing and data-handling terms clearer. Because prompts forwarded to an undisclosed third party fall outside what users were told to expect about retention, the event directly undermines the trust model of aggregators that route traffic across many providers. Community members report being affected on small numbers of prompts and say the incident prompted them to restrict which providers OpenRouter may route to. Commenters also note that the strongest ZDR guarantees still come from direct agreements with inference providers, which smaller organizations may not be able to negotiate, and that public retention commitments ultimately require trusting the provider.

hackernews · sdko · Nov 22, 10:14 · [Discussion](https://news.ycombinator.com/item?id=50595554)

**「Background」** OpenRouter operates a model-routing marketplace that forwards user prompts to third-party inference providers, so data-handling guarantees depend on every provider in the request path. Zero Data Retention \(ZDR\) is a commitment that prompts and completions are not stored after inference, but a provider can break that expectation by routing requests to an undisclosed upstream model provider. Following the disclosed incidents, OpenRouter off-boarded three providers and removed 125 endpoints from ZDR eligibility.

**「Consequence for OpenRouter users」** OpenRouter off-boarded three providers, removed 125 endpoints from Zero Data Retention eligibility, and notified potentially affected customers, meaning developers who relied on OpenRouter's ZDR routing must now re-check which endpoints still qualify or move to direct provider agreements for guaranteed retention controls.

**「Community reaction」** Commenters split between writing off OpenRouter entirely, treating the incident as minor for casual use, and using it to argue that no public data-retention commitment from an inference provider should be trusted without a direct agreement. One affected user said they responded by restricting OpenRouter's routing to a small set of vetted providers.

<details><summary>References</summary>
<ul>
<li>Data Processing Incidents on Inference Providers - OpenRouter</li>
<li>OpenRouter Cuts Three Providers After AI Prompt Exposure Findings - Unite.AI</li>
<li><a href="https://openrouter.ai/blog/announcements/data-processing-incidents-on-inference-providers/">Data Processing Incidents on Inference Providers</a></li>

</ul>
</details>

**Tags**: `#ai-privacy`, `#inference-providers`, `#data-retention`, `#ai-supply-chain`, `#zero-data-retention`

---

<a id="item-ai-security-2"></a>
### [AI Patch Pressure Tied to Rising Outage Risk](https://www.wired.com/story/brace-yourself-for-years-of-outage-chaos/) ⭐️ 7.0/10

A Wired Kernel Panic newsletter argues that while the recent wave of outages affecting Outlook, Apple, several US banks, United Airlines, and the NSA's classified network had routine, non-cyberattack explanations, AI-driven vulnerability discovery and faster exploitation are increasing patch pressure that contributes to real-world tech failures. The article reports that total vulnerabilities found in 2026 surpassed 100,000 this week, roughly four times the ~25,000 recorded in 2022 and double the combined totals of 2024 and 2025, with researchers recently disclosing AI-found critical flaws in PHP, NGINX, and Java. Officials attributed specific outages to patch-related problems: Microsoft's 365 outage stemmed from a flawed infrastructure update, the NSA's internal communication outage from botched patching after October's critical PHP updates, and Apple's issues from an internal update. US Senator Mark Warner said AI vulnerability discovery is "putting tremendous strain on systems that weren't built to handle that pace of change," and Microsoft CEO Satya Nadella warned of more instability because patches must reach production instantly once exploited in the wild. The piece also notes caveats—only 300 vulnerabilities in CISA's exploited-vulnerability catalog this year \(VulnCheck counts 1,500, about 1.5% of discovered bugs\), and researchers stress that responsibility lies with the people and companies deploying AI, not AI itself.

rss · Wired AI · Nov 21, 21:00

**「Background」** Patch management has always carried risk: vendor fixes historically gave teams time to validate updates before deployment, and "tech debt" from deferred maintenance long left organizations running outdated systems. LLMs going mainstream after 2022 accelerated both vulnerability discovery and exploitation, compressing the window for patch verification—a shift researchers say is the technology's dominant security impact.

**「Impact」** Under-resourced IT teams maintaining widely used systems now face patch turnaround times that, per Dataminr's Joe Slowik, "completely defeat the ability to do patch verification," raising the odds that rushed or flawed updates themselves trigger outages.

**Tags**: `#ai-security`, `#vulnerability-discovery`, `#patch-management`, `#cybersecurity`, `#ai-risk`

---

## AI Industry

<a id="item-ai-industry-1"></a>
### [Claude Aids Lean-Verified Riemann Hypothesis Proof](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) ⭐️ 7.0/10

A Lean Prover Community blog post dated November 21, 2026 reports that Claude, working closely with a human expert identified in comments as Levent, produced a proof of the Riemann Hypothesis that was checked by the Lean proof assistant. Commenters note that the effort required formalizing a large portion of modern mathematics, making it significant not only for the Millennium Prize problem itself but for the broader formalization of mathematical foundations. Confidence in the result rests partly on the existence of multiple independent proof-checker implementations in different languages — including kernels with machine-checked consistency proofs — which would all need a common bug for a false proof to pass. Skeptics counter that checkers are less independent than often claimed, pointing to a past fake Collatz conjecture refutation that slipped through one checker, though they add that human expert oversight makes it unlikely the model 'hacked' the proof unnoticed. Verification status and the result's final acceptance remain debated rather than settled.

hackernews · g-b-r · Nov 21, 22:36 · [Discussion](https://news.ycombinator.com/item?id=50589618)

**「Context: Lean formalization and the claim」** Lean is a proof assistant whose Mathlib library lets mathematical arguments be checked line-by-line by machine, an approach increasingly used to validate AI-generated proofs. On November 20, 2026, Anthropic mathematician Levent Alpöge released a claimed proof of the Riemann Hypothesis \(and its generalized form\) as a Lean library of roughly 17 million lines of code, with MIT's Andrew Sutherland reporting that it compiles and has been replayed through multiple independent checkers, including con-leche, con-ron, and nanoda. On November 21, the Lean FRO and Mathlib Initiative issued a joint statement confirming the Lean verification, though community discussion continues to weigh the role of the human expert and the independence of the checkers.

**「AI-assisted formal proof sets new capability benchmark」** The claim — mathematician Levent Alpöge's Lean-verified proof of the Riemann hypothesis and its GRH extension for Dirichlet L-functions, developed with Claude — establishes AI-assisted formalization as a credible path to solving open problems at the frontier of mathematics, though expert review of the mathematics is still pending and no human-readable paper has been published, per external coverage. The absence of a published informal proof means the result's acceptance rests on formal checking alone until mathematicians scrutinize it, tempering its immediate significance for the AI capability landscape.

<details><summary>References</summary>
<ul>
<li><a href="https://officechai.com/ai/lean-community-certifies-levent-alpoges-claude-assisted-proof-of-the-riemann-hypothesis-as-correct/">Lean Community Certifies Levent Alpöge’s Claude-Assisted ...</a></li>
<li><a href="https://note.com/hyperhouse/n/n09ff84357a90?hl=en">...Don&#x27;t celebrate just yet. The Lean community confirms the ...</a></li>
<li><a href="https://explainx.ai/blog/levent-alpoge-anthropic-riemann-hypothesis-claude-lean-proof-claimed-vs-verified-2026">Riemann Hypothesis Proof Claim: Claimed vs Verified ...</a></li>
<li><a href="https://en.wikipedia.org/wiki/Riemann_hypothesis">Riemann hypothesis - Wikipedia</a></li>
<li><a href="https://www.nature.com/articles/d41586-026-03812-7">Mathematician says he and AI solved Riemann hypothesis - Nature</a></li>
<li><a href="https://lean4.dev/proofs/riemann-hypothesis-claim">The Riemann Hypothesis: a claimed proof, delivered in Lean</a></li>

</ul>
</details>

**Tags**: `#AI capability milestone`, `#formal verification`, `#mathematical reasoning`, `#Anthropic Claude`, `#AI-assisted research`

---

<a id="item-ai-industry-2"></a>
### [The US-China Open-Weight Feedback Loop](https://sebastianraschka.com/blog/2026/us-china-open-weight-feedback-loop.html) ⭐️ 5.0/10

Sebastian Raschka traces how US and Chinese open-weight LLMs iteratively build on each other's architecture ideas from 2021 to 2026, framing the competitive exchange as a feedback loop.

rss · Sebastian Raschka · Nov 21, 22:06

**Tags**: `#open-weight models`, `#US-China AI competition`, `#model architectures`, `#competitive dynamics`

---