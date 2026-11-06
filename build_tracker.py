"""Build tracker.xlsx from tracker_data.py.

Re-running overwrites tracker.xlsx, so after you start logging applications, edit the
spreadsheet directly and stop re-running this (or move your edits into tracker_data.py first).
"""
import sys
from pathlib import Path
from urllib.parse import quote

from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

sys.path.insert(0, str(Path(__file__).parent))
from tracker_data import COMPANIES, OPENINGS, VERIFIED  # noqa: E402

OUT = Path(__file__).parent / "tracker.xlsx"
HEADER_FILL = PatternFill("solid", fgColor="1F3A5F")
HEADER_FONT = Font(bold=True, color="FFFFFF")
WRAP = Alignment(wrap_text=True, vertical="top")
STATUSES = ["Not started", "Not applied", "Verify first", "Ask you", "Ask CDC", "Applied", "Referral asked",
            "Referred", "OA received", "OA done", "Interview", "Offer", "Rejected", "Closed", "Watching", "Withdrawn"]
PRIORITY_ORDER = {"P0": 0, "P1": 1, "P2": 2, "P3": 3, "Ask you": 4, "Watch": 5}


def li_search(*terms):
    return "https://www.linkedin.com/search/results/people/?keywords=" + quote(" ".join(terms))


def style_header(ws, headers, widths):
    ws.append(headers)
    for i, w in enumerate(widths, start=1):
        c = ws.cell(row=1, column=i)
        c.fill, c.font, c.alignment = HEADER_FILL, HEADER_FONT, Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = "C2"
    ws.row_dimensions[1].height = 32


def score(o):
    b, c, f, od, u, d = o[13:19]
    return round(20 * (0.2 * b + 0.2 * c + 0.2 * f + 0.15 * od + 0.15 * u + 0.1 * d))


wb = Workbook()

# ---------------- Openings ----------------
ws = wb.active
ws.title = "Openings"
headers = ["Rank", "Company", "Role", "Domain", "Location", "Duration", "Stipend (Rs/month)", "Application Deadline",
           "Eligibility", "Application Link", "Recruiter/Referral", "Priority", "Status", "Next action",
           "Score (/100)", "Brand 1-5", "Comp 1-5", "Fit 1-5", "Shortlist odds 1-5", "Urgency 1-5", "Duration fit 1-5",
           "Stipend source", f"Evidence (verified {VERIFIED})", "Resume to send", "SVNIT alumni search", "Recruiter search"]
widths = [6, 20, 34, 14, 26, 22, 22, 22, 30, 38, 34, 9, 13, 44, 9, 7, 7, 7, 9, 8, 9, 26, 34, 11, 22, 22]
style_header(ws, headers, widths)

rows = sorted(OPENINGS, key=lambda o: (PRIORITY_ORDER.get(o[10], 9), -score(o)))
for rank, o in enumerate(rows, start=1):
    (company, role, domain, loc, dur, stipend, deadline, elig, link, route, prio, status, nxt,
     b, c, f, od, u, d, stip_src, evidence, resume) = o
    r = ws.max_row + 1
    co = company.split(" (")[0]
    ws.append([rank, company, role, domain, loc, dur, stipend, deadline, elig, link, route, prio, status, nxt,
               None, b, c, f, od, u, d, stip_src, evidence, f"Aayush_Jha_{resume}.pdf",
               "alumni search", "recruiter search"])
    ws.cell(row=r, column=15).value = f"=ROUND(20*(0.2*P{r}+0.2*Q{r}+0.2*R{r}+0.15*S{r}+0.15*T{r}+0.1*U{r}),0)"
    for col, url in ((10, link), (25, li_search('"Sardar Vallabhbhai National Institute of Technology"', co)),
                     (26, li_search(co, "university recruiter India"))):
        cell = ws.cell(row=r, column=col)
        if url.startswith("http"):
            cell.hyperlink, cell.font = url, Font(color="0563C1", underline="single")
    for col in range(1, len(headers) + 1):
        ws.cell(row=r, column=col).alignment = WRAP

last = ws.max_row
dv = DataValidation(type="list", formula1='"' + ",".join(STATUSES) + '"', allow_blank=True)
ws.add_data_validation(dv)
dv.add(f"M2:M{last + 200}")
ws.conditional_formatting.add(f"L2:L{last}", CellIsRule(operator="equal", formula=['"P0"'], fill=PatternFill("solid", fgColor="F8CBAD")))
ws.conditional_formatting.add(f"L2:L{last}", CellIsRule(operator="equal", formula=['"P1"'], fill=PatternFill("solid", fgColor="FFE699")))
ws.conditional_formatting.add(f"M2:M{last}", FormulaRule(formula=[f'OR(M2="Offer",M2="Interview",M2="OA received")'], fill=PatternFill("solid", fgColor="C6EFCE")))
ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}{last}"

# ---------------- Companies ----------------
wc = wb.create_sheet("Companies")
style_header(wc, ["Company", "Tier", "Category", f"State on {VERIFIED}", "Realistic route in",
                  "Reported intern stipend (Rs/month, confidence)", "Stipend source", "Interview process (source)"],
             [22, 6, 18, 52, 26, 30, 24, 56])
for row in COMPANIES:
    wc.append(list(row))
    for col in range(1, 9):
        wc.cell(row=wc.max_row, column=col).alignment = WRAP
wc.auto_filter.ref = f"A1:H{wc.max_row}"

# ---------------- Applications log ----------------
wa = wb.create_sheet("Applications")
style_header(wa, ["Date applied", "Company", "Role", "Job ID / link", "Resume version", "Referred by (only if they actually referred)",
                  "Status", "Last update", "Next step", "Next step due", "Notes"],
             [12, 20, 30, 34, 14, 26, 14, 12, 30, 12, 40])
dv2 = DataValidation(type="list", formula1='"' + ",".join(STATUSES) + '"', allow_blank=True)
wa.add_data_validation(dv2)
dv2.add("G2:G500")

# ---------------- Outreach log ----------------
wo = wb.create_sheet("Outreach")
style_header(wo, ["Date sent", "Company", "Person", "Their role", "LinkedIn / email (public only)", "Relationship (SVNIT alum / NIT alum / none)",
                  "Channel", "Message (template #)", "Ask", "Follow-up 1 due", "Follow-up 2 due", "Response", "Outcome"],
             [11, 18, 22, 22, 34, 18, 12, 12, 20, 12, 12, 26, 20])
dv3 = DataValidation(type="list", formula1='"LinkedIn note,LinkedIn message,InMail,Email,Referral portal,Other"', allow_blank=True)
wo.add_data_validation(dv3)
dv3.add("G2:G1000")

# ---------------- How to use ----------------
wh = wb.create_sheet("How to use")
for line in [
    "Openings: sorted by Priority, then Score. Score is a live formula: change the six 1-5 inputs and it recomputes.",
    "Score = 20 x (0.20 Brand + 0.20 Comp + 0.20 Fit + 0.15 Shortlist odds + 0.15 Urgency + 0.10 Duration fit).",
    "Priority: P0 = apply/act today or tomorrow; P1 = this week; P2 = by Nov 15; P3 = backups; Watch = no posting yet.",
    "Status has a dropdown. Update it the same day anything changes.",
    "Applications: one row per submitted application. Check here before applying to avoid duplicates.",
    "Outreach: one row per message. Max 2 follow-ups per person, 4-5 working days apart.",
    "Alumni/Recruiter search links open LinkedIn people searches; you need to be logged in.",
    "Stipends: only figures with a named source. 'Reported' = self-reported (LeetCode/Glassdoor), not official.",
    f"All openings were checked live on {VERIFIED}. Re-check a link before applying; postings close without notice.",
]:
    wh.append([line])
wh.column_dimensions["A"].width = 130

wb.save(OUT)
print(f"wrote {OUT} with {len(rows)} openings and {len(COMPANIES)} companies")
