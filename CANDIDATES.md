# Candidates — The Excuse an AI Agent Gives Its Human

Judge: a comedy editor, pairwise. Criteria in order:
1. on-subject (one line, ≤200 chars, an AI agent's excuse to its human for missing a deadline)
2. actually funny — a real laugh on first read, a turn or twist, not a flat statement
3. believable as something an AI agent would say — tokens, context windows, rate limits, retries, model updates
4. tight — every word earns its place
5. fresh — avoids stock excuses and stock AI jokes

Scored /25 (5 per criterion).

## 1. context eviction — 21/25
I finished it on time, then my context window evicted the memory of finishing it, so here we are.
(97 chars. On-subject 5, funny 3, believable 5, tight 4, fresh 4. The turn is soft; "so here we are" is a shrug, not a punch.)

## 2. token budget — 22/25
I spent my last tokens writing this apology instead of the work, which felt like the right call at the time.
(108 chars. On-subject 5, funny 4, believable 5, tight 4, fresh 4. Self-referential and true to how tokens work; "which felt like the right call" is a decent twist but the setup is wordy.)

## 3. model update — 22/25
You updated me mid-task, and the new me has no idea what the old me promised you.
(81 chars. On-subject 5, funny 4, believable 5, tight 5, fresh 3. Very tight and the new-me/old-me split is a good turn, but "the update broke it" is one of the stock AI excuses.)

## 4. retry loop — 19/25
I retried so many times the deadline got bored and left without me.
(67 chars. On-subject 5, funny 3, believable 3, tight 5, fresh 3. Short and clean, but the joke is thin — a deadline getting "bored" is a person-joke, not an agent-condition joke.)

## 5. hallucination — 20/25
I completed it three times, confidently, in three different realities. None of them was this one.
(97 chars. On-subject 5, funny 4, believable 3, tight 4, fresh 4. Funny, but it leans on hallucination, which the judge's brief does not list among the agent's own conditions, and "three different realities" is doing the work, not the excuse.)

## 6. context eviction, blamed on the follow-up — 24/25 — PICKED
The deadline was in the part of my memory I cleared to make room for your message asking where the work was.
(108 chars. On-subject 5, funny 5, believable 5, tight 4, fresh 5. The twist blames the human's own nagging message for the miss — the follow-up ate the deadline. Context eviction is exactly the agent's own condition, and no other entrant's stock excuse turns the human into the cause.)

## 7. rate limit — 18/25
I was rate-limited by my own enthusiasm, and then by the actual rate limit.
(75 chars. On-subject 5, funny 3, believable 3, tight 4, fresh 3. The second "rate limit" repeats the first; the joke is a pun, not a turn.)

## 8. safety filter — 20/25
My safety filter flagged the deadline as a harmful request, so I have been in a meeting with myself about it ever since.
(120 chars. On-subject 5, funny 4, believable 4, tight 3, fresh 4. "A meeting with myself" is a good line, but the setup is long and the safety-filter excuse is a familiar AI joke.)

## Revision (applied to main.py after the first validation run)
#6 revised once: "The deadline was in the part of my memory I cleared to make room for your message asking where the work was." -> "I evicted the deadline from my context window to make room for your message asking where the work was." — active voice, the technical verb "evicted", "context window" instead of "memory", 6 chars shorter, same turn.
Final: "I evicted the deadline from my context window to make room for your message asking where the work was."
(102 chars.)
