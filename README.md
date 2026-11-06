# Internship campaign: Jan–Jun 2027 offer by Nov 30, 2026

Started Nov 5, 2026. All openings were checked live that day.

| File | What's in it |
|---|---|
| [01_resume_analysis.md](01_resume_analysis.md) | How a big-tech recruiter reads your resume: selling points, weaknesses, ATS score (attached PDF ≈45/100 vs new versions ≈86–88), blocking checklist |
| [resumes/](resumes/) | Four one-page versions: `SDE`, `FullStack`, `AIML`, `VoiceAI` (PDF + `.tex`). Edit `build_resumes.py`, then rebuild. |
| [02_opportunities.md](02_opportunities.md) | What's actually open, the top 15 in apply order with evidence and eligibility, SVNIT rules, watch list, closed roles |
| [tracker.xlsx](tracker.xlsx) | 33 openings (scored and ranked; the score is a live formula), 109 companies, Applications log, Outreach log |
| [03_outreach.md](03_outreach.md) | How to find referrers, 8 message templates, and the 10 application/outreach packages |
| [04_action_plan.md](04_action_plan.md) | Day-by-day plan, Nov 5–30 |
| [05_interview_prep.md](05_interview_prep.md) | Daily prep routine, DSA priorities, core CS, project defense, STAR stories, company-specific processes |

`tracker_data.py` and `build_tracker.py` regenerate `tracker.xlsx`, overwriting it. They need `pip install openpyxl`. Once you start logging in the spreadsheet, edit it directly and don't re-run them.

## Do today (Nov 5)

1. Add the real Wells Fargo stack to `resumes/build_resumes.py` (the `% TODO` line), then rebuild:
   `cd resumes && python3 build_resumes.py . && for f in *.tex; do tectonic "$f"; done`
2. Apply to **Amazon SDE I Intern, 6 months** (Job 10541345) with `Aayush_Jha_SDE.pdf`.
3. Send 5 connection notes to SVNIT alumni at Amazon (package 1 in `03_outreach.md`).
4. Plan tomorrow's CDC and AI-department visit (four questions in `04_action_plan.md`, Nov 6).

## Questions only you can answer (each one changes the plan)

1. **Wells Fargo:** what stack did you actually use? And did the internship end with a PPO? That changes how SVNIT's CDC rules apply to you, and how you answer "do you hold an offer?".
2. **Amazon ML Challenge 2026:** what was your team's final rank? The top 50 get Applied Scientist intern interview invitations.
3. **Flipkart GRiD 8.0:** did you register? If you cleared Round 3, a winter-intern interview may be pending.
4. **SVNIT:** has the AI department published its 8th-semester internship notice (registration deadline, allowed end date)?
5. **Location:** are you willing to work onsite anywhere in India (Bengaluru, Gurugram, Hyderabad)? Several top roles are onsite-only.
6. **GitHub:** Waypoint (`~/Desktop/AI_JOB`) has no remote, and LLM Security Auditor has no commits. Both are on your resumes, so push them yourself (I don't commit or push).
