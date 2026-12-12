---
layout: default
title: "Horizon Summary: 2026-12-12 (EN)"
date: 2026-12-12
lang: en
---

> From 51 items, 13 important content pieces were selected

---

**AI Security & Safety**
1. [ARC outlines two-stage plan for scalable AI alignment](#item-ai-security-1) ⭐️ 7.0/10

**AI & Society**
1. [Detecting unreported random number generation in papers](#item-ai-society-1) ⭐️ 6.0/10
2. [Podcast: New Apple Watch Captures Nearby Talk, Raising Privacy Concerns](#item-ai-society-2) ⭐️ 6.0/10
3. [How Diplomats See the World](#item-ai-society-3) ⭐️ 5.0/10
4. [Braille transcription of RPG content and PDF accessibility](#item-ai-society-4) ⭐️ 5.0/10

**AI Industry**
1. [OpenAI releases GPT-6.3 Astra flagship model](#item-ai-industry-1) ⭐️ 9.0/10
2. [TRACE Act Would Require Identity Verification for Open-Weight Model Downloads](#item-ai-industry-2) ⭐️ 8.0/10
3. [Cochise County Approves SpaceX $50B Data Center Permit](#item-ai-industry-3) ⭐️ 8.0/10
4. [Cryptography Researchers Demand Frontier AI Access](#item-ai-industry-4) ⭐️ 7.0/10
5. [Anthropic Model 7 and GPT-6 Astra reason without chain-of-thought](#item-ai-industry-5) ⭐️ 6.0/10
6. [Radius Launches as Paid Service for Pi Coding Agent](#item-ai-industry-6) ⭐️ 5.0/10
7. [Evolution strategies proposed as LLM fine-tuning alternative to RL](#item-ai-industry-7) ⭐️ 5.0/10
8. [小米AI眼镜Pro接入蚂蚁灵影，支持虹膜支付与5A景区伴游](#item-ai-industry-8) ⭐️ 5.0/10

---

## AI Security & Safety

<a id="item-ai-security-1"></a>
### [ARC outlines two-stage plan for scalable AI alignment](https://www.alignmentforum.org/posts/eG9usfcFGtC8okkrS/ambitious-mechanistic-estimation) ⭐️ 7.0/10

Alignment Research Center \(ARC\) published "Ambitious Mechanistic Estimation," a detailed technical plan for what it calls indefinitely scalable alignment: robustly constraining the intentions of an arbitrarily intelligent AI system. The approach, called ambitious mechanistic estimation, aims to achieve the safety goals of ambitious mechanistic interpretability — detecting and preventing dangerous cognition in neural networks — but through an algorithmic method that does not require producing human-understandable explanations of the network's internals. The plan's most significant new content is a concrete two-stage scheme for a realistic frontier training setup: first, "mechanistic training," which would align a model without relying on favorable generalization but does not scale indefinitely; and second, using mechanistic estimation to address eliciting latent knowledge, which if successful would make the scheme indefinitely scalable. ARC describes the work as "the most plausible object-level plan for indefinitely scalable alignment to date" while stating clearly that "absolutely no one should be relying on this plan being possible, or even fundamentally coherent," citing enormous technical holes and debatable philosophical conjectures. The document also argues that current unambitious alignment approaches are a correlated bet that could fail together, and that ambitious mechanistic interpretability faces foundational challenges because tiny neural networks already contain messy components that may be ubiquitous in frontier models.

rss · Alignment Forum · Dec 12, 00:51

**「Key concepts」** Mechanistic interpretability is the project of reverse-engineering neural networks into human-understandable components; "ambitious" versions aim for exhaustive coverage of a network's mechanisms. The related problem of eliciting latent knowledge concerns getting an AI system to reveal what it knows even when its outputs are hard to evaluate directly. ARC's mechanistic estimation instead uses an account of internal mechanisms to estimate — and thereby constrain — a network's behavior, for example by estimating a policy gradient to minimize the probability of a model escaping supervision without ever running the grader, relying on the model's own internal predictions about outcomes.

**「Who is affected」** ARC explicitly warns that the AI industry's failure to implement well-understood alignment and control methods — prerequisites for any more sophisticated scheme — means its plan does not justify pursuing superintelligence on the assumption the plan will work.

**Tags**: `#AI alignment`, `#mechanistic interpretability`, `#AI safety research`, `#frontier models`

---

## AI & Society

<a id="item-ai-society-1"></a>
### [Detecting unreported random number generation in papers](https://moreisdifferent.blog/p/detecting-random-number-generator) ⭐️ 6.0/10

A blog post by RachelF describes using statistical methods to detect fabricated data in scientific papers, specifically cases where random number generation appears to have gone unreported. The post is prompted by broader concern, echoed in Hacker News discussion, that fabricated results can propagate through the literature: other papers cite them, medical processes are built on them, students learn them, and large language models train on them. Commenters proposed practical responses, including automatic retraction of papers using fake data, retraction or marking of papers that cite retracted work, requiring journals and conferences to publish code and data behind figures, and building scanners that sweep publisher archives for suspicious patterns. One commenter criticized the author's reliance on Claude for opinions, arguing it was out of place in a scholarly critique. Another compared the approach to Benford's Law techniques used to detect faked numbers, noting that such methods often unmask fraud without necessarily changing outcomes.

hackernews · RachelF · Dec 12, 05:40 · [Discussion](https://news.ycombinator.com/item?id=50859662)

**「Background」** Statistical detection of fabricated data has a history, including Benford's Law analyses of first-digit distributions to flag faked numbers. Retraction databases and code-sharing requirements have become common proposals for addressing research integrity, though enforcement varies across publishers.

**「Angle」** Focus on the concrete propagation risk: one commenter's framing of "scientific knowledge debt" captures how a single uncorrected paper ripples into future citations, teaching materials, and AI training corpora, making the delay in correction itself the core problem.

**Tags**: `#scientific integrity`, `#LLM training data`, `#research fraud`, `#reproducibility`

---

<a id="item-ai-society-2"></a>
### [Podcast: New Apple Watch Captures Nearby Talk, Raising Privacy Concerns](https://www.404media.co/podcast-the-new-apple-watch-will-record-everyone-all-the-time/) ⭐️ 6.0/10

A 404 Media podcast episode, published 2026-12-11, opens with host Joseph Cox's first-hand test of new Apple Watch features called Siri Recap and Live Rewind, which he reported picked up conversations in a cafe he was not part of, including personal information. The episode's linked coverage indicates that state attorneys general are examining the Apple Watch's always-listening AI features. Other segments cover AI agents and the cancellation of SlutWalk Miami, but those are unrelated to the watch. The source is a podcast promo description rather than a detailed report, so the scope of the recording behavior and the basis for the state AG scrutiny are not documented in this item.

rss · 404 Media · Dec 11, 22:56

**「Background」** Apple's latest Apple Watch models, running watchOS 27.3, introduced two audio features called Live Rewind and Siri Recap, which let users recall things heard around them. Testing showed the features capturing bystanders' conversations, prompting at least one state Attorney General to review whether they violate state privacy laws, while reporting has noted that 12 states have wiretap statutes that penalize acquiring communications, not just storing them. This context matters because the podcast episode's first-hand test is part of a broader, documented scrutiny of the features' always-listening capability.

**「Angle for a general audience」** Frame this as a first-hand glimpse of a privacy question that is already drawing official attention: a device designed to help its wearer can also absorb bystanders' words, and regulators are looking into it. Note the limits of the evidence—the account is one tester's observation in a single cafe, and this item does not show how widely or how often the features record.

<details><summary>References</summary>
<ul>
<li><a href="https://www.gadgetreview.com/state-attorneys-general-launch-probe-into-apple-watchs-always-listening-ai-features">State Attorneys General Launch Probe Into Apple Watch’s ...</a></li>
<li><a href="https://www.macrumors.com/2026/12/08/apple-watch-siri-recap-live-rewind-privacy-review/">Apple Watch Siri Recap and Live Rewind Face State Privacy ...</a></li>
<li><a href="https://www.techtimes.com/articles/329990/20261103/apple-watch-siri-recap-creates-wiretap-risk-12-states-laws-punish-acquisition-not-storage.htm">Apple Watch Siri Recap Creates Wiretap Risk in 12 States ...</a></li>

</ul>
</details>

**Tags**: `#Apple Watch`, `#privacy`, `#AI surveillance`, `#always-on devices`

---

<a id="item-ai-society-3"></a>
### [How Diplomats See the World](https://asteriskmag.com/issues/15/how-diplomats-see-the-world) ⭐️ 5.0/10

An article on diplomats' field observation methods that touches on data-annotation wages in Kenya, discussed positively on Hacker News but only partially evidenced here.

hackernews · jdjxicndkso · Dec 12, 09:09 · [Discussion](https://news.ycombinator.com/item?id=50861500)

**Tags**: `#AI labor`, `#data annotation`, `#diplomacy`, `#global development`

---

<a id="item-ai-society-4"></a>
### [Braille transcription of RPG content and PDF accessibility](https://unturnedhovel.bearblog.dev/a-really-kind-thing-more-people-should-do/) ⭐️ 5.0/10

The post describes transcribing Creative Commons-licensed tabletop roleplaying game content into braille so screen reader users can access it, a small personal project carried out by a commenter identified in the discussion as jchin, who confirmed practicing on CC-licensed TTRPG material. Hacker News discussion centered on why PDFs are hard for screen reader users: commenter thayne explained that PDFs have essentially no semantic structure and no text flow, since each line of text is a separate drawing object. Other commenters added context, with vonnik arguing developers should make sites WCAG-compliant and claiming 97% of websites are inaccessible to blind and low-vision users, and dfabulich noting that text-based games are usually highly accessible to screen readers. jordanscales raised an open question about whether AI coding agents are improving or worsening accessibility, observing that AI output can include ARIA attributes while more screens are being produced faster than ever.

hackernews · lioeters · Dec 12, 05:23 · [Discussion](https://news.ycombinator.com/item?id=50859459)

**「Background」** PDF files are a common format for distributing documents, but their internal design records drawing instructions rather than semantic document structure, which is why screen readers struggle to navigate them. WCAG \(Web Content Accessibility Guidelines\) is the standard developers use to make digital content usable by people relying on assistive technologies, and braille transcription is one way to make text-based content available to blind readers who use braille displays.

**「Angle」** Frame this as a concrete example of the gap between individual volunteer effort and systemic format problems: one person transcribing RPG content by hand, against a document format \(PDF\) that structurally resists accessibility tools. The open question about AI coding agents — producing accessible markup faster while also producing more screens — gives a grounded, non-speculative hook for discussing whether AI helps or hurts accessibility in practice.

**Tags**: `#digital accessibility`, `#screen readers`, `#braille transcription`, `#PDF accessibility`, `#WCAG compliance`

---

## AI Industry

<a id="item-ai-industry-1"></a>
### [OpenAI releases GPT-6.3 Astra flagship model](https://openai.com/index/introducing-gpt-6-3-astra) ⭐️ 9.0/10

OpenAI announced GPT-6.3 Astra on December 11, 2026 as its new flagship model for its most demanding tasks, continuing its line of Astra-series frontier models. According to a comment from OpenAI's tedsanders on Hacker News, the model brings improved writing clarity, better audiovisual generation, better intent understanding, reduced laziness, a new "persistent" effort mode that can run for up to 24 hours at significant cost, and state-of-the-art performance across a wide range of coding tasks. Another quoted fragment states that GPT-6.3 Astra can process sound directly as tokens alongside text and images, letting it detect speaker tone and background sounds a transcript would miss, and that OpenAI is increasing usage by 3x compared to GPT-6.2 Astra for ChatGPT Plus, Pro, and Business users while also increasing API speeds. Community members noted it saturates an informal single-file game-coding benchmark and, separately, criticized the lack of visible reasoning traces as a dealbreaker compared to Anthropic's offerings.

rss · OpenAI Blog · Dec 12, 03:00

**「OpenAI's flagship line and the benchmark context」** GPT-6.3 Astra is the successor to GPT-6.2 Astra in OpenAI's flagship Astra model line, released December 2026 with multimodal input, a 1.1M-token context window, and API pricing from $8.00/M input tokens and $40.00/M output tokens. Third-party evaluation site Artificial Analysis scores the model at 64 on its Intelligence Index in max mode, with scores ranging from 43 \(low effort\) to 64 depending on reasoning effort, placing it among the highest-scoring publicly tracked models. The release lands in a competitive market where frontier labs from Anthropic, Google, and others routinely refresh flagship models within months of each other, making benchmark leadership and token efficiency key differentiators.

**「Industry impact」** The 3x usage increase for paid tiers and native audio-token processing position GPT-6.3 Astra to raise expectations for frontier-model multimodality and accessibility, intensifying pressure on rivals like Anthropic to match capability and transparency.

<details><summary>References</summary>
<ul>
<li><a href="https://openai.com/index/introducing-gpt-6-3-astra/">Introducing GPT ‑ 6 . 3 Astra | OpenAI</a></li>
<li><a href="https://llm-stats.com/models/gpt-6.3-astra">GPT - 6 . 3 Astra Benchmarks , Pricing &amp; Context Window</a></li>
<li><a href="https://artificialanalysis.ai/models/gpt-6-3-astra">GPT - 6 . 3 Astra Models - Intelligence, Performance &amp; Price Comparison</a></li>

</ul>
</details>

**Tags**: `#model release`, `#OpenAI`, `#flagship model`, `#competitive dynamics`

---

<a id="item-ai-industry-2"></a>
### [TRACE Act Would Require Identity Verification for Open-Weight Model Downloads](https://latent.space/p/ainews-template-substack-style-02ee96225573512b/) ⭐️ 8.0/10

The TRACE Act, introduced Wednesday by Representatives Josh Gottheimer and John Moolenaar, would require government-issued ID for individuals uploading covered AI models and require downloaders to provide name, country, affiliation, verified email and phone number, and payment information where applicable — including via command-line downloads. Coverage applies when a foundation model originates from a foreign entity of concern \(or is derived from one\) and either clears a Commerce-set total-parameter threshold, is specifically designated by Commerce, or has an uploader declare a covered use; per the source, quantizing to four bits or routing that activates only 3B parameters per token does not reduce the parameter count, and some models list parameters beyond the number in their name \(Qwen's 35B model reportedly also has 20B in n-gram embeddings and 2B for multi-token prediction\). Penalties reach $50,000 for platforms and $10,000 for users. A separate SAFE AI discussion draft from Representatives Sara Jacobs, Celeste Maloy and Don Beyer would presume quantized derivatives of frontier models are frontier models \(rebuttable by the maker\), set a $10M spending test on derivatives, ban US weight release after a CAISI findings letter with fines of $1M–$10M per day, and impose strict liability; the incoming Senate Democratic caucus also voted to create a Joint Select Committee on AI modeled on the 1946 Atomic Energy Committee. Neither proposal is law yet.

rss · Latent Space · Dec 12, 09:57

**「Context: open-weight regulation and KYC push」** The bills arrive amid growing US policy attention to open-weight model distribution, with Chinese models identified as the primary target and Commerce designated as the body that would set size-based coverage thresholds — echoing export-control logic applied to model weights. Microsoft had publicly floated identity verification \(KYC\) for open-weight downloads less than 24 hours before the bill landed, and open-source advocates including Hugging Face CEO Clement Delangue, John Carmack and Nathan Lambert are actively lobbying against the push.

**「Impact: identity checks could become a de facto barrier for open-weight distribution」** If passed, mandatory identity verification for uploads and downloads would impose compliance costs and potential anonymity loss on the open-weight ecosystem — affecting who can build, deploy, or use AI systems — while parameter-based thresholds may be gamed or under-specified given the source's examples of quantization, MoE routing, and off-name parameters.

**Tags**: `#US AI policy`, `#open-weight models`, `#legislation`, `#AI regulation`, `#export controls`

---

<a id="item-ai-industry-3"></a>
### [Cochise County Approves SpaceX $50B Data Center Permit](https://www.404media.co/arizona-county-approved-elon-musks-50-billion-data-center-after-9-hour-meeting/) ⭐️ 8.0/10

Cochise County, Arizona's Planning and Zoning board approved a land-use permit for a $50 billion SpaceX data center near Willcox Playa after a nine-hour meeting on Wednesday, December 10, 2026, with the vote passing 7-2 as commissioners Christy Zoumis and John Benedict voted against it and the packed crowd booed. Hundreds of residents attended, public comment ran about four hours, and attendees raised concerns about water use, electricity, and noise in a drought-prone county that relies mostly on groundwater. Arizona Attorney General Kris Mayes sent SpaceX a letter on December 8 asking how the company plans to power and water the project and urging the county to extend public comment and delay the vote, but the board moved forward anyway and rejected attempts by Zoumis and Benedict to add conditions to the permit. The permit is not final: SpaceX still needs a building permit and a finalized deal with the county before construction can begin, and Arizona has a three-year moratorium on sales-tax breaks for data centers. The board filmed the meeting and posted it to YouTube but removed the video on Friday morning; 404 Media had not received a response to a request for comment on the removal by publication.

rss · 404 Media · Dec 12, 01:58

**「Industry Context」** Large-scale AI data center projects are increasingly colliding with local water, power, and land constraints as hyperscalers race to add gigawatts of compute capacity. Arizona has emerged as a major data center hub but recently passed a three-year moratorium on sales tax breaks for data centers, signaling growing state-level pushback even as local approvals proceed. Related search results indicate the Cochise County proposal, filed by Tombstone Resources, covers roughly 747 acres near Willcox Playa and is described as a six-gigawatt AI data center, though these details come from secondary sources rather than the primary article.

**「Impact」** The approval adds one of the largest single data center projects in the U.S. to the AI compute buildout, though it remains contingent on a building permit and a final county deal. It also intensifies the industry's water- and power-constrained siting problem: Arizona already paused its data center sales tax exemption for three years in a budget running from July 1, 2026 to June 30, 2029, and the state had approved 107 data center tax breaks before the moratorium. The combination of a contested local permit and state-level incentive rollback signals that future large-scale AI data center siting will face growing friction from groundwater scarcity, energy limits, and taxpayer backlash rather than being resolved purely by capital.

<details><summary>References</summary>
<ul>
<li><a href="https://www.tiktok.com/discover/elon-musk-arizona-data-center">Elon Musk Arizona Data Center | TikTok</a></li>
<li><a href="https://www.tomshardware.com/tech-industry/data-centers/spacex-wins-vote-for-controversial-usd50-billion-6-gigawatt-colossus-3-ai-data-center-in-arizona-despite-huge-public-opposition-residents-boo-approval-after-nearly-10-hour-hearing-which-saw-concerns-raised-over-water-power-and-wildlife">SpaceX wins vote for controversial $50 billion... | Tom&#x27;s Hardware</a></li>
<li>Ohio, Arizona, and Illinois All Just Paused Their Data Center Sales ...</li>
<li>Arizona approved 107 data center tax breaks before moratorium - AZCentral</li>

</ul>
</details>

**Tags**: `#data-center`, `#AI-infrastructure`, `#compute-availability`, `#regulatory-scrutiny`, `#water-energy-constraints`

---

<a id="item-ai-industry-4"></a>
### [Cryptography Researchers Demand Frontier AI Access](https://cryptography-letter.ai/) ⭐️ 7.0/10

A public statement published on cryptography-letter.ai, dated December 11, 2026, was signed by more than half of the members of cirg.org and demands that frontier AI developers such as Anthropic \(Claude\) and OpenAI \(GPT-5\) provide researchers access to their models for security auditing of cryptographic systems. The statement argues that searching for vulnerabilities is essential for securing cryptography, and it pushes back against what the signatories describe as mounting pressure to restrict advanced AI use in cryptography research. Community discussion on Hacker News, where the item drew 446 points and 131 comments, indicates the petition resonates widely with the open-versus-closed model debate. Commenters also reported that the US government, and particularly the NSA, is pressing in the opposite direction, restricting internal AI use for cryptography research and discussing clearance requirements to use AI models for such work.

hackernews · johnwards · Dec 11, 21:13 · [Discussion](https://news.ycombinator.com/item?id=50852427)

**「Context: crypto research and AI access」** The episode echoes earlier disputes over cryptographic research restrictions, with community participants invoking the 1990s "Crypto Wars" in which the NSA sought to limit public understanding of cryptographic techniques \(per a comment citing cryptome.org\). Today's fight is over who can probe frontier models for weaknesses that could undermine encryption, pitting independent security researchers against labs and government pressure to keep frontier capabilities tightly controlled.

**「Impact on AI access policy」** The petition and reported NSA pushback signal that government pressure over cryptographic uses of AI is becoming a near-term battleground for frontier-model access policy, raising stakes for the open-versus-closed weights debate.

**Tags**: `#AI policy`, `#open weights`, `#cryptography research`, `#government regulation`, `#frontier models`

---

<a id="item-ai-industry-5"></a>
### [Anthropic Model 7 and GPT-6 Astra reason without chain-of-thought](https://sebastianraschka.com/blog/2026/gpt-competition-math-without-chain-of-thought.html) ⭐️ 6.0/10

A blog post by Sebastian Raschka, published 2026-12-11, argues that Anthropic's Model 7 and OpenAI's first GPT-6 Astra both achieved reasoning gains without relying on chain-of-thought, framing the development around the looped transformer architecture hypothesis. The post examines what looped transformers could explain about these gains and where explicitly generating reasoning tokens still provides an advantage. The supplied content is only a brief teaser, so no benchmarks, capability figures, release dates, or architecture details for either model are available to verify the claims.

rss · Sebastian Raschka · Dec 11, 23:15

**「Industry context」** Reasoning models from major AI labs have largely relied on chain-of-thought \(CoT\) — generating visible step-by-step reasoning tokens at inference time — to improve performance on math and other hard tasks, an approach that adds latency and token cost. Looped transformers, which repeatedly apply the same weights over several steps rather than a single forward pass, are a research direction hypothesized to let models perform more computation "internally," potentially capturing some of those reasoning gains without emitting long CoT traces. OpenAI's GPT-6 Astra was released to approved users on September 3, 2026, with general availability the next day, and later Astra point releases have continued to climb intelligence benchmarks at modest extra token cost.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/GPT-6_Astra">GPT - 6 Astra - Wikipedia</a></li>
<li><a href="https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence">OpenAI &#x27;s GPT - 6 .3 Astra is 1 point behind Claude... | Artificial Analysis</a></li>

</ul>
</details>

**Tags**: `#model release`, `#Anthropic`, `#OpenAI`, `#reasoning`, `#transformer research`

---

<a id="item-ai-industry-6"></a>
### [Radius Launches as Paid Service for Pi Coding Agent](https://earendil.com/posts/radius/) ⭐️ 5.0/10

Earendil, the company behind the Pi coding agent harness, announced Radius, a paid service that primarily resells tokens, according to maintainer Armin Ronacher \(the\_mitsuhiko\), who stated on Hacker News that "Radius is 'just' the service which we use to make money" and that it currently sells tokens for users building agents on top of Pi or paying API prices, with more offerings to come. The announcement, published December 11, 2026, prompted mixed reactions from the Pi community: some users, like eur0pa, expressed disappointment at seeing a full-screen advertisement for the service inside the pi.dev harness, while others, like myrmidon, argued that monetizing a popular open-source tool while reselling tokens at or below list price is a win-win that pays developers directly rather than a corporation. Hacker News commenters also questioned Pi's value proposition relative to alternatives like Claude Code, Opencode, and Codex, with eur0pa praising Pi as minimal, fast, and easy to run with local models. No funding figures, pricing details, or hard user numbers were disclosed in the available material.

hackernews · soheilpro · Dec 11, 22:57 · [Discussion](https://news.ycombinator.com/item?id=50853931)

**「Context for Radius」** The Pi coding agent is a minimal, fast open-source AI coding harness maintained by Earendil \(Armin, aka the\_mitsuhiko\), which supports running local models and has attracted a dedicated userbase on Hacker News. Like other AI coding harnesses such as Claude Code, OpenCode, and Codex, Pi needs a way to fund development, and Earendil's approach is a paid service called Radius, which today primarily resells model tokens \(reportedly at or near list price, e.g., Claude Opus 5 at $5.00 input / $25.00 output per million tokens\) plus paid extensions and pay-as-you-go credit accounts for building agents on the harness. This fits a broader industry pattern of open-source AI developer tooling monetization, where maintainers convert popular free harnesses into revenue by selling inference tokens and add-on services rather than charging for the tool itself.

**「Signals Growing OSS Harness Monetization」** The Radius launch is an early data point that popular open-source AI coding harnesses may increasingly monetize through token resale and bundled services rather than paid tiers alone, though the community backlash to in-harness advertising suggests adoption of such models will be contested by users.

<details><summary>References</summary>
<ul>
<li>Documentation · Radius</li>
<li>Radius</li>
<li>Pi Coding Agent Pricing &amp; API Costs · Kunavo</li>

</ul>
</details>

**Tags**: `#AI coding agents`, `#developer tools`, `#open-source monetization`, `#AI industry trends`

---

<a id="item-ai-industry-7"></a>
### [Evolution strategies proposed as LLM fine-tuning alternative to RL](https://arxiv.org/abs/2509.24372) ⭐️ 5.0/10

An arXiv preprint \(2509.24372\), submitted 29 September 2025 and posted on Hacker News on 11 December 2026, proposes scaling evolution strategies \(ES\) as an alternative to reinforcement learning for fine-tuning large language models. The paper, associated with a GitHub repository \(VsonicV/es-at-scale\), has drawn an engaged discussion on Hacker News with 207 points and 39 comments. Commenters speculate that ES-based fine-tuning could reduce data center interconnect demands and VRAM requirements versus backpropagation-based RL training, since ES relies on parallel weight perturbations rather than gradient construction and optimizer state storage. However, the authors reportedly did not disclose hardware requirements for their training runs or explore the minimum number of parallel perturbations needed, and no production deployment, company involvement, or benchmark results from a major lab are reported.

hackernews · mrkn1 · Dec 12, 01:12 · [Discussion](https://news.ycombinator.com/item?id=50855968)

**「Background」** Evolution strategies \(ES\) are a derivative-free optimization family that perturbs model parameters and scores the resulting variants, historically used in reinforcement learning but long dismissed as impractical for high-dimensional LLM weights. The arXiv preprint 'Evolution Strategies at Scale: LLM Fine-Tuning Beyond Reinforcement Learning' \(arXiv:2509.24372, submitted 29 September 2025\) claims the first successful application of ES to full-parameter fine-tuning of LLMs at the billion-parameter scale without dimensionality reduction, positioning ES as an alternative to the reinforcement-learning fine-tuning pipeline that currently dominates post-training. Community discussion has focused on infrastructure implications, since ES needs far less non-local data transfer than backpropagation — potentially lowering interconnect and VRAM requirements — though commenters note the paper does not report hardware requirements and that pretraining is likely out of scope.

**「Impact on training methods and infrastructure」** The paper positions evolution strategies as a viable post-training competitor to reinforcement learning, reporting better sample efficiency, stability, and robustness with lower run-to-run performance variance and competitive results on math reasoning benchmarks without an explicit KL penalty. Because ES parallelizes over sampled perturbations rather than backpropagating gradients, community discussion suggests it could cut interconnect and VRAM demands — potentially enabling fine-tuning on far less hardware than current RL pipelines, though the authors did not report their own hardware requirements. If validated, this would widen access to LLM post-training beyond data centers equipped with high-bandwidth training interconnects.

<details><summary>References</summary>
<ul>
<li>[2509.24372] Evolution Strategies at Scale: LLM Fine-Tuning Beyond Reinforcement Learning</li>
<li>Evolution Strategies at Scale: LLM Fine-Tuning Beyond Reinforcement Learning</li>
<li>Evolution Strategies at Scale: LLM Fine-Tuning Beyond Reinforcement Learning</li>
<li><a href="https://arxiv.org/abs/2509.24372">[2509.24372] Evolution Strategies at Scale: LLM Fine-Tuning ... Evolution Strategies at Scale: LLM Fine-Tuning Beyond ... Evolution Strategies at Scale: LLM Fine-Tuning Beyond ... Evolution Strategies at Scale: LLM Fine-Tuning Beyond ... ICML Poster Evolution Strategies at Scale: LLM Fine-Tuning ... Evolution Strategies at Scale: LLM Fine-Tuning Beyond ... Evolution Strategies at Scale: LLM Fine-Tuning Beyond ...</a></li>

</ul>
</details>

**Tags**: `#training-methods`, `#reinforcement-learning`, `#research-paper`, `#compute-infrastructure`

---

<a id="item-ai-industry-8"></a>
### [小米AI眼镜Pro接入蚂蚁灵影，支持虹膜支付与5A景区伴游](https://www.leiphone.com/category/industrynews/RvaJVqi8h7oycfG0.html) ⭐️ 5.0/10

小米于12月10日发布小米AI眼镜Pro，搭载与蚂蚁集团共建的虹膜支付和"城市伴游"服务。支付方面，用户主动开通授权后，可通过"看一下支付"功能查看商家收款码与付款信息并按键确认，系统经虹膜核验完成付款；蚂蚁提供泛终端虹膜AI核身解决方案。伴游方面，服务由蚂蚁灵影与支付宝共同打造，覆盖全国5A景区及重点博物馆，支持AI实时讲解、连续问答，并利用眼镜的眼动追踪能力，用户注视目标数秒即可自动识别讲解对象。此次合作还将蚂蚁灵影AOS的终端生态扩展至小米AI眼镜Pro。

rss · Leiphone 雷递网 · Dec 11, 19:29

**「行业背景」** 2026年9月蚂蚁集团在外滩大会上宣布将智能终端可信连接技术框架GPASS升级为"灵影"，并推出面向AI眼镜等新终端的灵影AOS，作为Agent原生操作系统与开放平台，提供自然交互、智能体运行、多端协同和安全可信等底层能力。AI眼镜正被厂商探索为支付与生活服务的入口，虹膜识别因唯一性和防伪性被用作支付场景的核身手段。

**「行业影响」** 该合作把AI眼镜从语音助手工具推向支付与文旅服务入口，并扩大了蚂蚁灵影AOS在可穿戴设备生态中的覆盖范围。

**Tags**: `#AI glasses`, `#iris payment`, `#Ant Group`, `#Xiaomi`, `#wearable ecosystem`

---