---
name: ask-before-queueing
description: "A question about a result is not a request to queue experiments; answer first, queue only on an explicit go"
metadata:
  node_type: memory
  type: feedback
  originSessionId: be941f91-9c50-46a6-9a73-b7734ff9a2f1
  modified: 2026-11-04T00:06:07.551Z
---

When the user asks "what was X's result?" or "is A better than B?", they want the answer (or "we have no run for that"), not new jobs in QUEUE. On 2026-11-04 I queued 6 lateroll runs after such a question and got "돌리라는게 아니라 알려달라는거잖아".

**Why:** QUEUE entries change the server schedule (delay CelebA etc.) and the user plans GPU time themselves.

**How to apply:** Answer the question with the numbers that exist and say plainly what is missing. If a missing run would matter, offer it in one line and wait for "ㄱㄱ"/"넣어" before touching QUEUE. Same for harness changes. See [[maskedkd-loop-project]].
