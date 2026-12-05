#!/usr/bin/env python3
"""Build SILENCES.md from RECORD.md, so the ledger of silence can't drift from the record.

RECORD.md supplies the entry number, its state, the date it entered that state, the "as of"
date, and what left the giver's hands (the ledger table). This file supplies only what
RECORD doesn't hold as fields: who holds the seat, the question it holds, and what closes it.

    python tools/build_silences.py           # write SILENCES.md
    python tools/build_silences.py --check   # exit 1 if SILENCES.md is out of date

The script refuses to run if an open entry in RECORD has no seat below, if an entry below
isn't open in RECORD, or if its own day count disagrees with RECORD's.
"""
import re
import sys
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RECORD = ROOT / "RECORD.md"
OUT = ROOT / "SILENCES.md"

# Who holds each seat, the question it holds, and what closes it. Names follow SEATS.md's
# naming gate: public officials from dated public pages, private people only beside a
# question a document anchors, private staff who only relay mail by role.
SEATS = {
    2:  ("Kone", "Joshua Ferdinandus, Operations Manager",
         "Was the January 23, 2025 written refusal answered in writing, and by whom?",
         "A written answer from Kone. Delivery of the refusal is itself unconfirmed in writing (entry 2's caveat)."),
    4:  ("IUEC Local 131", "Marvin L. Regensberg, Business Representative",
         "Was the binder handed over June 2, 2025 entered in the Local's records or minutes?",
         "A written answer from the Local."),
    5:  ("Kone management; IUEC Local 131", "not identified (SEATS.md: `[GAP]`)",
         "Was the gifted safety template evaluated, adopted, or declined, and is that recorded?",
         "A sentence from Kone management."),
    12: ("IUEC outside counsel", "O'Donoghue & O'Donoghue",
         "What did counsel do with an unconditional waiver paired with an analysis that asked only for review?",
         "None sought. The sent copy of the closure email hasn't been found (RECORD open item 1)."),
    16: ("IUEC, Office of the General President", "Jim Chapman III, General President",
         "Was the Local's September 2, 2026 reply, forwarded unedited, received?",
         "An acknowledgment from the office."),
    17: ("IUEC, Office of the General President", "Jim Chapman III, General President",
         "The complaint's questions (a) through (d) about the Business Representative seat.",
         "A written answer to (a)-(d)."),
    19: ("IUEC, Office of the General President", "Jim Chapman III, General President",
         "The supplement's two requests: entry with Charge 5 and a section 2 preferral for hearing by the GEB; Local contact limited to section 4 notices.",
         "A written answer to both requests."),
    20: ("NNSA Employee Concerns Program", "sent to ecp@nnsa.doe.gov and the DOE HQ ECP (Yissel Castanon, Director, per the Nov 2024 list)",
         "Will the concern receive a determination or a case number?",
         "A case number or determination. DOE's September 2026 list gives ecp@nnsa.doe.gov as Savannah River's office, so this may be the giver's own misaddress (RECORD open item 16)."),
    22: ("Business Agents of 74 Locals", "not named; blind-copied, listed in the IUEC's own directory",
         "Each seat's judgment under Art. XVIII section 2, and whether the draft decontamination procedure is used or bettered.",
         "Any seat's written judgment, or word that its Local already trains for the hazard."),
    23: ("Members of Local 131; IUEC, Office of the General President", "the membership (not named); Jim Chapman III, General President",
         "Will either unsigned section 3 charge form be signed, filed, or declined?",
         "A signed charge, a filing, or a written decline."),
    26: ("IUEC Regional Director; IUEC headquarters", "Newton J. Blanchard IV, Regional Director; Larry J. McGann, General Secretary-Treasurer (iuechdq@iuec.org)",
         "Was the request for the giver's complete union record, with its preservation notice, received?",
         "Confirmation of receipt, then the record."),
    27: ("NEIEP", "the Payroll Administrator (role only), for the Board of Trustees: John Faure, Chairman; Larry J. McGann, Co-Chairman",
         "How does a member follow DOE O 221.1B on a federal jobsite and the union contract, and what protects a member who uses stop-work authority?",
         "A written answer, or the name of the body that holds the question."),
    28: ("NEIEP Board of Trustees", "John Faure, Chairman; Larry J. McGann, Co-Chairman",
         "Will the refused Mechanic CE payment be placed before the Trustees, and recorded as refused, not unclaimed?",
         "Written action by the Trustees."),
    29: ("NEIEP Board of Trustees", "John Faure, Chairman; Larry J. McGann, Co-Chairman",
         "The five questions: does any NEIEP course teach this hazard; whose duty the training is; what a CE completion payment certifies; whether a refused payment can be closed without the Trustees; will they answer in writing.",
         "A written answer from the Trustees, or the name of the body that holds them."),
    30: ("Every seat at once (To 9, Cc 8, Bcc 74)", "each holder named in the message, as listed in SEATS.md",
         "Who holds the duty to train an elevator mechanic for rodent contamination in a hoistway, and to pay for the wait while it's handled?",
         "Any seat's written answer to the root question."),
    32: ("OGIS, National Archives (the federal FOIA ombudsman)", "the office (automatic replies only; no staff member has written)",
         "Will OGIS help obtain an estimated completion date and rolling release on FOIA 26-00666-PV?",
         "A staff reply from OGIS."),
    # Answered in part, with the question still open.
    1:  ("IUEC Local 131", "Marvin L. Regensberg, Business Representative",
         "Representation in writing for a refusal of unsafe work; Art. XXVIII Par. 4 and Art. XXVII Par. 4 were never named.",
         "A written answer naming the contract's protections."),
    3:  ("Kone", "Brad Smith, General Manager; Jacob Osterman, Regional Safety Director (assigned)",
         "\"Whose permit are we on?\": what the custody review concluded, and where it's recorded.",
         "The permit record, December 2024 to March 2025."),
    6:  ("IUEC Local 131", "the Local's office",
         "The Local wrote it \"cannot find your withdraw letter\"; the binder handed over June 2 has no word.",
         "A written answer on the withdrawal and the binder."),
    9:  ("IUEC", "the page administrator (not identified)",
         "The public post was left up, with comments locked; no word on its content.",
         "Any written response."),
    10: ("IUEC, Office of the General President (referred by EIWPF)", "Frank J. Christensen held the seat then; Jim Chapman III holds it now",
         "The account, timeline, and framework referred on December 30, 2025.",
         "A written answer from the office."),
    11: ("New Mexico OSHA", "the Compliance Support Specialist (role only)",
         "Contact only; no case opened; the state plan doesn't reach DOE contractor employees.",
         "A jurisdiction answer in writing."),
    13: ("The eleven omnibus addresses", "as listed in SEATS.md",
         "The published account, August 29, 2026; only the OIG answered.",
         "A written answer from any other seat."),
    14: ("DOE Office of Inspector General", "Sarah Nelson, performing the duties of the Inspector General (DOE-OIG-26-32, April 2026)",
         "Complaint 25-0737-C: the date of closure, its basis, and whether the safety allegation was referred under DOE O 221.1B.",
         "Those three facts in writing, or the name of the office that holds them."),
    15: ("IUEC Local 131", "the Local's office",
         "The OIG exchange; the Local's only answer was to the giver alone.",
         "A written answer on the record."),
    18: ("Members of Local 131", "the membership (not named)",
         "The notice asking that charges be brought against both the Business Representative and the giver; only the accused replied.",
         "Any member's written answer."),
    21: ("NNSA FOIA", "Paula Vigil, who acknowledged the request",
         "The Building 9980 records for 2025 (FOIA 26-00666-PV); the 20-working-day response period has passed.",
         "The records, or a determination."),
    31: ("NNSA FOIA", "Paula Vigil, Government Information Specialist",
         "An estimated completion date for FOIA 26-00666-PV under 5 U.S.C. 552(a)(7)(B), and rolling release; the update promised Oct 21 \"at the end of next week\" hasn't arrived.",
         "The promised update, an estimated date, or the records."),
    33: ("DOE FOIA-Central (for the Office of Inspector General)", "the office",
         "The OIG's file on 25-0737-C; the emailed request was returned the same day with a pointer to foia.gov.",
         "None sought from the office. Refiling at foia.gov is the giver's step (RECORD open item 17)."),
    25: ("Board of Trustees, EC Annuity & 401(k) Retirement Plan", "via the NEI Benefits Office",
         "The appeal is queued for December 8, 2026; the expedited-review request, and who declined it, are unanswered.",
         "The Trustees' decision, and the name of whoever declined expedited review."),
}

MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def parse_date(s):
    return datetime.strptime(s.strip(), "%b %d, %Y").date()


def fmt(d):
    return f"{MONTHS[d.month - 1]} {d.day}, {d.year}"


def load():
    text = RECORD.read_text(encoding="utf-8")
    m = re.search(r"from the table's own dates, as of (\w+ \d+, \d{4})", text)
    if not m:
        sys.exit("RECORD.md: the time-in-state 'as of' date wasn't found")
    as_of = datetime.strptime(m.group(1), "%B %d, %Y").date()

    tis = {}
    start = text.index("**Time in state**")
    for line in text[start:].splitlines():
        r = re.match(r"\| (\d+) \| ([A-Z]+) — ([^|]+?) \| (\w{3} \d+, \d{4}) \| (\d+) \|", line)
        if r:
            tis[int(r.group(1))] = (r.group(2), r.group(3).strip(), parse_date(r.group(4)), int(r.group(5)))
        elif tis and not line.startswith("|"):
            break

    ledger = {}
    lstart = text.index("## 2. Gift ledger")
    for line in text[lstart:text.index("**Balance", lstart)].splitlines():
        cells = [c.strip() for c in line.split("|")]
        if len(cells) > 6 and cells[1].isdigit():
            ledger[int(cells[1])] = cells[3]
    return as_of, tis, ledger


def plain(s, limit=220):
    s = re.sub(r"~~.*?~~", "", s)
    s = re.sub(r"\*[^*]*corrected[^*]*\*", "", s, flags=re.I)
    s = re.sub(r"\(\s*\)", "", s)
    s = re.sub(r"\s+", " ", s.replace("**", "")).strip(" ;,")
    s = re.sub(r" ([,.;])", r"", s)
    return s if len(s) <= limit else s[: limit - 1].rsplit(" ", 1)[0] + "…"


def build():
    as_of, tis, ledger = load()
    open_ids = set(tis)
    missing = sorted(open_ids - set(SEATS))
    extra = sorted(set(SEATS) - open_ids)
    if missing or extra:
        sys.exit(f"Out of step with RECORD. Open entries with no seat here: {missing}. Seats here not open in RECORD: {extra}.")
    for n, (_, _, since, days) in tis.items():
        if (as_of - since).days != days:
            sys.exit(f"Entry {n}: RECORD says {days} days, the dates give {(as_of - since).days}.")

    silent = sorted((n for n in tis if tis[n][0] == "DELIVERED"), key=lambda n: (tis[n][2], n))
    partial = sorted((n for n in tis if tis[n][0] != "DELIVERED"), key=lambda n: (tis[n][2], n))

    def table(ids):
        rows = ["| Entry | Seat | Who holds it | What was sent | The question | Sent | Days | What closes it |",
                "|---|---|---|---|---|---|---|---|"]
        for n in ids:
            seat, holder, question, closes = SEATS[n]
            state, detail, since, days = tis[n]
            rows.append(f"| {n} | {seat} | {holder} | {plain(ledger.get(n, ''))} | {question} | {fmt(since)} | {days} | {closes} |")
        return "\n".join(rows)

    over_year = sum(1 for n in silent if tis[n][3] > 365)
    mid = sum(1 for n in silent if 90 < tis[n][3] <= 365)
    recent = len(silent) - over_year - mid

    return f"""# Silences — Building 9980

*Kevin Mears · as of {fmt(as_of)}. Generated by `tools/build_silences.py` from
[RECORD.md](RECORD.md): its ledger and its time-in-state table supply every entry, date,
and day count, and the script refuses to run if they disagree. Who holds each seat comes
from [SEATS.md](SEATS.md) and follows its naming gate. A silence is entered against the
office as it was held then. It says nothing about why.*

**{len(silent)} silences.** {over_year} over a year, {mid} between 91 and 365 days,
{recent} under 91 days. Oldest first.

## Sent, with no answer in writing

{table(silent)}

## Answered in part, with the question still open

These seats wrote back, referred, or acted, but the question each one holds is still open.

{table(partial)}

## Closed, and not counted here

Entries 8 and 24 are disposed: the OIG closed complaint 25-0737-C in writing, and the
Plan denied the hardship request with provisions cited. Entry 7 went to a misspelled
address, and that error is the giver's own. See [RECORD.md](RECORD.md).

## The silences that are the giver's own

See [QUESTIONS.md](QUESTIONS.md#silences-that-are-mine): the unanswered NEIEP letter of
September 2025, the misaddressed Governor letters, the unconfirmed delivery of the January
23, 2025 refusal, the September 5, 2026 concern, which may have gone to the wrong
field office (RECORD open item 16), and the OIG file request returned on October 21,
2026, with no refiling in this record (RECORD open item 17).
"""


def main():
    page = build()
    if "--check" in sys.argv:
        current = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        if current != page:
            sys.exit("SILENCES.md is out of date; run tools/build_silences.py")
        print("SILENCES.md matches RECORD.md")
        return
    OUT.write_text(page, encoding="utf-8", newline="\n")
    print(f"wrote {OUT.name}")


if __name__ == "__main__":
    main()
