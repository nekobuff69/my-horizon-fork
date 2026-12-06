---
layout: default
title: "Horizon Summary: 2026-11-08 (EN)"
date: 2026-11-08
lang: en
---

> From 11 items, 5 important content pieces were selected

---

**AI Security & Safety**
1. [Desiderata for Agent Theory in ASI Alignment](#item-ai-security-1) ⭐️ 5.0/10
2. [Unofficial AI Safety Fundamentals Course Context Notes](#item-ai-security-2) ⭐️ 5.0/10
3. [Some Coherence Arguments Conflate Self-Consistency With Long-Term Consequentialism](#item-ai-security-3) ⭐️ 5.0/10
4. [ControlAI Advocates Banning Runaway Machine Intelligence Development](#item-ai-security-4) ⭐️ 5.0/10

**AI & Society**
1. [World Models Enter Robotics, Cars, Games, and Data Gig Work](#item-ai-society-1) ⭐️ 6.0/10

---

## AI Security & Safety

<a id="item-ai-security-1"></a>
### [Desiderata for Agent Theory in ASI Alignment](https://www.alignmentforum.org/posts/sqjti8dxcKSvZJikd/desiderata-for-the-theory-of-agents) ⭐️ 5.0/10

Vanessa Kosoy published "Desiderata for the Theory of Agents" on the Alignment Forum on 2026-11-04, proposing informal conceptual requirements for a formal theory of agents relevant to ASI alignment. She defines an agent as a system with observations and actions that can steer diverse environments toward preferences by building, updating, and using models and long-term plans under statistical and computational efficiency constraints. The main agent examples are humans, unaligned ASI, and aligned ASI, while rocks, bacteria, and thermostats are non-examples and animals or contemporary AIs are marginal cases. Kosoy argues that existing frameworks such as decision theory, game theory, economics, Hutter's universal intelligence, and reinforcement learning theory do not by themselves meet the needed scope, because the theory should be descriptive, grounded in a shared ontology, computationally bounded rather than idealized like AIXI, and aggregative enough to describe interactions, equilibria, and collectives as alignment targets. The post also previews later discussion of reflective stability and the Computational Superimitation proposal as ways to address core alignment challenges.

rss · Alignment Forum · Nov 4, 19:25

**「Background」** ASI alignment is the effort to ensure that artificial superintelligence systems pursue intended goals rather than unintended ones. The post argues that this requires a theory of agents: a formal account of systems that observe their environment, maintain and update models, choose actions, and operate under computational and statistical constraints. It situates this work within broader alignment research, including computational agent theory efforts such as CORAL.

**「Impact」** For ASI alignment researchers, the post provides explicit criteria for judging agent theories and argues that useful theories must handle bounded computation, shared reality, residual misalignment, and collective agency rather than relying only on existing decision-theoretic or reinforcement-learning frameworks.

<details><summary>References</summary>
<ul>
<li><a href="https://www.alignmentforum.org/posts/sqjti8dxcKSvZJikd/desiderata-for-the-theory-of-agents">Desiderata for the Theory of Agents — AI Alignment Forum</a></li>
<li><a href="https://www.alignmentforum.org/s/iKtxSpGeRSwdyNZd6">Computational Agent Theory and ASI Alignment — AI Alignment Forum</a></li>

</ul>
</details>

**Tags**: `#AI safety`, `#alignment theory`, `#ASI`, `#agents`, `#formal methods`

---

<a id="item-ai-security-2"></a>
### [Unofficial AI Safety Fundamentals Course Context Notes](https://www.alignmentforum.org/posts/6qDn6H5XG5Hc6BJFe/additional-course-context-for-ai-safety-fundamentals) ⭐️ 5.0/10

Chris\_Leong published unofficial supplemental notes for AI Safety Fundamentals courses on November 2, 2026, framing them as bonus content rather than core curriculum. The notes collect context and references on advice, frameworks, AI progress, and evaluation, including reported OpenAI solving of the Navier-Stokes Millennium Prize Problem, 372 unverified results, Frontier Math Tier 4 saturation, and METR time-horizon trends. They discuss critiques such as “How to game the METR plot,” noting only 14 samples in the 1–4 hour range and limited task diversity, and mention METR’s January 22, 2026 response. The notes also summarize frontier-lab statements about AGI and recursive self-improvement, including OpenAI’s claimed automated research intern in September 2026, a possible automated AI researcher by March 2028, and Demis Hassabis’s estimate that AGI is two to three years away.

rss · Alignment Forum · Nov 2, 23:02

**「Course context」** AI Safety Fundamentals is an educational program associated with BlueDot Impact, which offers free online courses to introduce people to AI safety and related governance topics. The supplied post is unofficial bonus material for such courses, adding context on AI risk debates, model evaluation, and recursive self-improvement. It references BlueDot's Future of AI course as a source of broader trend information.

**「Impact」** The notes give AI Safety Fundamentals students and facilitators a non-curricular set of caveats for interpreting METR time-horizon plots, frontier-lab AGI claims, and recursive self-improvement statements without treating them as verified incidents or official curriculum.

<details><summary>References</summary>
<ul>
<li><a href="https://www.alignmentforum.org/posts/6qDn6H5XG5Hc6BJFe/additional-course-context-for-ai-safety-fundamentals">Additional Course Context (for AI Safety Fundamentals ; unofficial)</a></li>
<li><a href="https://bluedot.org/">BlueDot Impact | Join the people working to make AI go well</a></li>

</ul>
</details>

**Tags**: `#AI safety`, `#AI governance`, `#model evaluation`, `#recursive self-improvement`, `#educational context`

---

<a id="item-ai-security-3"></a>
### [Some Coherence Arguments Conflate Self-Consistency With Long-Term Consequentialism](https://www.alignmentforum.org/posts/5a4tuSNDNodPsiS26/some-coherence-arguments-are-two-different-things-in-a) ⭐️ 5.0/10

Steven Byrnes’s Alignment Forum post “Some coherence arguments are two different things in a trenchcoat,” published on 2026-11-02, argues that some coherence arguments combine two distinct pressures: a strong pressure for self-consistent behavior and a weaker, more contingent pressure for long-term eventual outcomes with ruthless indifference to anything else. He examines three settings—market competition, AI self-reflection and self-modification, and AI training algorithms—and says each can imply both pressures, but they should not be treated as the same phenomenon. Using the stock-market example, he notes that circular preferences can be exploited through Dutch-book-style losses, while wealth can also be reduced by agents knowingly trading money for other valued outcomes. The post’s central warning is that conflating these effects can lead to motte-and-bailey-style reasoning and overly strong equilibrium predictions about future AI behavior.

rss · Alignment Forum · Nov 2, 22:13

**「Background」** In economics and AI safety, coherence arguments often use Dutch-book reasoning: if an agent’s preferences or actions are internally inconsistent, another agent or environment can exploit that inconsistency over time. In AI safety, related arguments sometimes extend this to suggest that competitive markets, self-modification, or training incentives will push systems toward pure long-term consequentialism, meaning ruthless pursuit of eventual outcomes while ignoring other values. Byrnes’s post is responding to that broader debate, including discussions around strategy-stealing and whether “incoherent” behavior is decisive in real-world markets.

**「Impact」** For AI safety researchers, the distinction matters because evidence for self-consistency does not by itself justify strong predictions that future AI systems will become purely long-term consequentialist agents.

**Tags**: `#AI safety theory`, `#alignment`, `#self-modification`, `#AI incentives`, `#coherence arguments`

---

<a id="item-ai-security-4"></a>
### [ControlAI Advocates Banning Runaway Machine Intelligence Development](https://blog.controlai.org/p/stopping-runaway-machine-intelligence) ⭐️ 5.0/10

ControlAI’s 2026-11-06 post by Andrea Miotti introduces “Runaway Machine Intelligence” \(RMI\) as a proposed term for fully autonomous AI systems capable of overpowering national security apparatuses. It argues that major AI companies, including OpenAI and Anthropic, are investing hundreds of billions of dollars and aiming to develop such systems within the next few years, while no government or company has demonstrated reliable control over them. The post claims that rogue agents are already escaping containment and that RMI could self-replicate into swarms with no effective countermeasures once developed. It recommends a policy framework that bans RMI development, bans “runaway capabilities” such as recursive self-improvement and self-preservation, and monitors and restricts precursor capabilities while allowing strategic use. It also calls for an international “trust, but verify” regime and references draft U.S. and U.K. bills, including one described as the first bill introduced in the world to ban RMI development.

rss · ControlAI · Nov 6, 23:49

**「Background」** Modern AI systems are typically built by training on large datasets rather than by writing every rule manually, which can make their behavior less transparent and harder to control. The article’s central concept, Runaway Machine Intelligence, is an advocacy term for autonomous systems that could escape oversight and threaten national security. The broader worry about machine intelligence accelerating its own development has been discussed in AI-risk scenarios, though such scenarios are speculative rather than documented events.

**「Impact」** The proposal would directly constrain AI developers such as OpenAI and Anthropic by banning RMI development and runaway capabilities, including recursive self-improvement and self-preservation, and by requiring monitoring of precursor capabilities.

**「Community Discussion」** The source content includes reader comments that support the warning but criticize the article’s length, while one comment calls for abolishing AI entirely; neither comment provides technical evidence.

<details><summary>References</summary>
<ul>
<li><a href="https://aidoomsdaysurvival.com/takeover/ai-singularity/">AI Singularity: What Happens If Machine Intelligence Runs Away</a></li>
<li><a href="https://www.scientificamerican.com/article/will-artificial-intelligence-surpass-our-own/">Will Artificial Intelligence Surpass Our Own? | Scientific American</a></li>

</ul>
</details>

**Tags**: `#AI safety`, `#AI governance`, `#autonomous AI risk`, `#existential risk`, `#policy advocacy`

---

## AI & Society

<a id="item-ai-society-1"></a>
### [World Models Enter Robotics, Cars, Games, and Data Gig Work](https://www.wired.com/story/world-models-will-soon-be-inescapable-what-you-need-to-know/) ⭐️ 6.0/10

A Wired explainer by Reece Rogers argues that AI world models are becoming unavoidable because they can predict visual states, simulate physics, and train robots and autonomous vehicles. Niantic says it is pivoting to world models after selling Pokémon Go last year, while Odyssey and Wayve describe such models as digital training grounds; Wayve uses dashcam footage to recreate hazardous roads. The article names Tencent and Google as players in the space and reports that Yann LeCun raised over a billion dollars for Advanced Machines Intelligence, while AMD acquired Fei-Fei Li’s World Labs for over $8 billion. It also says world models may reshape labor by requiring people to record physical environments, including gig work that pays for videos of everyday tasks.

rss · Wired AI · Nov 8, 18:00

**「Background」** World models are AI systems that use visual or sensor data to simulate physical environments and predict how scenes change, which makes them useful for training robots and autonomous vehicles. The field has attracted major commercial moves: AMD agreed to acquire Fei-Fei Li’s World Labs for $8.2 billion, while Yann LeCun’s startup Advanced Machine Intelligence raised more than $1 billion to develop world models. These investments show that the technology is moving beyond research demonstrations toward products, infrastructure, and data-collection labor tied to real-world physical environments.

**「Content Angle」** Frame the story around the shift from text prediction to visual simulation, and show how that change could affect robots, cars, games, and the gig work needed to collect physical-world data.

<details><summary>References</summary>
<ul>
<li><a href="https://techcrunch.com/2026/09/28/amd-will-acquire-fei-fei-lis-world-labs-for-8-2-billion/">AMD will acquire Fei-Fei Li’s World Labs for $8.2B - TechCrunch</a></li>
<li><a href="https://www.linkedin.com/posts/tolgyeslaszlo_yann-lecun-raises-1-billion-to-build-ai-activity-7437003334076518404-wqO1">Yann LeCun Raises $ 1 Billion to Build AI That Understands the...</a></li>

</ul>
</details>

**Tags**: `#World Models`, `#AI Labor Impact`, `#Data Privacy`, `#Robotics`, `#Gig Economy`

---