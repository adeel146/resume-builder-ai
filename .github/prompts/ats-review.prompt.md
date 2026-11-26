---
mode: agent
description: Review resume alignment using the Resume Matcher-style weighted ATS rubric and verify truthful, apply-ready content.
---

Review the targeted resume against the job description. Act as an ATS and senior technical recruiter.

## Inputs

1. `jobs/<company-name>/targeted-resume.md`
2. The JD: `jobs/<company-name>/job-description.md`, or pasted into the chat (save it to that path first).
3. `master/` files and `jobs/<company-name>/confirmed-additions.md`, used to verify every claim.
4. `jobs/<company-name>/tailoring-notes.md` for the reframed and confirmed bullets.
5. `jobs/<company-name>/analysis.md`, including the fixed ATS scoring inputs. If those inputs
   are absent, produce them using [analyze-job.prompt.md](analyze-job.prompt.md) before scoring.
   Do not silently change them during review; any JD extraction correction must be documented
   in `analysis.md` and the review, then all affected components recalculated.

## Numerical ATS rubric (Resume Matcher-style)

Calculate these five components from the final resume and saved JD inputs. Do not estimate a
percentage from general impressions. Show counts, matched/missing terms, and arithmetic so
another reviewer can reproduce the result. This is a prompt-applied heuristic, not a call to
Resume Matcher's Python engine or an employer ATS.

### Matching and document scope

- Match terms case-insensitively as literal whole terms/phrases, not semantic equivalents.
  `Java` must not match `JavaScript`; `Python` must not match `Pythonic`. Preserve punctuation
  in terms such as `C++`, `C#`, and `.NET`. For non-CJK terms, surrounding characters must be
  absent or not letters, digits, or underscores; CJK characters also act as boundaries.
  Terms containing CJK characters use substring matching.
- Repetition earns no extra credit. Do not infer acronyms, synonyms, or related technologies.
- Score resume content only: exclude Markdown syntax, HTML comments, hidden content, notes,
  source files, and the JD itself. Do not count section labels as skill evidence.
- Map the Markdown resume to headline (role phrase in the text below the name), Summary if present, Work Experience,
  Education, Projects, Technical Skills, and other visible sections. An employment title is
  not the headline. Recognize Work Experience as the experience section, including older
  "Professional Experience" documents when scoring, without requiring that older heading.
  Use the actual submitted wording, not facts found only in `master/`. A substantive
  descriptive header summary can serve as Summary without a separate heading; explicitly
  identify its text. A title/skill list alone is only a headline. For linked contacts,
  score visible labels only, not hidden URI targets; verify those separately.

### Components

1. **Keyword match (40%)**
   - Concatenate `required_skills`, `preferred_skills`, and `keywords` in that order and remove
     exact duplicate strings, preserving the first occurrence. Matching remains case-insensitive.
   - Search Summary; experience titles, employers, and bullets; education degrees, institutions,
     and descriptions; project names, roles, and bullets; skills, certifications, languages,
     awards; and custom-section content. Do not count the contact block or headline here.
   - Score = `100 * matched distinct terms / total distinct terms`. No terms means **0**, not N/A.
   - List every matched and missing term with evidence for each match.

2. **Skills coverage (20%)**
   - Concatenate `required_skills` and `preferred_skills`, retaining entries even if repeated
     within or across lists. Each entry has equal weight; required skills get no multiplier.
   - Count an entry if it matches a listed technical skill (case-insensitive) or a whole term
     anywhere in visible resume content. A mention in experience can count.
   - Score = `100 * matched skill entries / total skill entries`. No skills means **0**, not N/A.
   - Show matched/total counts and missing entries. Skills intentionally influence both this
     component and keyword match.

3. **Job-title match (15%)**
   - No nonempty `role` in the JD inputs: **N/A**.
   - Exact role phrase in the headline: **100**; otherwise, in the Summary: **75**.
   - Otherwise tokenize the role and headline into lowercase alphanumeric words (excluding
     underscores), remove `a, an, and, the, of, for, in, to, at`, and use distinct tokens.
     Score = `50 * shared tokens / role tokens`, rounded to one decimal. No role tokens means **0**.
   - Show title text and the matching rule used. Never rewrite historical titles to gain points.

4. **Section completeness (15%)**
   - Award 20 points each for: email OR phone, nonempty Summary, nonempty Work Experience,
     nonempty Education, and nonempty Technical Skills.
   - Count only visible substantive content, not empty headings or placeholders. Score is
     present checks divided by five times 100. Show all five checks.
   - This presence check does not replace the stricter contact/readiness checks below.
   - The current template uses a descriptive summary under the name without a separate
     Summary heading. Count it only when substantive; a title/skill list alone is absent.
     For email/phone presence, a visible Email/Phone label with a verified mailto:/tel: target
     counts as contact evidence. Unverified targets do not. Keep all five checks and weights.
     Older title-only documents may still score at most 80/100; do not silently reinterpret them.

5. **Date consistency (10%)**
   - Inspect date tokens in date-range fields of visible experience, education, projects, and
     dated custom entries, not dates incidentally mentioned in bullets. Count each endpoint.
   - Classify each token by format: `YYYY-MM`, numeric month/year (`01/2022`, `01-2022`,
     `01.2022`), English month name/year (`Jan 2022`, `January 2022`), English month name with
     apostrophe/two-digit year (`Jan '22`), or bare four-digit year. English short/full month
     names share a category. Ignore Present/Current; in non-English month labels only the
     recognized bare year counts. Recognize four-digit years in 1900-2099.
   - Score = `100 * date tokens in the most common category / all recognized date tokens`,
     rounded to one decimal. Fewer than two recognized date tokens means **N/A**.
   - Show category counts. This checks format, not date accuracy or employment gaps.

### Overall calculation and safeguards

Use weights `0.40, 0.20, 0.15, 0.15, 0.10` in the order above:

`overall = sum(component score * weight) / sum(weights of non-N/A components)`

Exclude only N/A title/date components and redistribute their weights by this normalization.
Do not treat them as zero, or exclude zero keyword/skills components. Keep full precision in
keyword/skills fractions until combining; use the one-decimal title/date scores as defined
above. Round displayed subscores and the final overall score to one decimal. Show contributions
and the active-weight denominator; recompute after any resume edits.

Label the result **Resume Matcher-style ATS alignment score (heuristic)**. It is not a hiring
probability, employer ATS result, or guarantee of PDF parsing. Job-term extraction involves
judgment even though the arithmetic is fixed. Do not claim exact engine parity for Markdown.
Keep truth/evidence, experience depth, seniority, readability, and PDF parsing findings separate
from the numerical score. An unsupported claim is always a blocker, even if it matches a term.
Target at least **95/100**, but never add false claims, stuff keywords, fabricate months,
change the fixed inputs for points, or demand a minimum score as a readiness condition.
If below target, surface omitted but supported terminology, improve truthful wording/placement,
and recalculate after edits. Stop when the target is met or no evidence-backed improvements
remain; report the actual score and explain the remaining shortfall without inflating it.
If an exported document has not actually been parsed or measured, mark PDF parsing, page count,
and rendered line-length checks **NOT VERIFIED**; do not report them as passed from Markdown alone.
For current and future exports, complete the
[required export verification](../../templates/resume-format-template.md#required-export-verification-current-and-future-resumes)
against the actual styled PDF, including its contact link annotations. Report formatting/parsing results separately from the
ATS alignment score and claim accuracy. Do not treat this local verification as employer ATS
certification.

## Analyze

1. Required keyword coverage
2. Preferred keyword coverage
3. Job title alignment
4. Technical skill alignment
5. Relevant experience alignment
6. Missing important keywords
7. **Traceability**: every bullet and skill must trace to `master/`, `confirmed-additions.md`, or a
   documented reframe. Flag any that don't as **UNSUPPORTED** (a violation to fix, not an
   accepted item). For AI-proposed ASI additions, verify explicit user approval of the actual
   responsibilities, context, and claimed impact, not merely the skill/employer/project.
   Pending/rejected suggestions in tailoring notes are not evidence. A confirmed skill may
   appear in Skills without authorizing invented project responsibilities or metrics.
8. **Reframe accuracy**: compare each reframed bullet with its original. Flag any that changed
   scope, domain, technology, or seniority rather than just vocabulary.
9. Keyword stuffing
10. Seniority mismatch
11. Recruiter readability: first-half-of-page-1 scan, max 5 bullets per role, no bullet over
    2 lines, 2-page cap.
12. ATS parsing risks: tables, columns, unusual headings, text in headers/footers, hidden text
    and leftover syntax. Small contact icons, shortened clickable links and a subtle work
    timeline are intentional styling choices; flag discoverability risks honestly, not as
    automatic blockers or a reason to generate a plain companion.
13. **ASI bullet quality and technical accuracy:** check every experience bullet, including
    approved AI suggestions, for a specific action/implementation, the actual situation or
    requirement addressed, and supported practical impact where known. Flag technology-only
    or task-only statements and explain how to improve them using existing evidence. Do not
    invent missing context, achievements, metrics, or results to complete ASI; distinguish
    intended benefits from observed outcomes. Verify that security claims name the actual
    confirmed mechanism: form/URL validation alone is not proof of XSS prevention, and vague
    sanitization evidence cannot justify a specific library/control or an absolute protection
    claim. User approval does not override technical accuracy. Rewrite misleading claims
    using confirmed facts; flag unsupported claims as blockers under traceability.
14. **Interview-defense check**: list the 5 skills or claims on the resume most likely to be probed
    in a technical interview for this JD, and rate how well the candidate's real experience
    (from `master/` and `confirmed-additions.md`) supports each.
15. **Apply-ready verification**: no placeholders, comments, or tags; complete contact details in
    the body; one column and standard headings; round bullets and verified clickable contacts;
    consistent dates and fonts; within 2 pages; exportable as DOCX or a text-based PDF. List any
    failure as a blocking issue.
16. **AI-tone check**: flag banned words (cutting-edge, revolutionized, seamless, comprehensive,
    robust, leveraged, spearheaded, synergy, passionate, results-driven, dynamic, innovative),
    repeated opening verbs within a role, a uniform bullet pattern, a metric on more than half
    the bullets in a role, cause-and-effect claims that can't be defended, and bullets the
    candidate couldn't explain for two minutes using real details.
17. **Requested layout**: after the name/summary/contact block, verify Education, Work Experience,
    Technical Skills, Certifications in that order (omit Certifications if none exist).
    No standalone Summary or top-level work Projects section. Work entries use one bold line
    containing company and designation separated by a comma, with a plain non-italic date
    right-aligned on that same line, and bold
    `Project:` labels directly beneath it. Align designation, company, and project labels at the same
    left edge; project labels have no marker. Exported achievement/certification bullets must
    use •, with text indented 14 pt, marker at 4 pt, and wrapped lines aligned with the text.
    Markdown `- ` is list syntax, not a rendered hyphen. Omit GPA/CGPA from generated resumes;
    preserve master evidence. Do not count project labels as achievement bullets.
    Require only one styled PDF; never generate a plain/simple companion. Allow small contact
    icons and subtle rules/timeline; reject columns, tables, photos and charts. Verify actual
    extracted text, annotations, standard fonts/spacing and 1-2 pages, not Markdown alone.
    Leave existing exports unchanged unless the user requests a current update.
    Check that the first description beneath each project label is a round bullet too, not
    an unbulleted context paragraph. A separate context bullet counts toward the role's
    5-bullet limit; prefer context integrated into the first achievement.
    Verify a descriptive, supported 1-2-line work summary immediately beneath the name.
    Location, email | phone | LinkedIn | GitHub share one centered, readable line (location
    first, plain text, not a link) with small icons, without clipping or wrapping. Labels must be the
    short form (email address, number, bare LinkedIn handle, bare GitHub username; no
    https://, www. or domain prefix). Verify no italic fonts or spans in the PDF. Omit only unavailable
    profiles. Compare extracted labels and actual mailto:, tel:, https:// annotation targets
    to source/master records; hidden link targets are not visible keyword evidence.

## Output

Write `jobs/<company-name>/ats-review.md` with:

1. **Requirement matrix:**

   | Requirement | Present? | Evidence in Resume | Source (master / confirmed / reframe) | Recommendation |
   |---|---|---|---|---|

2. **Resume Matcher-style ATS alignment score (heuristic)**, using the rubric above:

   | Component | Evidence / matched count | Score (0-100 or N/A) | Weight | Weighted contribution |
   |---|---|---|---|---|
   | Keyword match | ... | ... | 40% | ... |
   | Skills coverage | ... | ... | 20% | ... |
   | Job-title match | ... | ... | 15% | ... |
   | Section completeness | ... | ... | 15% | ... |
   | Date consistency | ... | ... | 10% | ... |

   Include the fixed scoring inputs (or link to them), keyword and skill evidence lists,
   section checks, date category counts, active-weight denominator, and final calculation.
   Clearly mark excluded components. Example with all components available:
   `80*0.40 + 90*0.20 + 100*0.15 + 100*0.15 + 100*0.10 = 90.0/100`.

   Include separate **Missing keywords** and **Supported keywords to surface** lists (up to
   10 each, in required/preferred/general posting order). The second list contains terms
   absent from the resume but explicitly supported by master/confirmed evidence; recommend
   a truthful placement, never automatic insertion of an unsupported term.
   Report **95/100 target: MET or NOT MET**, the actual score, any supported improvements
   applied, and the remaining evidence/layout limitations after recalculation. This target
   status is separate from the apply-ready verdict and does not guarantee an employer score.

3. **Truthful requirement coverage (separate from the ATS score)**, with the calculation shown:

   ```
   JOB MATCH ANALYSIS

   Required requirements: <N>
   Clearly supported: <N>
   Partially supported: <N>
   Not supported: <N>

   Evidence coverage: <percentage>% = 100 * (supported + 0.5 * partial) / required
   ```

   Base it only on evidence from `master/` and `confirmed-additions.md`. Never inflate it.
   If there are no required requirements, report N/A rather than dividing by zero. This
   evidence-based metric must never be substituted for, or blended into, the weighted ATS score.

4. **Unsupported claims** (empty if none), each with a fix: remove it, or include it in the
   single suggestions/approval batch if that round has not yet occurred. Do not reopen
   questioning after that round; remove unconfirmed claims and document remaining gaps.
5. **Reframed bullets to verify**, listing each reframe next to its original bullet.
6. **Interview-defense check** results.
7. **ASI, technical-accuracy, and AI-tone findings**, with the exact bullets to rewrite,
   evidence-backed replacements where possible, and missing details needing confirmation.
8. **Specific, actionable changes** to improve alignment, using only real or user-confirmed
   experience.
9. **Apply-ready verdict**: "READY TO APPLY" or "NOT READY", with the list of blocking issues if
   not ready. No numerical threshold determines this verdict. Include any unverified export
   checks explicitly; an unchecked export cannot be described as submission-verified.

Never invent new information in this review. If a missing requirement could raise the score,
document it as an unconfirmed gap, not an addition. Include any question only in the initial
discovery or single suggestions/approval batch if still pending; otherwise do not restart
the interview or repeat questions to chase the score.