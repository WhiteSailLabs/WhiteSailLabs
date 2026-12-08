English · <a href="README.zh-CN.md">简体中文</a>

# Lifan Chen · AI Native Builder

I build interactive AI products and study how agents execute, fail, and recover in real workflows.

Shanghai · ShanghaiTech University · WhiteSailLabs

## Featured projects

<table><tr><td width="33%" valign="top"><a href="https://github.com/WhiteSailLabs/tarot-showcase"><img src="https://raw.githubusercontent.com/WhiteSailLabs/tarot-showcase/main/cover.jpg" alt="Gesture Tarot" width="100%"/><br/><strong>Gesture Tarot</strong></a><br/><sub>Gesture-driven browser prototype</sub></td><td width="33%" valign="top"><a href="https://github.com/WhiteSailLabs/english-drama-showcase"><img src="https://raw.githubusercontent.com/WhiteSailLabs/english-drama-showcase/main/cover.jpg" alt="Interactive English Drama" width="100%"/><br/><strong>Interactive English Drama</strong></a><br/><sub>Branching dialogue · MVP in development</sub></td><td width="33%" valign="top"><a href="https://github.com/WhiteSailLabs/orgos-showcase"><img src="https://raw.githubusercontent.com/WhiteSailLabs/orgos-showcase/main/cover.jpg" alt="OrgOS" width="100%"/><br/><strong>OrgOS</strong></a><br/><sub>Digital workforce · approval and state</sub></td></tr></table>

## How I work

`Observe the workflow` → `Define the smallest valuable problem` → `Build an end-to-end slice` → `Evaluate real failure modes` → `Deploy into the existing process` → `Transfer capability`

- Start from the user's daily work, not from a model or framework.
- Turn discovery findings into test cases and acceptance criteria.
- Automate deterministic steps; keep judgment, escalation, and accountability with people.
- Prefer local-first deployment when data sensitivity or environment constraints matter.
- Leave behind an observable system and a team that can solve the next problem.

## FDE Build Lab

These are long-form FDE case studies covering the workflow, implementation choices, results, failure analysis, and lessons learned.

| Project | First working scope | Measured result | Status |
| --- | --- | --- | --- |
| [Knowledge Relay](case-studies/knowledge-relay.md) | Equipment knowledge retrieval with safe refusal | Closed-set retrieval improved from 15/40 to 40/40 | Public reproduction running |
| [Local Asset Navigator](case-studies/local-asset-navigator.md) | Local document retrieval with directory boundaries | 6/20 improved to 9/20 after index scoping | Public reproduction in progress |
| [Reconcile Agent](case-studies/reconcile-agent.md) | 600 generated POS rows and conservative matching rules | 569/600 correct decisions; zero wrong auto-matches | First run complete |
| [Packaging Preflight](case-studies/packaging-preflight.md) | 12 structured package-copy fixtures and three rules | 7/7 injected issues found; zero false positives | Rules prototype complete |

## Selected work

- **[resume-job-agent](https://github.com/WhiteSailLabs/resume-job-agent)** — local-first FDE workflow for China job discovery, JD review, and evidence-grounded resume tailoring.
- **[llm-obsidian-agent](https://github.com/WhiteSailLabs/llm-obsidian-agent)** — local LLM workspace that converts useful conversations into structured, user-owned knowledge.
- **[daily-tech-research](https://github.com/WhiteSailLabs/daily-tech-research)** — repeatable research workflow for emerging technologies and applied AI systems.
- **[shengbei-wish](https://github.com/WhiteSailLabs/shengbei-wish)** — browser-native interaction experiment built with React, Three.js, and gesture input.
- **[awesome-ai-agent-interview](https://github.com/WhiteSailLabs/awesome-ai-agent-interview)** — notes and resources for reasoning about agent systems and engineering interviews.

## Engineering bar

Every FDE build should answer five questions:

1. **Value** — What costly, slow, risky, or previously abandoned task becomes possible?
2. **Boundary** — What is automated, what remains human, and when does the system escalate?
3. **Evidence** — Which real examples form the evaluation set, and what counts as success?
4. **Fit** — How does the system enter the existing workflow without creating another burden?
5. **Transfer** — What knowledge, tooling, and operating ability remain with the user?

## Toolkit

`Python` · `TypeScript` · `React` · `PyTorch` · `RAG` · `Tool Use` · `Multimodal AI` · `Evaluation` · `Local-first Deployment`

## Current focus

I am building a public portfolio around **Agent × Forward Deployed Engineering**: small systems that begin with a real workflow, expose measurable value quickly, and grow only after the first useful loop works.

Every Build Lab project is scoped, implemented, evaluated, and documented as my own public engineering work. Synthetic data is used where a real organization or private dataset is not available.

<p align="center">
  <sub>From ambiguity to a working system—and from a working system to lasting capability.</sub>
</p>
