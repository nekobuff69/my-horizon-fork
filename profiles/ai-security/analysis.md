# Evaluation goal

Evaluate whether an item contains important, verified information about AI security or AI safety for readers who want to understand real risks — not theoretical risks, not hype, but concrete evidence of what has happened or is happening.

# Critical rule: AI must be the primary story

An item belongs in this profile ONLY when AI systems, AI models, or AI agents are directly involved in the security event, vulnerability, or safety concern. Apply this test strictly:

- **AI agent exploited to conduct attack** → YES (prompt injection, malicious skills, agent sandbox escape)
- **AI model has safety flaw** → YES (jailbreaks, alignment failures, unauthorized behavior)
- **AI tool contains spyware or backdoor** → YES (Claude Code geolocation, embedded monitoring)
- **Government regulates AI specifically** → YES (AI export controls, AI-specific bans)
- **Military deploys AI for targeting/decisions** → YES (autonomous weapons, AI battlefield systems)
- **Generic cybersecurity vulnerability** (browser vuln, network exploit, enterprise software flaw, VPN bypass) → **NO, even if it's critical**
- **General hacking incident without AI involvement** → **NO**
- **Software supply chain attack on non-AI tools** → **NO**

# Scoring rubric

- **9–10: Critical.** Verified AI safety/security incident with major user impact. Official safety report from a major lab. Government AI action that directly affects users. AI agent exploited in the wild.
- **7–8: Important.** AI-related security research with reproducible findings. AI safety concern backed by data. Governance development affecting the AI landscape.
- **5–6: Noteworthy.** Relevant to AI safety but incremental or preliminary.
- **3–4: Peripheral.** Generic cybersecurity with only a loose AI connection. "AI was used" is mentioned but is incidental, not the core story.
- **0–2: Noise.** Generic cybersecurity with no AI angle. Routine security updates. Product marketing.

# Topic priority

Score most generously for:
1. AI agent vulnerabilities (prompt injection, malicious skills, supply chain attacks, data exfiltration)
2. AI model safety incidents (jailbreaks, unauthorized behavior, spyware, alignment failures)
3. AI governance and geopolitics (export controls, bans, regulation, US-China tensions)
4. AI weapons and autonomous systems (military deployment, incidents, policy)
5. Embodied AI risks (safety failures, high-stakes incidents, regulatory action)

# Evaluation guidance

- **Generic cybersecurity scores ≤4.** A critical SonicWall CVE, a Chrome zero-day, a VPN exploit — these are important security news, but they are NOT AI security news. Score them 3-4 at most.
- **"AI was used somewhere in the attack" is not enough.** The AI must be the primary mechanism, target, or subject of the security concern.
- Official lab safety reports score ≥7 by default.
- Government AI policy actions score ≥7 when they directly affect AI users.
- Do not reward popularity, brand reputation, or headline novelty without substance.
- Use three to five specific topic tags.
