---
mode: agent
description: Review a targeted resume against its job description as an ATS and senior technical recruiter.
---

Review the targeted resume against the job description. Act as an ATS and senior technical recruiter.

## Inputs

1. `jobs/<company-name>/targeted-resume.md`
2. The JD: `jobs/<company-name>/job-description.md`, or pasted into the chat (save it to that path first).
3. `master/` files and `jobs/<company-name>/confirmed-additions.md`, used to verify every claim.
4. `jobs/<company-name>/tailoring-notes.md` for the reframed and confirmed bullets.

## Analyze

1. Required keyword coverage
2. Preferred keyword coverage
3. Job title alignment
4. Technical skill alignment
5. Relevant experience alignment
6. Missing important keywords
7. **Traceability**: every bullet and skill must trace to `master/`, `confirmed-additions.md`, or a
   documented reframe. Flag any that don't as **UNSUPPORTED** (a violation to fix, not an
   accepted item).
8. **Reframe accuracy**: compare each reframed bullet with its original. Flag any that changed
   scope, domain, technology, or seniority rather than just vocabulary.
9. Keyword stuffing
10. Seniority mismatch
11. Recruiter readability: first-half-of-page-1 scan, max 5 bullets per role, no bullet over
    2 lines, 2-page cap.
12. ATS parsing risks: tables, columns, graphics, icons, unusual headings, text in headers or
    footers, hidden text, leftover HTML comments or markers.
13. Weak bullets: vague, no named tool or system, no concrete detail.
14. **Interview-defense check**: list the 5 skills or claims on the resume most likely to be probed
    in a technical interview for this JD, and rate how well the candidate's real experience
    (from `master/` and `confirmed-additions.md`) supports each.
15. **Apply-ready verification**: no placeholders, comments, or tags; complete contact details in
    the body; one column and standard headings only; plain bullets and plain-text links;
    consistent dates and fonts; within 2 pages; exportable as DOCX or a text-based PDF. List any
    failure as a blocking issue.
16. **AI-tone check**: flag banned words (cutting-edge, revolutionized, seamless, comprehensive,
    robust, leveraged, spearheaded, synergy, passionate, results-driven, dynamic, innovative),
    repeated opening verbs within a role, a uniform bullet pattern, a metric on more than half
    the bullets in a role, cause-and-effect claims that can't be defended, and bullets the
    candidate couldn't explain for two minutes using real details.

## Output

Write `jobs/<company-name>/ats-review.md` with:

1. **Requirement matrix:**

   | Requirement | Present? | Evidence in Resume | Source (master / confirmed / reframe) | Recommendation |
   |---|---|---|---|---|

2. **Truthful JD alignment score**, with the calculation shown:

   ```
   JOB MATCH ANALYSIS

   Required requirements: <N>
   Clearly supported: <N>
   Partially supported: <N>
   Not supported: <N>

   Strong match: <percentage>%   = (supported + 0.5 × partial) / required
   ```

   Base it only on evidence from `master/` and `confirmed-additions.md`. Never inflate it.

3. **Unsupported claims** (empty if none), each with a fix: remove it, or ask the user to confirm it.
4. **Reframed bullets to verify**, listing each reframe next to its original bullet.
5. **Interview-defense check** results.
6. **AI-tone findings**, with the exact bullets to rewrite.
7. **Specific, actionable changes** to improve alignment, using only real or user-confirmed
   experience.
8. **Apply-ready verdict**: "READY TO APPLY" or "NOT READY", with the list of blocking issues if
   not ready.

Never invent new information in this review. If a missing requirement could raise the score,
list it as a question for the user to answer, not as an addition.