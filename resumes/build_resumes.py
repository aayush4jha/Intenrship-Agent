"""Assemble three targeted resume variants (SDE, Full Stack, AI/ML) from shared blocks.

Every claim below comes from Aayush_Jha_SDE_2026.tex or from the project folders on the
Desktop (READMEs, CI config, line counts). Placeholders that need the candidate's input
are marked with % TODO comments and are never rendered as fake values.
"""
import sys
from pathlib import Path

OUT = Path(sys.argv[1])

PREAMBLE = r"""%-------------------------------------------------------------
% Aayush Jha - __TITLE__ resume (ATS-friendly: single column, no images, ASCII only)
% Generated from Aayush_Jha_SDE_2026.tex. Compile: tectonic __FILE__
%-------------------------------------------------------------
\documentclass[a4paper,10pt]{article}
% Ligatures off so ATS text extraction reads "Artificial", not "Arti<fi-ligature>cial".
\usepackage{iftex}
\ifPDFTeX
  \usepackage[utf8]{inputenc}
  \usepackage[T1]{fontenc}
  \input{glyphtounicode}\pdfgentounicode=1
  \usepackage{microtype}\DisableLigatures{encoding = *, family = *}
\else
  \usepackage{fontspec}
  \setmainfont[Extension=.otf, UprightFont=*-regular, BoldFont=*-bold, ItalicFont=*-italic, BoldItalicFont=*-bolditalic, SmallCapsFont=lmromancaps10-regular, Ligatures={NoCommon}]{lmroman10}
\fi
\usepackage{enumitem}
\usepackage{ragged2e}
\usepackage{xcolor}
\usepackage{tabularx}
\usepackage{titlesec}
\usepackage{geometry}
\usepackage[hidelinks]{hyperref}
\usepackage{fancyhdr}
\geometry{left=1.4cm, top=0.6cm, right=1.4cm, bottom=0.6cm}
\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}
\setlength{\footskip}{4.08003pt}
\urlstyle{same}
\raggedright
% No hyphenation: split words break ATS keyword matching.
\hyphenpenalty=10000 \exhyphenpenalty=10000 \tolerance=2000 \emergencystretch=3em
\titleformat{\section}{\vspace{-4pt}\scshape\raggedright\large}{}{0em}{}[\color{black}\titlerule \vspace{-7pt}]
\newcommand{\resumeSubheading}[4]{
\vspace{0.5mm}\item
    \begin{tabular*}{0.98\textwidth}[t]{l@{\extracolsep{\fill}}r}
        \textbf{#1} & \textit{\footnotesize{#4}} \\
        \textit{\footnotesize{#3}} &  \footnotesize{#2}\\
    \end{tabular*}
    \vspace{-2.4mm}
}
\newcommand{\resumeProject}[4]{
\vspace{0.5mm}\item
    \begin{tabular*}{0.98\textwidth}[t]{l@{\extracolsep{\fill}}r}
        \textbf{#1} & \textit{\footnotesize{#3}} \\
        \footnotesize{\textit{#2}} & \footnotesize{#4}
    \end{tabular*}
    \vspace{-2.4mm}
}
\renewcommand{\labelitemi}{$\vcenter{\hbox{\tiny$\bullet$}}$}
\newcommand{\resumeSubHeadingListStart}{\begin{itemize}[leftmargin=*,labelsep=0mm]}
\newcommand{\resumeItemListStart}{\begin{justify}\begin{itemize}[leftmargin=3ex, rightmargin=2ex, noitemsep,labelsep=1.2mm,itemsep=0mm]\small}
\newcommand{\resumeSubHeadingListEnd}{\end{itemize}\vspace{2mm}}
\newcommand{\resumeItemListEnd}{\end{itemize}\end{justify}\vspace{-2mm}}

\begin{document}

% Header: plain text with visible URLs (ATS reads text, not link targets; icon glyphs dropped).
\begin{center}
    {\LARGE \textbf{Aayush Jha}} \\ \vspace{1.2mm}
    {\small B.Tech Artificial Intelligence, SVNIT Surat (NIT Surat) \textbar{} Graduating 2027 \textbar{} Available Jan - Jun 2027} \\ \vspace{1mm}
    {\small
    +91-8115183503 ~\textbar{}~
    \href{mailto:u23ai032@coed.svnit.ac.in}{u23ai032@coed.svnit.ac.in} ~\textbar{}~
    \href{https://www.linkedin.com/in/aayush4jha/}{linkedin.com/in/aayush4jha} \\ \vspace{0.8mm}
    \href{https://github.com/aayush4jha}{github.com/aayush4jha} ~\textbar{}~
    \href{https://leetcode.com/u/aayush4jha/}{leetcode.com/u/aayush4jha}
    }
\end{center}
\vspace{-2mm}

\section{\textbf{Education}}
\vspace{1mm}
\begin{center}
\renewcommand{\arraystretch}{1}
\begin{tabularx}{\textwidth}{X X c c}
    Sardar Vallabhbhai NIT, Surat & B.Tech, Artificial Intelligence & \textbf{9.43 CGPA} & 2023 - 2027 \\
    Loyola High School, Patna & Class XII (CBSE) & 95.2\% & 2023 \\
    Loyola High School, Patna & Class X (CBSE) & 98.2\% & 2021 \\
\end{tabularx}
\end{center}
\vspace{-3mm}
"""

SKILLS = {
    "sde": r"""
\section{\textbf{Technical Skills}}
\begin{itemize}[leftmargin=0.15in, label={}]
    \small{\item{
     \textbf{Languages}{: C++, Python, TypeScript, JavaScript, C, SQL} \\
     \textbf{Backend}{: Node.js, Express.js, FastAPI, Next.js, REST APIs, WebSockets, OAuth 2.0, JWT, Redis (BullMQ job queues)} \\
     \textbf{Databases}{: PostgreSQL (row-level security, pgvector), MySQL, SQLite, Supabase, Drizzle ORM} \\
     \textbf{Frontend}{: React, Next.js, Tailwind CSS, React Native} \\
     \textbf{Testing \& Tooling}{: pytest, Vitest, Playwright, GitHub Actions CI, Docker Compose, Git, Linux, Postman} \\
     \textbf{Core CS}{: Data Structures \& Algorithms, Object-Oriented Programming, DBMS, Operating Systems, Computer Networks} \\
     % Add Java / AWS / Kubernetes ONLY once you have real work to point at.
    }}
\end{itemize}
\vspace{-8pt}
""",
    "fullstack": r"""
\section{\textbf{Technical Skills}}
\begin{itemize}[leftmargin=0.15in, label={}]
    \small{\item{
     \textbf{Languages}{: TypeScript, JavaScript, Python, C++, SQL, HTML, CSS} \\
     \textbf{Frontend}{: React, Next.js (App Router), Tailwind CSS, React Native, WebRTC} \\
     \textbf{Backend}{: Node.js, Express.js, Next.js API routes, FastAPI, REST APIs, WebSockets, OAuth 2.0, JWT, Zod} \\
     \textbf{Data \& Infra}{: PostgreSQL (row-level security, pgvector), MySQL, Supabase, Redis (BullMQ), SQLite, Drizzle ORM, S3/MinIO, Docker Compose} \\
     \textbf{Testing \& Tooling}{: Vitest, Playwright end-to-end tests, pytest, GitHub Actions CI, Git, Postman} \\
     \textbf{Core CS}{: Data Structures \& Algorithms, OOP, DBMS, Operating Systems, Computer Networks} \\
    }}
\end{itemize}
\vspace{-8pt}
""",
    "aiml": r"""
\section{\textbf{Technical Skills}}
\begin{itemize}[leftmargin=0.15in, label={}]
    \small{\item{
     \textbf{Languages}{: Python, C++, TypeScript, JavaScript, SQL} \\
     \textbf{Machine Learning \& Deep Learning}{: PyTorch, scikit-learn, LightGBM, Hugging Face, CNNs, NLP, Pandas, NumPy} \\
     \textbf{LLMs \& GenAI}{: Claude and Gemini APIs, prompt caching, LLM-as-judge evaluation, embeddings with pgvector, Whisper, ElevenLabs} \\
     \textbf{Data \& Big Data}{: PostgreSQL, SQLite, Spark, PySpark, Hadoop, Hive} \\
     \textbf{Engineering}{: FastAPI, Next.js, WebSockets, Redis (BullMQ), Docker Compose, pytest, GitHub Actions CI, Git, Linux} \\
     \textbf{Core CS}{: Data Structures \& Algorithms, OOP, DBMS, Operating Systems, Computer Networks} \\
    }}
\end{itemize}
\vspace{-8pt}
""",
}

EXPERIENCE = r"""
\section{\textbf{Experience}}
\resumeSubHeadingListStart
    \resumeSubheading
      {Wells Fargo}
      {May 2026 - July 2026}
      {Technology Program Intern}
      {\textbf{Hyderabad, India}}
      \resumeItemListStart
        % TODO (blocking): name the real stack in bullet 1, e.g. "using <language>, <framework> and <database>".
        % TODO: if your work was implementation rather than design, rewrite bullet 3 around what you built.
        \item {Built the \textbf{MQ Situation Room} for the \textbf{Enterprise Finance Technology} Operations Insights team, a centralized observability platform surfacing real-time health of \textbf{IBM MQ} queue managers, channels, and queues across production environments.}
        \item {Delivered \textbf{proactive alerting, queue-depth visualization, and anomaly detection} over live MQ channel state, including HA/DR status tracking and utilization metrics, consolidating scattered manual checks into a single triage view and reducing incident response time.}
__WB3__      \resumeItemListEnd
    \resumeSubheading
      {Dholakia Ventures}
      {Feb 2026 - May 2026}
      {AI Systems \& Development Intern}
      {\textbf{Surat, India}}
      \resumeItemListStart
        \item {Engineered a full-stack VC deal-flow platform in \textbf{Next.js} and \textbf{TypeScript} on \textbf{PostgreSQL}, shipping \textbf{32 REST API endpoints} over a \textbf{23-table} normalized schema (27K+ LOC) with a drag-and-drop Kanban pipeline, real-time collaboration, and full audit logging.}
        \item {Secured multi-tenant access for \textbf{admin, partner, and analyst} roles using \textbf{84 row-level-security policies} and edge middleware, and implemented \textbf{Google OAuth 2.0} with server-side token refresh for per-user Gmail and Calendar access.}
        \item {Automated inbound deal ingestion via the \textbf{Gmail API} and \textbf{Gemini}, using a keyword pre-filter to cut LLM calls before structured company extraction, and built a portfolio analytics dashboard with DOCX/PDF/XLSX export, \textbf{reducing investment screening from 1 week to a few hours}.}
      \resumeItemListEnd
\resumeSubHeadingListEnd
\vspace{-9mm}
"""

P = {}
# TODO before sending: push AI_JOB (Waypoint) and LLMSecurityAuditor to GitHub and replace the
# profile-root links below with the repo URLs. Recruiters do click.
P["waypoint"] = r"""
    \resumeProject
    {\textbf{Waypoint} $\vert$ \emph{Next.js, TypeScript, PostgreSQL + pgvector, Redis/BullMQ, Docker}}
    {AI Career Agent: Job Ingestion, Matching and Tracking}
    {\href{https://github.com/aayush4jha}{GitHub}}
    {Oct 2026}
    \resumeItemListStart
    \item {Built a \textbf{pnpm monorepo} (Next.js 16, 7 typed packages, a worker; \textbf{23.7K lines of TypeScript}) that ingests postings from \textbf{Greenhouse, Lever and Ashby} APIs, normalizes and de-duplicates them, and ranks matches with \textbf{pgvector} embeddings, \textbf{pg\_trgm} search and an explainable scoring engine.}
    \item {Ran ingest, verify, embed, agent, notify and resume-parsing work as \textbf{six BullMQ queues on Redis}; put the LLM behind a provider abstraction with \textbf{heuristic fallbacks}, cost tracking and an \textbf{eval harness}; AES-256-GCM resume encryption, \textbf{Vitest + Playwright} tests, \textbf{Docker Compose} infra.}
    \resumeItemListEnd
    \vspace{-2mm}
"""
P["auditor"] = r"""
    \resumeProject
    {\textbf{LLM Security Auditor} $\vert$ \emph{Python, Semgrep, pytest, GitHub Actions}}
    {Security Scanner for LLM and Agentic Applications}
    {\href{https://github.com/aayush4jha}{GitHub}}
    {Oct 2026}
    \resumeItemListStart
    \item {Built a CLI that audits LLM apps against the \textbf{OWASP Top 10 for LLM and Agentic Applications}: \textbf{55 checks} over prompts, code, tool and MCP definitions, logs and dependencies, reported as JSON, Markdown and \textbf{SARIF} for GitHub code scanning.}
    \item {Added an \textbf{LLM judge} (agreement measured with \textbf{Cohen\textquotesingle s kappa}) and an allow-listed, rate-limited probe engine that confirms flaws with benign attacks; \textbf{12.5K lines} of typed Python, \textbf{6.5K lines of tests}, CI on \textbf{GitHub Actions} (ruff, mypy, pytest).}
    \resumeItemListEnd
    \vspace{-2mm}
"""
P["gurukul"] = r"""
    \resumeProject
    {\textbf{Gurukul AI} $\vert$ \emph{Next.js, TypeScript, PostgreSQL, Drizzle, Playwright}}
    {AI-Native JEE Preparation Platform}
    {\href{https://github.com/aayush4jha/AI-Tutor}{GitHub}}
    {Nov 2026}
    \resumeItemListStart
    \item {Built a JEE prep platform (\textbf{21K lines of TypeScript}) with a dated course planner, narrated lectures, timed tests with real JEE marking, mastery tracking and an \textbf{LLM tutor} with per-student daily limits.}
    \item {Implemented \textbf{four-role access} (student, educator, reviewer, admin) with a review-and-publish workflow and audit log, background jobs that export lectures to \textbf{MP4 via headless Chromium}, and \textbf{7 Playwright end-to-end suites}.}
    \resumeItemListEnd
    \vspace{-2mm}
"""
P["assistai"] = r"""
    \resumeProject
    {\textbf{AssistAI} $\vert$ \emph{FastAPI, WebSockets, Next.js, SQLite}}
    {Real-Time AI Assistant for Live Conversations}
    {\href{https://github.com/aayush4jha}{GitHub}}
    {Mar 2026 - Apr 2026}
    \resumeItemListStart
    \item {Built a low-latency pipeline streaming live speech over \textbf{WebSockets} to a \textbf{FastAPI} backend and returning context-aware answers with \textbf{first token under 1 second}, rendered in a draggable overlay usable over Zoom, Meet, and Teams.}
    \item {Cut per-session LLM cost through \textbf{heuristic-first intent and domain classification} with an LLM fallback only for ambiguous turns, plus \textbf{prompt caching} on the system prompt; persisted sessions, transcripts, and per-turn latency in \textbf{SQLite}.}
    \resumeItemListEnd
    \vspace{-2mm}
"""
P["veyo"] = r"""
    \resumeProject
    {\textbf{Veyo AI} $\vert$ \emph{Next.js, WebRTC, FFmpeg, Whisper, ElevenLabs}}
    {AI-Powered Automated Video Testimonial Generator}
    {\href{https://github.com/aayush4jha/Veyo---testimonial-to-reel}{GitHub}}
    {Feb 2026}
    \resumeItemListStart
    \item {Developed an autonomous testimonial generation system using \textbf{Next.js}, \textbf{WebRTC}, and \textbf{FFmpeg}, running real-time customer interviews with an \textbf{AI avatar} and \textbf{cutting manual video production effort by 80\%}.}
    \item {Built a video processing pipeline integrating \textbf{Whisper} (speech-to-text), \textbf{ElevenLabs} (text-to-speech), and LLM-based adaptive questioning, with highlight extraction, silence trimming, face tracking, and auto-captioning to output \textbf{9:16 reels} with zero manual editing.}
    \resumeItemListEnd
    \vspace{-2mm}
"""
P["truevoice"] = r"""
    \resumeProject
    {\textbf{TrueVoice} $\vert$ \emph{PyTorch, CNNs, Hugging Face}}
    {Real-Time Deepfake Voice Detection Browser Extension}
    {\href{https://github.com/aayush4jha/Echelon-2026}{GitHub}}
    {Jan 2026 - Feb 2026}
    \resumeItemListStart
    \item {Shipped a browser extension performing live analysis of tab audio (Google Meet, Zoom, YouTube) through an end-to-end pipeline of audio capture, \textbf{16 kHz} resampling, spectrogram feature extraction, and API-based inference, returning a verdict \textbf{within 15 seconds}.}
    \item {Trained and deployed an ensemble of anti-spoofing models (\textbf{Mel-spectrogram CNN, LFCC-CNN, RawNet}) on \textbf{Hugging Face}, tuning decision thresholds to reach \textbf{95.14\% accuracy} and \textbf{2.82\% EER} on ASVspoof-style benchmarks.}
    \resumeItemListEnd
    \vspace{-2mm}
"""
P["entity"] = r"""
    % TODO: add the event's full name and your final rank/score if it helps (e.g. "Top N of M teams").
    \resumeProject
    {\textbf{Business Entity Resolution (ML Challenge 2026)} $\vert$ \emph{Python, LightGBM}}
    {Matching Noisy Business Records Across Three Sources}
    {}
    {Sep 2026}
    \resumeItemListStart
    \item {Matched business records across 3 sources (\textbf{7.64M} training pairs; Indic-script transliterations, aliases, address noise) using \textbf{compound-key TF-IDF blocking} that raised candidate recall from \textbf{0.992 to 0.995} while shrinking the candidate set.}
    \item {Scored candidates with a \textbf{two-stage LightGBM} model using graph-context (sibling-consensus) features and one-to-one assignment tuned for macro F0.5; synthetic neighbouring-address decoys taught it to reject same-street hard negatives.}
    \resumeItemListEnd
    \vspace{-2mm}
"""

ACHIEVEMENTS = r"""
\resumeSubHeadingListEnd
\vspace{-7mm}

\section{\textbf{Leadership \& Achievements}}
\vspace{1mm}
\begin{itemize}[leftmargin=3ex, rightmargin=2ex, noitemsep, labelsep=1.2mm, itemsep=0.4mm]
  \small
  \item \textbf{Student General Secretary, SVNIT Surat} \hfill \textbf{Jul 2026 - May 2027}
  \item \textbf{Winner, HackTheTank 3.0:} 1st place among 45 teams and 1000+ participants \hfill \textbf{Feb 2026}
  \item \textbf{Runner-Up, DotSlash 9.0:} National-level hackathon organized by Ashine, SVNIT \hfill \textbf{Mar 2026}
  \item \textbf{Finalist, Echelon 2026:} Top 10 teams out of 45 \hfill \textbf{Jan 2026}
  \item \textbf{Amazon ML Summer School 2025:} Selected nationwide; 8 modules taught by Amazon scientists \hfill \textbf{Aug 2025}
  % TODO: add your solved count, e.g. "; 500+ problems solved". Never leave a placeholder in the PDF.
  \item \textbf{LeetCode:} Rating \textbf{1843}, top \textbf{6.1\%} of problem solvers worldwide \hfill \textbf{Ongoing}
\end{itemize}
\vspace{-10pt}

\end{document}
"""

wb3 = r"""        \item {Designed the full dashboard specification and component system (12-column responsive layout, status-chip states, detail drawers) and drove it end to end from wireframe to stakeholder review.}
"""

VARIANTS = {
    "SDE": ("Software Engineering", "sde", ["waypoint", "auditor", "assistai"]),
    "FullStack": ("Full Stack", "fullstack", ["waypoint", "gurukul", "assistai"]),
    "AIML": ("AI/ML Engineering", "aiml", ["auditor", "truevoice", "entity"]),
    "VoiceAI": ("Voice / Applied AI", "aiml", ["veyo", "assistai", "truevoice"]),
}

for suffix, (title, skills_key, projects) in VARIANTS.items():
    fname = f"Aayush_Jha_{suffix}.tex"
    body = PREAMBLE.replace("__TITLE__", title).replace("__FILE__", fname)
    body += SKILLS[skills_key] + EXPERIENCE.replace("__WB3__", "        % Wells bullet 3 (dashboard design spec) cut for space; text kept in build_resumes.py (wb3)\n")
    body += "\n\\section{\\textbf{Projects}}\n\\resumeSubHeadingListStart\n"
    body += "".join(P[p] for p in projects)
    body += ACHIEVEMENTS
    (OUT / fname).write_text(body)
    print("wrote", fname)
