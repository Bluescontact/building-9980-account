# Changes — what was corrected, and when

*Created October 15, 2026. The version history, the superseded wording, and the
corrections list used to sit on the front of the README, ahead of the finding. They were
moved here, unedited, so the front page can open on the questions
([QUESTIONS.md](QUESTIONS.md)) and the finding ([README.md](README.md)). Nothing in this
file was rewritten; each block below is the text as it stood in Version 3.1, under a
heading that says where it came from. Newest change first.*

## October 15, 2026 — the NEIEP entries, the front page, this file

- **NEIEP entered.** The training account enters the record: RECORD timeline rows
  Dec 14–15, 2023 through Oct 15, 2026, ledger entries 27 (Apr 6, 2026, the refused
  payment and two questions, silence) and 28 (Oct 15, 2026, the refusal restated and
  escalation to the Board of Trustees requested), a fifteenth venue, a closing condition,
  and open item 15. The balance is recounted: twenty-eight entries, thirteen delivered
  into silence.
- **The message as sent carried two stale rows.** The Record of Silence sent to NEIEP on
  Oct 15 dated the binder May 14, 2025 and counted the Jun 2 withdrawal as silence. Both
  were corrected on Sep 28 (entries 4 and 6); the stale forms came from a working ledger
  older than that correction. Entered in RECORD as sent, and in open item 15.
- **NEIEP entry 29, the same afternoon.** The five questions went to NEIEP at 20:17 UTC,
  closing open item 15. Their link to QUESTIONS.md was dead until this restatement was
  pushed.
- **The group message, entry 30, the same evening.** Sent 21:03 UTC to every seat at once,
  each holder named. Its link went out as a Google redirect (the visible address is right).
  SEATS gains NEIEP's Board, the GST's two roles, the IUEC Director of Safety, and the
  Sandia Field Office ECP mailbox. RECORD gains the routing finding (open item 16) and a
  caveat on entry 20. QUESTIONS gains the group row, the named closers, and two of the
  giver's own silences.
- **Returns synced, Oct 15 evening.** One: the OIG Hotline's automated acknowledgment of
  the group message (21:04 UTC), entered as a delivery fact; no state moves. No bounces.
- **SILENCES.md added**, generated from RECORD by `tools/build_silences.py`, which refuses
  to run if RECORD's entries, dates, and day counts disagree with each other or with the
  seat map. Run `python tools/build_silences.py --check` before each restatement.
- **Time in state recomputed** as of Oct 15, 2026. The Sep 25 table it replaces is kept
  below.
- **The front page.** [QUESTIONS.md](QUESTIONS.md) added: every open question, the seat
  that holds it, what came back, and its age, set side by side. The README now opens on
  a pointer to it, then the finding.
- **Not yet done.** [MANIFEST.sha256](MANIFEST.sha256) still holds the Version 3.1
  digests; it is regenerated when this restatement is committed.

## From RECORD §2 — the time-in-state table as of September 25, 2026

**Time in state** (days each open entry has sat in its current state, computed by script
from the table's own dates, as of September 25, 2026 — the measurement that converts
"the process is slow" from testimony into record):

| Entry | State | In this state since | Days |
|---|---|---|---|
| 1 | RESPONDED — open | Jan 22, 2025 | 611 |
| 2 | DELIVERED — silence | Jan 23, 2025 | 610 |
| 3 | RESPONDED — open | Feb 28, 2025 | 574 |
| 4 | DELIVERED — silence | Jun 2, 2025 | 480 (*corrected Sep 28, 2026 — was May 14, 2025, 499*) |
| 5 | DELIVERED — silence | May 21, 2025 | 492 |
| 6 | RESPONDED — open | Jun 3, 2025 | 479 (*corrected Sep 28, 2026 — was DELIVERED — silence, Jun 2, 2025, 480*) |
| 9 | RECEIVED — open | Nov 4, 2025 | 325 |
| 10 | REFERRED — open | Dec 30, 2025 | 269 |
| 11 | RESPONDED — open | Jan 16, 2026 | 252 |
| 12 | DELIVERED — silence | May 19, 2026 | 129 |
| 13 | RESPONDED — open | Aug 31, 2026 | 25 |
| 14 | RESPONDED — questions open | Sep 1, 2026 | 24 |
| 15 | RESPONDED — open | Sep 2, 2026 | 23 |
| 16 | DELIVERED — silence | Sep 2, 2026 | 23 |
| 17 | DELIVERED — silence | Sep 2, 2026 | 23 |
| 18 | RESPONDED — members silent | Sep 3, 2026 | 22 |
| 19 | DELIVERED — silence | Sep 3, 2026 | 22 |
| 20 | DELIVERED — silence | Sep 5, 2026 | 20 |
| 21 | RESPONDED — records pending | Sep 10, 2026 | 15 |
| 22 | DELIVERED — silence | Sep 5, 2026 | 20 |
| 23 | DELIVERED — silence | Sep 10, 2026 | 15 |
| 25 | RESPONDED — queued for Dec 8 | Sep 25, 2026 | 0 |
| 26 | DELIVERED — silence | Sep 24, 2026 | 1 |

The eleven silences, by age band: **three over a year** (610, 492, 480 days — the
Jan 23, 2025 written refusal, with the employer; the May 21 license, with the employer's
management and the Local jointly; the Jun 2 binder, with the Local), one at 91–365 (129
days — outside counsel), seven at 0–30 days. *Corrected Sep 28, 2026 — was: ~~"The twelve
silences, by age band: four over a year (610, 499, 492, 480 days … the May 14 packet, with
the Local's leadership; … the Jun 2 withdrawal, with the Local)"~~. The binder is dated
Jun 2, when it was handed over, and the withdrawal entry has the Local's Jun 3, 2025
written reply.* The record does not just count its silences; it ages them,
and the ages advance on their own.

## From the README — the version line, Version 3.1 (September 28, 2026)

**Kevin Mears · Building 9980, Sandia National Laboratories · Version 3.1 · corrected
September 28, 2026** — see [Corrections, September 28, 2026](#corrections-september-28-2026)
below. The author went back through the primary documents in September 2026, and this
version corrects the repository against them. Each corrected passage keeps the superseded wording readable beside
the correction, except where earlier wording named or characterized a private person;
that wording was removed, not kept.

*Superseded Sep 28, 2026 — the Version 3 line, kept as history:* "Version 3 · restated
September 25, 2026 — the method advanced, and the record is restated under it: time in
state and aged-silence bands on every open entry (RECORD, after the Balance), the
deferral entry named as a kind (RECORD §4), the notice gap named as the route finding's
general form (LENS), the receipt rule made mechanical — and the recount it requires
caught the balance's own sub-counts lagging the table (nine responded, twelve into
silence; the published seven/twelve, then eight/thirteen, had drifted after entry 21
moved on Sep 10 — no state was ever wrong, the tally of them was; corrected in place).
Earlier the same day, as Version 2's last acts: the front page brought level, the union
records request (entry 26) and the Plan denial-and-appeal thread (entries 24–25) entered
whole at annuity/. Prior restatement September 3, 2026: the General President's name of
record, ledger counts, documentary bounds." (The Sep 28 recount is ten responded, eleven
into silence: the Local's Jun 3, 2025 written reply moved entry 6.)

## From the README's rules — the version paragraph

Corrections supersede prior filings in place; they are not confessed. ~~This is Version
2,~~ Version 2 was first stated September 1, 2026, on the OIG's written closure of
25-0737-C, and restated September 3, 2026 on the giver's own corrections; Version 3 was
restated September 25, 2026; this is Version 3.1, corrected September 28, 2026 — the
account is restated, and the version advances, the day any seat's document arrives.
Every characterization is refusable line by line. Not legal advice.

## From the README — the finding as worded in Version 3

<details>
<summary>Superseded Sep 28, 2026 — the Version 3 wording of this section, kept readable</summary>

*Why it was superseded: the DOE route was stated as a finding (it is a question); the
2022 poster deficiency was cited as never closed (the 2022 report itself says Sandia
posted the DOE poster, and the point is retracted); the site's confined-space
classification was called unanswered (it is in hand, dated Dec 24, 2024); the employer's
"will thus be paid for" was tied to the restriction period (it was written about the 26
hours before Feb 25); the apprentice payment was described as repaid wages (it was half
his union initiation dues, about $500); the Dec 29, 2025 email was "as referenced" (it is
in hand); the housing date was approximate.*

> The two findings below are the two faces of the sentence above: the cost finding is what
> goes unassigned when action happens without accounting, and the route finding is that the
> accounting channel — the Employee Concerns Program — is the part that was never
> transmitted. The acting channel worked.
>
> A subcontractor's elevator mechanic on a DOE site worked a hoistway that was later
> restricted pending permit-required confined space classification — whether it was
> permit-required during the prior months is a question the site has not answered. He
> reported safety twice in writing: a refusal on January 23, 2025, and a stop-work
> restriction on February 25, 2025. The first cost him income, as reported; the second
> stopped his work for a period whose compensation is not established — the employer's own
> email said the hours would be paid, and no record shows they were. The correction that
> followed his reports protected the parties going forward: the site, the general
> contractor, the employer. It did not protect the reporter — nor, until he personally
> repaid half the lost wages on his own account, his apprentice. No decision assigning
> that cost to the reporter appears in any record reviewed or returned by any seat. Seats
> with authority to decide it existed — 10 CFR 708's Office of Hearings and Appeals; the
> OIG under 41 U.S.C. §4712, whose three-year window has not yet run — and no record shows
> the question was ever put to them, because no record shows the route to them was ever
> transmitted to this worker before his reports. The
> cost has not been assigned; so far, it has defaulted. On his own account, entered at that
> discount, he was homeless within a month of leaving the trade and has been without a
> floor since. See COST.md.
>
> Underneath is the route finding. He cited OSHA — because OSHA was the name he had been
> given. The operative authority on a DOE site is 10 CFR 851, and no record in this account
> shows the route it provides (the Employee Concerns Program) was ever given **here** before
> the reports. DOE's standing practice is to
> transmit it: the §851.20(a)(10) poster, DOE O 442.1B's publicity duty, annual ECP notices
> at sites like Hanford. At SNL-NM, DOE's own May 2022 assessment found the wrong poster at
> every observed subcontracted construction project (D-NTESS-12) — displaying the incorrect
> poster "misinforms subcontract workers," in the assessor's words — and
> deficient ECP case handling (D-SFO-1), with no public closure. The non-transmission in
> this record is consistent with the same failure mode DOE documented at this site in 2022;
> whether it continued into Building 9980 in 2025 rests on this record's own exhibits, not
> on the 2022 finding. Thirteen venues tested, January 2025 through September 2026;
> every one that answered, answered with a jurisdiction or a procedure. In all that
> time one produced a case number — the OIG's, 25-0737-C, confirmed opened and already
> closed in the same breath (Dec 29, 2025, as referenced in the account's own filings) —
> and one produced a disposition: on September 1, 2026, the third day after the account was
> published to every seat at once, the OIG closed the complaint in writing, declining to
> state the date of closure, its basis, or whether the safety allegation was ever referred.
> The three questions asked in writing on August 31 stand open as the disposition's residue.
> The shape of the entry is the exhibit.

</details>

## Corrections, September 28, 2026

Each is marked in place where it applies, with the superseded wording kept readable.

1. **The binder.** The 40 photographs of May 14, 2025 show the binder's pages; the
   printed binder was handed to the Business Representative in person on June 2, 2025,
   with no receipt. Earlier text dated the delivery May 14.
2. **Last day, resignation, withdrawal.** May 14, 2025 was the last day on the job. The
   resignation from KONE and from Local 131 membership took effect May 21, 2025. His
   later writing, including the charges packet, gives June 2 as the withdrawal date. The
   Local replied in writing on June 3, 2025 that it could not find his withdrawal letter,
   so that ledger entry (6) is RESPONDED, not silence, and the Local's September 2, 2026
   email was not its first written reply since January 22, 2025. The ledger balance is
   recounted: ten responded, eleven into silence.
3. **Years in the trade.** He entered the trade, and Local 131, on October 11, 2018, and
   was in the trade about six and a half years, not eight; he served two years as the
   Local's Recording Secretary. The charges packet PDFs, and his September 24, 2026
   appeal as sent (annuity/THREAD.md), say "October 2017," "2017," or "eight years";
   those documents are not edited, and a note stands beside each.
4. **The 2022 poster point is retracted.** The 2022 report itself says Sandia posted the
   DOE poster. What stays is an open question: the report's line that construction
   managers "did not fully understand DOE's WSH jurisdiction" (p. 11) and its Employee
   Concerns Program deficiency (D-SFO-1). The report proves nothing about 2025.
5. **The DOE route is a question, not a finding.** He does not remember being given it
   and can find no record of it; whether it was given is asked of the records holders.
6. **The December 29, 2025 OIG email is in hand.** It was in the author's Gmail Trash
   and was recovered September 28, 2026. It confirms 25-0737-C was opened and is closed.
7. **The Gmail Trash ruling is reversed.** The September 9 mark that trashed threads
   stay trashed was reversed by the author on September 28, 2026; five threads were
   restored. Who moved them to Trash is not known.
8. **The September 5, 2026 NNSA concern** refers to an attached PDF but has no
   attachment; it links the published account and still carries a staging note.
9. **The hours are now carried.** 12 (rodent report) + 14 (site-ordered sewer shutdown)
   + 24 or 32 (confined-space delay; the binder says 32) = 50 to 58 hours, none paid.
   The employer's "will thus be paid for" was written about the first 26. During the
   restriction every hour he worked was paid; the loss was the gap to the crew's
   ten-hour days.
10. **The apprentice payment** was half of the apprentice's union initiation dues, about
    $500, roughly what he had lost in wages — not "half the lost wages repaid."
11. **Housing.** Put out of his housing without notice on July 25, 2025. No person is
    named, and earlier wording characterizing the person and the act is withdrawn.
12. **Retirement.** About $40,000 was the reachable portion, withdrawn; about $142,000 in
    annuity money is locked until retirement age; the September 2026 hardship request was
    rejected and is under appeal to the Trustees in December. The crisis is ongoing.
13. **The site's confined-space classification is in hand.** Sandia classified the shaft
    as a permit-required confined space on December 24, 2024; he received it February
    20, 2025. The open question is now the permits issued December 2024 – March 2025.
14. **The general contractor** is Applied Construction Technologies, a joint venture of
    B&D Industries and Botone Industries; David Hidalgo was its onsite project manager
    (his email signature reads Site Superintendent).
15. **The Local's address.** Every email from the Local's address was written by the
    current Business Representative; the office account displays the name of the
    Business Representative before him. That earlier name is no longer printed here.
16. **DOE-OIG-25-24, 25-27, and 25-32** have no connection to this site, the hoistway,
    or the author. His own 2025 statements that connected them are retracted.
17. **The resignation letter's aquaponics line** was a story offered to calm the
    organizations, not the reason for leaving; a note stands beside the letter.
18. **Smaller fixes.** The Feb 25 email time (8:37 AM) and its recipient (his supervisor
    only); the January 23 refusal's form (a Google Doc with version history) and its
    unconfirmed delivery to KONE; the Local's reply count for Sep 2–3, 2026 (six, not
    four); the title of the August 29, 2026 post; stale entry and silence counts;
    references to the author's private working files removed or explained.
19. **Private names removed.** Four names, and one individual's email address, of people
    who are not public officials were replaced by their roles.
