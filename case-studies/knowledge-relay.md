# Knowledge Relay · Why did a coffee machine match a spindle fault?

[Back to profile](../README.md) · [简体中文](knowledge-relay.zh-CN.md)

“Can I keep using this coffee machine?” The retriever picked a section about unusual spindle noise. The manual never mentioned coffee machines.

One phrase explained the match. To handle a question about a noisy spindle, the retriever rewrote the Chinese phrase for “can I keep going?” as “stop immediately.” The rewrite still fired when the equipment changed.

## Forty hits from eight base questions

The test used six fictional manual sections and eight questions in Chinese. Each question appeared once as written and four more times with short phrases such as “please tell me” appended. Both runs used the same 40 queries and scored the first section returned.

Word overlap with a bonus for matching alarm codes found the expected section **15/40** times. Adding aliases drawn from the failures and splitting Chinese text into adjacent character pairs brought that to **40/40**. The coffee machine was a separate follow-up test.

## When the manual has no answer

This exercise measured section retrieval alone. It left equipment applicability, answer generation and handoff to a person untested. A useful next test would ask independent writers for questions about unfamiliar equipment and missing model numbers, then score whether the system should cite a section, ask for clarification or refer the question to a person.
