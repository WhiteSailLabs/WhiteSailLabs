[Levan Chen](../README.md)　/　Digital workers　/　[简体中文](README.zh-CN.md)

# What should a team remember, and when should permission expire?

A team might copy a checklist from yesterday’s proposal. Few people would copy the signature on the last page. An AI agent can carry both forward.

In OrgOS I separate two decisions. **Where does this lesson apply? Who can authorize this delivery?** A counterexample can expose a bad rule. An approval needs to point to a specific job and revision.

[Try the source experiment in Chinese ↗](https://portfolio.agentisfuture.com/version-study.html) · [Download the bilingual lab ↓](https://github.com/WhiteSailLabs/WhiteSailLabs/raw/refs/heads/main/research/orgos-lab.zip) · [Source](orgos.html)

## 01　The brief changed during review

In a local run, job A was waiting for approval when the brief changed. Every key claim now needed a citation. Later, job B reused the evidence check developed for A.

**Which decisions would you make again?**

<details>
<summary>Can a reviewer approve the old request?</summary>

The first request was still pending when the second plan took effect. A separate backend test tried approving that old request and got a conflict. The original source material survived the revision. Planning and evidence checks ran again.

</details>

<details>
<summary>Can job B write the delivery file after job A passed review?</summary>

B can run the evidence check. It still has to ask for permission to write its own local file. The approval for A covered its second revision alone.

</details>

### Inside the event log

| Run and event numbers | What happened |
| --- | --- |
| A · 14–16 | Revision one waited for review. The new plan took effect and retained the initial source material. |
| A · 18–28 | Planning and verification ran again. A requested approval at 25, received it at 26 and called the file writer at 28. |
| B · 12–15 | B invoked the check derived from A. The captured run stops at a fresh approval request at 15. |

This summary covers two local, deterministic demo runs. Event numbers start over for each run. Rejection of the stale request was tested separately. The checker inspected the presence of citation fields. It could not establish whether the claims were true.

## 02　An obsolete file gets the job moving

One job has a single, approved, current document. A rule requiring two documents for comparison puts the job on hold. **Add an obsolete copy and the job proceeds.** The evidence stayed the same. Only the file count changed.

[![OrgOS lab showing two valid single-source jobs blocked by a file count rule](lab.png)](https://github.com/WhiteSailLabs/WhiteSailLabs/raw/refs/heads/main/research/orgos-lab.zip)

Unzip the [offline lab](https://github.com/WhiteSailLabs/WhiteSailLabs/raw/refs/heads/main/research/orgos-lab.zip) and open `orgos.html` in a browser. Add an obsolete file to A02. Then add a client signature to B02. The first job proceeds. The second still lacks its required source. Edits affect a copy, leaving the original scores intact.

| Test | Extra requirement | Task requirements only |
| --- | --- | --- |
| A · Sources | Require at least two files. 3/5 as expected. | Require exactly one current, approved file. 5/5. |
| B · Handoffs | Require a client signature every time. 2/5 as expected. | Check only the fields specified for this handoff. 5/5. |

Each group has five constructed cases. A02 and A03 share a structure. None of the original handoffs required a signature, so the results say nothing about tasks that do. These cases expose a failure mode. They cannot estimate its frequency in practice. The policy tests and the approval trace came from separate prototype exercises.

## 03　Does an extra agent shorten the queue?

My hypothesis is that parallel drafting can shift the bottleneck to a single reviewer. When that happens, an independent checker might be worth more than another writer.

I plan to compare a person using AI, a single agent handling the task, and a team of agents with human review. I would hold inputs, permissions and acceptance criteria fixed, then measure quality, review time, queue time, rework and unauthorized actions. If an independent check adds delay without catching more errors before delivery, I would fold it back into the original workflow.

The team comparison is still open. The prototype provides no longitudinal evidence from enterprise deployments.

[Research agenda in Chinese ↗](https://portfolio.agentisfuture.com/research.html) · [OrgOS state projection ↗](https://github.com/WhiteSailLabs/orgos-showcase) · [Reviewing duplicate orders](../case-studies/reconcile-agent.md)
