# Interview prep: Nov 5–30

Goal: pass online assessments at a high rate and convert interviews. With 25 days you won't change your rating much, but you can sharply raise your OA pass rate and make your project answers airtight.

## Daily budget (non-negotiable while applications are live)

| Block | Time | What |
|---|---|---|
| DSA timed set | 2 h | 2 mediums + 1 hard, 90 min hard cap, then read the editorial for anything unsolved |
| Core CS or system design | 45 min | Topic of the day (rotation below) |
| Project defense | 20 min | One project, out loud, against the checklist below |
| Behavioural | 15 min (every other day) | One STAR story rehearsed out loud |
| Contests | LeetCode Weekly (Sun 8:00 IST) and Biweekly (alternate Sat 20:00 IST) | Treat each as a mock OA. Upsolve the next morning. |

## DSA: what Indian OAs actually test (priority order)

1. **Arrays & hashing, two pointers, sliding window.** Warm-up questions in nearly every OA.
2. **Binary search on the answer.** Very common in Amazon, Flipkart and Uber OAs (allocate pages, ship capacity, koko-style).
3. **Prefix sums and difference arrays, including 2D.**
4. **Heaps and greedy with sorting.** Intervals, scheduling, k-th element, merge streams.
5. **Graphs.** BFS/DFS on grids, topological sort, Dijkstra, DSU, multi-source BFS, bipartite.
6. **Trees.** LCA, diameter, DP on trees, rerooting (hard OAs: Google, Uber, Atlassian).
7. **Dynamic programming.** Knapsack variants, LIS, interval DP, DP on strings, bitmask DP (≤ 20 items). Your biggest lever at 1843: most OA hards you'll miss are DP.
8. **Monotonic stack/deque.** Next greater, largest rectangle, sliding-window max.
9. **Strings.** KMP/Z-function, rolling hash, trie (autocomplete, XOR max).
10. **Segment tree / Fenwick tree.** Only for Google, Uber, Atlassian, Tower and D. E. Shaw-style OAs.

**Sources:** LeetCode company-tagged lists (Premium is worth it this month), NeetCode 150 for gaps, CSES Problem Set for graphs and DP.

**Rule:** after 25 minutes without progress on a problem, read the hint; after 45, read the solution, then re-solve from scratch the next day.

## Core CS rotation (one topic per day, cycle repeats)

| Day | Topic | Must be able to explain without notes |
|---|---|---|
| 1 | **OOP + LLD** | 4 pillars, SOLID, composition vs inheritance; patterns: singleton, factory, strategy, observer, builder. Design an LRU cache, a parking lot, a rate limiter. |
| 2 | **DBMS** | Normalisation to BCNF, B+ tree indexes, ACID, isolation levels and anomalies, joins, writing GROUP BY / window-function SQL. Your 84 RLS policies at Dholakia are your anchor story. |
| 3 | **OS** | Process vs thread, scheduling, deadlock (4 conditions, banker's), paging and virtual memory, mutex vs semaphore, producer–consumer. |
| 4 | **Computer networks** | TCP vs UDP, 3-way handshake, TLS, HTTP/1.1 vs 2 vs 3, DNS resolution, "what happens when you type a URL", WebSockets (your AssistAI anchor). |
| 5 | **System design basics** | Load balancing, caching (write-through vs write-back, eviction), sharding, replication, message queues, idempotency, rate limiting. Anchor on Waypoint: Redis/BullMQ queues, retries, pgvector. |
| 6 | **Machine coding** (Flipkart, Swiggy, PhonePe, Razorpay, Uber style) | 90 minutes to build a working, extensible LLD: Splitwise, snake-and-ladder, a ride-matching service, an in-memory KV store with TTL. Clean classes, then tests. |

## AI/ML track (for AI/ML and applied AI roles)

- **Classical ML:** bias–variance, regularisation, cross-validation, gradient boosting vs random forest (your LightGBM work), class imbalance.
- **Metrics:** precision/recall, F-beta (you tuned macro F0.5: be ready to say why F0.5), ROC-AUC vs PR-AUC, EER (TrueVoice).
- **Deep learning:** backprop, CNNs for spectrograms, overfitting controls, batch norm, attention and transformers from first principles.
- **LLM engineering:** embeddings and vector search (pgvector index types: IVFFlat vs HNSW), RAG failure modes, prompt caching economics, LLM-as-judge and why you measured Cohen's kappa, hallucination and injection defences (your auditor), fine-tuning vs prompting vs RAG trade-offs.

## Project defense checklist (rehearse each project on the resume you're sending)

For each project, be able to answer out loud in under 2 minutes each:

1. What problem, for whom, and what's the measurable result?
2. Draw the architecture: components, data flow, where state lives.
3. The 3 hardest decisions and the alternatives you rejected (e.g. why BullMQ over cron, why RLS instead of app-level checks, why heuristic-first classification).
4. What breaks at 100x users, and what you'd change.
5. One real bug: symptom, how you found it, the fix.
6. What did you write yourself vs generate with AI tools, and how did you verify the generated parts? Interviewers increasingly ask this. A crisp, honest answer is a strength.

## Behavioural story bank (STAR, 90 seconds each)

| Story | Source | Covers (and Amazon leadership principle) |
|---|---|---|
| Consolidating scattered MQ checks into one triage view | Wells Fargo | Customer obsession, dive deep |
| Screening cut from 1 week to a few hours | Dholakia | Ownership, deliver results |
| Cutting LLM calls with a keyword pre-filter / heuristic-first classifier | Dholakia, AssistAI | Frugality, invent and simplify |
| Winning HackTheTank 3.0 against 45 teams | Hackathon | Bias for action, teamwork under pressure |
| A time a model or approach didn't work (e.g. decoys in entity resolution) | ML Challenge | Learn and be curious, earn trust (admitting the miss) |
| A disagreement with a teammate or stakeholder | Pick a real one | Have backbone; disagree and commit |
| A decision or initiative as Student General Secretary | Pick a real one from 2026-27 | Ownership, earn trust, leading people without authority |

**HR answers to prepare:** why a 6-month internship, why this company, whether you hold or expect a PPO (answer truthfully), your notice and joining date, and stipend expectations (give a range anchored at ₹1L/month only if asked).

## Company-specific notes (from 2025–2026 candidate reports; treat each as one person's experience)

| Company | Online assessment | Interviews | What to drill | Source |
|---|---|---|---|---|
| **Amazon** (SDE I Intern, 2027) | 100 min: 2 coding problems, one solved inside an existing repo with an AI coding assistant (one candidate fixed bugs in a Spring Boot + React app); about 45 min work simulation; 6-min work-style survey | 60 min virtual on Amazon LiveCode, 2 DSA problems; leadership-principle questions likely | Debugging unfamiliar code fast; mediums in 20 min; leadership-principle stories | [OA](https://leetcode.com/discuss/post/8586993/amazon-sde-1-intern-oa-tomorrow-what-sho-ucqf/), [repo task](https://leetcode.com/discuss/post/8589174/amazon-oa-sde-1-intern-by-khushi123muria-16qz/), [interview](https://leetcode.com/discuss/post/8573198/amazon-sde-i-intern-interview-experience-4cfj/) |
| **Rubrik** (SDE intern, India) | HackerRank: 4 DSA problems in 90 min, contest-style | 2 technical (two pointers; DFS + binary search; graphs and trees heavy) + hiring-manager CV discussion | Graphs, trees, binary search on answer; contest speed | [Taro Oct 2025](https://www.jointaro.com/interviews/companies/rubrik/experiences/software-development-engineer-internship-india-october-1-2025-no-offer-positive-6caf9f05/), [Taro Nov 2025](https://www.jointaro.com/interviews/companies/rubrik/experiences/sde-intern-bengaluru-karnataka-november-3-2025-accepted-offer-positive-2b07945e) |
| **Uber** (6-month winter) | 3 problems in 90 min, medium to hard | Same day: DSA, low-level design, hiring manager | Hard DP/graphs; LLD (ride matching, rate limiter) | [LeetCode](https://leetcode.com/discuss/post/6060773/uber-winter-intern-offer-2025-by-anonymo-7ie1/) |
| **Stripe** (Bengaluru intern) | 1 coding problem (arrays/strings) | One 45-min technical: a two-part array problem solved by building small classes | Clean, well-structured code with classes; talk through trade-offs | [Taro Nov 2025](https://www.jointaro.com/interviews/companies/stripe/experiences/software-engineer-intern-bengaluru-karnataka-november-1-2025-no-offer-positive-3ced6fb7) |
| **Google** | Student Researcher: resume and research fit; interviews vary by team | SWE intern (2025): 2 DSA interviews | Explain TrueVoice and Auditor as research: hypothesis, method, metric, what failed | [LeetCode](https://leetcode.com/discuss/post/6787255/google-swe-intern-2026-interviewindia-by-mbn2/) |
| **Meesho** (on-campus 6-month) | 3 questions | DSA → 1-hr machine coding + OOP/SOLID/OS → hiring manager (each round eliminates) | Machine coding with clean classes in 60 min | [LeetCode](https://leetcode.com/discuss/post/7424523/meesho-6m-intern-sde-1-on-campus-intervi-1r0e/) |
| **Groww** (on-campus 6-month) | 10 MCQ + 2 DSA | DSA; projects + core subjects; HR + system design | Core CS MCQs; project depth | [LeetCode](https://leetcode.com/discuss/post/8451499/groww-sde-intern-6m-interview-experience-duc3/) |
| **Zeta** (on-campus 6-month) | Online test | Offline DSA → resume + system design + AI round | Waypoint as your system-design anchor | [LeetCode](https://leetcode.com/discuss/post/8108448/tasket-zeta-sde-intern-interview-experie-38q7/) |
| **Juspay** (on-campus) | DSA test + aptitude/CS test | 3-hr hackathon (hard tree problem) → interview → 2-day hackathon incl. thread safety → systems round | Concurrency basics (locks, thread safety) | [LeetCode](https://leetcode.com/discuss/post/7678461/juspay-sde-intern-hiringoncampus-process-tl1h/) |
| **CRED** | SDE intern test is machine coding on HackerRank | - | Machine coding | [LeetCode](https://leetcode.com/discuss/post/8589888/cred-oa-for-sde-intern-role-tips-by-anon-l5g2/) |
| **Razorpay** (campus) | CGPA 8+ shortlist → 90 min: 3 DSA + 8–10 DBMS/OS/CN MCQs | Technical interview(s) | Core CS MCQs | [LeetCode](https://leetcode.com/discuss/post/8513477/razorpay-sde-intern-aug-2025-offer-by-an-9rbc/) |
| **Qualcomm** (campus) | MCQ: aptitude + C/bitwise; CGPA shortlist | - | C pointers, bit manipulation, OS | [LeetCode](https://leetcode.com/discuss/post/7076791/qualcomm-oncampus-ot-by-anonymous_user-uybp/) |
| **NVIDIA** (campus SSE intern) | 1 hr: MCQs + 2 coding | 1 interview: DSA, C++, OS | C++ internals, OS | [LeetCode](https://leetcode.com/discuss/post/6860289/nvidia-sse-intern-on-campus-by-anonymous-q1iq/) |

Startups (HackerRank, Vahan, Enterpret, Josh Talks, Trovex): I found no reliable published process. Expect a take-home or live coding round plus a deep project discussion. For these, the project-defense checklist above matters most.
