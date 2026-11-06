# Resume analysis: how a big-tech recruiter will read it

Source: `~/Desktop/Resume/Aayush_Jha_SDE_2026.tex` (Sep 2026), checked against the project folders on your Desktop. The May 2024 PDF in `Desktop/Main/folder` is outdated; don't send it.

## Verdict

On paper you clear the bar at almost every company on your list. A 9.43 CGPA at an NIT, two internships before final year (one at Wells Fargo), shipped systems with real engineering numbers, and hackathon wins put you in the top slice of applicants for Indian product companies and in the "screen worth reading" pile at big tech.

Three things will cost you, in order:

1. **Timing, not the resume.** Most Tier-1 firms fill January–June 6-month intern seats through campus drives that run July to October. In November, off-campus entry to those seats is mostly through referrals, a few late postings, and hiring challenges.
2. **DSA signal is good, not elite.** LeetCode 1843 (top 6.1%) gets you past most online assessments at Tier-2 and Tier-3 companies. It's borderline for Google, Microsoft and Atlassian, where cutoffs on hard problems are steep.
3. **The stack reads "startup", not "big tech".** Next.js, Supabase and TypeScript are great for startups and full-stack roles. Java-heavy and infrastructure-heavy teams (Goldman Sachs, JPMorgan, Oracle, Walmart) look for Java, cloud and distributed-systems evidence that you don't have yet.

## Strongest selling points (ranked)

| # | Selling point | Why it lands | Lead with it for |
|---|---|---|---|
| 1 | **9.43 CGPA, NIT Surat** | Clears every CGPA filter. Finance-tech and CGPA-gated drives (Goldman Sachs, JPMorgan, D. E. Shaw) weight it heavily. | Everyone |
| 2 | **Wells Fargo Technology Program Intern** | Big-enterprise production work: IBM MQ observability across production queue managers, alerting, HA/DR tracking. Shows you've worked inside a regulated bank's engineering process. | Finance-tech, big tech |
| 3 | **Dholakia deal-flow platform** | Your best "real users, real outcome" story: multi-tenant, 84 row-level-security policies, OAuth token refresh, LLM ingestion with a cost pre-filter, screening cut from 1 week to hours. | Full stack, backend, startups |
| 4 | **AI depth beyond API calls** | TrueVoice (2.82% EER ensemble), entity resolution on 7.64M pairs with LightGBM, LLM Security Auditor (OWASP LLM Top 10, judge agreement measured with Cohen's kappa). | AI/ML, applied AI |
| 5 | **Engineering hygiene you can now prove** | New since the September resume: GitHub Actions CI, typed Python with 6.5K lines of tests, Playwright E2E, Redis/BullMQ queues, Docker Compose. This closes gaps `CHANGES.md` called "cannot be fixed by editing text". | SDE, backend |
| 6 | **Hackathon record** | HackTheTank 3.0 winner, DotSlash 9.0 runner-up, Echelon finalist: speed and shipping under pressure. Startups care a lot. | Startups, AI companies |
| 7 | **Amazon ML Summer School 2025** | Recognised selection signal; also a talking point for Amazon. | Amazon, AI/ML |
| 8 | **Student General Secretary, SVNIT Surat (Jul 2026 - May 2027)** | Rare for an engineer with this CGPA and two internships. It's strong evidence for behavioural rounds (Amazon leadership principles, "tell me about leading people"). | Everyone, especially Amazon and startups |

## Weaknesses, and what to do about each

| Weakness | How much it hurts | Fix | By |
|---|---|---|---|
| **Wells Fargo bullet names no technology** | High. It's your flagship internship and ATS sees no stack. | Add the real languages, frameworks and database to bullet 1 (`% TODO` in each `.tex`). | Today |
| **Two strongest new projects aren't public.** Waypoint (AI_JOB) has no GitHub remote. LLM Security Auditor has no commits yet. AssistAI's link points at your profile root. | High. Recruiters and engineers click, and an empty link reads worse than none. | Commit and push both repos, pin your top 4 on GitHub, add a 30-second demo GIF to each README, then swap the repo URLs into `resumes/build_resumes.py`. | Nov 6 |
| **DSA: LeetCode 1843, Codeforces 1244** | Medium–high for Google, Microsoft, Atlassian, Uber; low for most others. | You won't move rating much in 3 weeks. Optimise for OA pass rate instead: timed OA-style sets daily, weekly contests, and the pattern list in `05_interview_prep.md`. | Ongoing |
| **Depth risk on fast-built projects.** Commit history shows Waypoint (23.7K lines) built Oct 1–2, Gurukul (21K) in about a week, the Auditor (12.5K) in about 4 days. | Medium–high. That pace reads as AI-assisted. That's normal now, but interviewers will probe hard, and one vague answer costs credibility on every other project. | For each project on the resume, prepare an architecture sketch, the 3 hardest design decisions, what breaks at 100x load, and one bug you fixed. Drop any project you can't defend for 15 minutes. | Nov 10 |
| **No Java, cloud or Kubernetes** | Medium for Java shops; low elsewhere (most let you interview in C++ or Python). | Don't add them to the resume. Honest quick win: deploy one project (Waypoint or AssistAI) to a cloud host this week, then "Deployed on <provider>" is true. | Nov 12 (optional) |
| **LeetCode solved count is a placeholder** | Low. | Add the real number to the `% TODO` line, or leave the line as is (it already reads fine without it). | Any time |
| **Branch is "Artificial Intelligence", not CSE** | Low, but real. A few drives list "CSE/IT/ECE only". | Check eligibility text on each posting. Most accept CS-allied branches. If one doesn't, ask the recruiter directly; your coursework covers DSA/OS/DBMS/CN. | Per application |
| **Wells Fargo bullet 3 may overstate** | Low–medium. It was written from a wireframe spec. | Cut from all four versions for space when the General Secretary line was added. The text is kept in `build_resumes.py` (`wb3`) if you want it back in place of something else. | Before sending |

## ATS check

| Check | Original `.tex` | Targeted versions |
|---|---|---|
| Single column, standard section headings, text-based PDF | Pass | Pass |
| Contact details as visible text | Pass | Pass (icon glyphs removed; some parsers turn them into junk characters) |
| Keyword integrity in extracted text | **Fail**: "Arti**ﬁ**cial", "speci**ﬁ**cation", "pre-**ﬁ**lter" came out as ligature characters | Pass: ligatures disabled for both pdflatex and XeTeX, verified with `pdftotext` |
| Words split by hyphenation | Several ("observ-ability", "mid-dleware") | Pass: hyphenation off, 0 split words |
| One page | Unverified (no compiler in September) | Pass: all three compile to exactly 1 page |
| Availability stated | No | "Available Jan - Jun 2027" in the header, so recruiters screening off-cycle roles see it instantly |

## ATS score (Nov 5): the PDF you attached vs the new versions

No single "ATS score" exists. Workday, Greenhouse and Lever each parse and rank differently, and tools like Jobscan score against one specific job description. This is a stated rubric. The keyword part is measured: text extracted from each resume is checked against 25–26 terms common in SDE, Full Stack and AI/ML intern job descriptions. The script is `ats_check.py` in the session scratchpad.

| Category (points) | Attached PDF | New versions |
|---|---|---|
| Parse and format (35) | **17**: header logo and two columns interleave in extraction; icon glyphs parse as junk (`R`, `¯`); no URLs, only the words "LinkedIn"/"GitHub"; split words ("autocaptioning", "ASVspoofstyle"); "2023-Present" with no 2027 | **35** |
| Keyword match (35 × coverage) | SDE 38% → **13**, Full Stack 40% → **14**, AI/ML 56% → **20** | SDE 76% → **27**, Full Stack 84% → **29**, AI/ML 84% → **29** |
| Content quality (30) | **14**: Wells Fargo has no tech or numbers; Amazon MLSS padded as a job; Skills lists fields ("Machine Learning") and obsolete tools (Pig, Mahout) while missing TypeScript, Next.js, SQL, Git that the bullets use; 95.14% repeated | **24**: Wells Fargo still has no tech stack (your input needed) |
| **Total** | **44 SDE / 45 Full Stack / 51 AI/ML** | **86 SDE / 88 Full Stack / 88 AI/ML** |

I wrote both the rubric and the new versions, so check this independently: paste a real job description and the PDF into Jobscan or Resume Worded before relying on these numbers.

Terms the new versions still miss, which should be added only once true: Java, AWS/cloud, Kubernetes, microservices, system design, distributed systems (SDE); GraphQL, MongoDB (Full Stack); TensorFlow, transformers, RAG, fine-tuning (AI/ML).

## The three targeted versions (`resumes/`)

| File | Send for | Projects | Skills emphasis |
|---|---|---|---|
| `Aayush_Jha_SDE.pdf` | SDE, backend, big tech, finance-tech | Waypoint, LLM Security Auditor, AssistAI | Backend, queues, databases, testing/CI, core CS |
| `Aayush_Jha_FullStack.pdf` | Full stack, product startups | Waypoint, Gurukul AI, AssistAI | Frontend + backend + data, E2E testing |
| `Aayush_Jha_AIML.pdf` | AI/ML, applied AI, GenAI/LLM | LLM Security Auditor, TrueVoice, Business Entity Resolution | ML/DL, LLM evaluation, embeddings |
| `Aayush_Jha_VoiceAI.pdf` | Voice/speech AI startups (Gnani, Trovex, Josh Talks) | Veyo AI, AssistAI, TrueVoice | Same skills as AI/ML; projects lead with real-time speech and avatars |

Experience, education and achievements are identical across all three. Nothing was invented. Every number comes from your existing resume or was counted from the project folder (READMEs, CI config, line counts, test files).

**How to edit:** change `resumes/build_resumes.py`, not the `.tex` files (they get regenerated), then run:

```bash
cd ~/Desktop/Internship/resumes && python3 build_resumes.py . && for f in *.tex; do tectonic "$f"; done
```

## Blocking checklist before sending any version

- [ ] Wells Fargo stack added to bullet 1
- [ ] Waypoint and LLM Security Auditor pushed; repo URLs swapped in (AssistAI too)
- [ ] ML Challenge 2026: confirm the event name and add your rank if it helps (AI/ML version)
- [ ] LinkedIn profile matches the resume: headline "AI @ NIT Surat '27 | Ex-Wells Fargo Tech Intern | Full-stack + LLM systems | Open to Jan–Jun 2027 internships", "Open to work" set to internships, featured section has the top 3 repos
