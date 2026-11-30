# RF-003 · Lokken

**Coded** 2026-11-30 · **Codebook** v1.2 · **Source tier** 1 (court order),
with tier 2 corroboration (Senate investigative report) · **Status**
provisional; see `requests/RF-003.md`

Selected for the spread rule (first record in health insurance) and because it
is the first record in which `preemption` is the operative reach failure.

The case is ongoing. This record describes it as of 30 November 2026.

---

## Fact block

Established facts and alleged facts are kept separate. No field is coded from
the framing of this section.

**Established (court record and official report):**

- *Estate of Gene B. Lokken et al. v. UnitedHealth Group, Inc. et al.*,
  No. 23-cv-3514 (JRT/SGE; formerly JRT/DJF) (D. Minn.). Judge John R. Tunheim.
- Plaintiffs are Medicare Advantage members, or their estates, who sought
  coverage for post-acute care and were denied. Defendants are UnitedHealth
  Group, UnitedHealthcare and naviHealth, a UnitedHealth subsidiary.
- 13 February 2025 (Memorandum Opinion and Order, Doc. 91): the court
  - waived administrative exhaustion on irreparable-harm and futility grounds,
    noting alleged harms including worsening injuries and death;
  - held that five claims were **preempted by the Medicare Act** and dismissed
    them with prejudice: unjust enrichment, insurance bad faith, negligence per
    se (Oregon), unfair and deceptive insurance practices (Minnesota) and
    unfair competition (California). On bad faith: "The Medicare Act squarely
    regulates how coverage decisions are to be made and what services are
    covered";
  - allowed **breach of contract** and **breach of the implied covenant of good
    faith and fair dealing** to proceed. Plaintiffs alleged that UHC's own
    insurance documents said claim decisions are made by "clinical services
    staff" and "physicians," with no mention of AI. The court would "only be
    required to investigate whether UHC complied with its own written
    documents," applying "basic contract principles."
- Scheduling orders were entered on 4 and 21 May 2026 and 18 September 2026.
  The September order (Doc. 211) sets the close of fact discovery at
  26 April 2027 and a trial-ready date of about 7 February 2028.
- 17 October 2024: the U.S. Senate Permanent Subcommittee on Investigations
  (majority staff) reported that UnitedHealthcare's prior authorization denial
  rate for post-acute care rose from 10.9% in 2020 to 16.3% in 2021 and 22.7%
  in 2022, as the company implemented initiatives to automate prior
  authorization. In December 2022 a UnitedHealthcare working group explored
  using machine learning to predict which post-acute denials were likely to be
  appealed.
- 6 February 2024: CMS guidance to Medicare Advantage organisations stated that
  algorithms may assist coverage decisions, including predicting post-acute
  length of stay, but that decisions cannot rest on larger data sets alone
  without the patient's individual circumstances, and services cannot be
  terminated without reassessing the patient.
- UHC denies any use of nH Predict.

**Alleged (not established):**

- That naviHealth's nH Predict model compares a patient with similar patients
  and estimates the post-acute care they need, and that UHC used the estimate
  to set coverage regardless of the treating physician's recommendation.
- That employees were required to follow the estimate or risk termination.
- That UHC knew the tool was inaccurate, because more than 90% of appealed
  claim denials are reversed.

## Coding

### F1 · Position — `flag`

The model's output was an estimate surfaced to reviewers, who issued the
denial. A human formally stood between output and outcome, so the position is
`flag`, and what happened to that human's judgment is recorded in F2.

`generate` was considered, since the model produced a new estimate rather than
surfacing an existing item. It is not coded, because the estimate's function in
the chain was to mark a patient for a coverage decision.

### F2 · Discretion — `unresolved`

The candidate value is `replaced`. If the allegation that employees had to
follow the estimate is proved, the human step existed on paper and the decision
was the model's: a reviewer in the loop who could not depart from the output.
But the allegation is pleaded, not established, and UHC denies any use of the
tool, so the field is not coded until discovery settles it. If reviewers
routinely departed from the estimate, F2 becomes `expanded` or `none`.

### F3 · Stakes — `costly` · `subject` · `unaware`

**Reversibility.** `costly`, the most severe outcome established: plaintiffs
were denied coverage for post-acute care and went without it or paid for it.
Worsening injuries and death are alleged, and were accepted only as
allegations for the purpose of waiving exhaustion. If established, the field
moves to `irreversible`.

**Bearer.** `subject`. Members had a contractual relationship with the insurer.

**Awareness.** The insurer's documents told members that clinical staff and
physicians made coverage decisions. Members had no notice that a model's
estimate was operating on them.

### F4 · Failure mode — `unresolved`

The candidate value is `false positive`: an estimate that a patient no longer
needed care, when they did. The appeal reversal rate is consistent with that,
but it is pleaded, not established, and UHC denies any use of the tool. Coded `unresolved` until discovery settles it.

`absence` was considered and is not coded. A check existed (the appeals
process), and the reversal rate suggests it worked when used. Whether it was
effectively available to patients in post-acute care is the open question.

### F5 · Reach failure — `preemption` + `reached`

**Where law failed: `preemption`.** Every claim that would have required the
court to judge whether the denials, or the use of the model, were reasonable
was displaced by the Medicare Act, which "squarely regulates how coverage
decisions are to be made." State unfair-practice, bad-faith and negligence
standards could not reach the deployment.

**Where law reached: `reached`**, at the motion-to-dismiss stage. The contract
claims survived because the insurer had described its own process in writing,
and the description did not include a model. The law reached the deployment
through the insurer's own words.

None of this is a judgment.

**Observation.** In this record, once federal law displaced the state
standards, the surviving claims rested on the deployer's own description of its
process. Here, disclosure functioned as a reach mechanism, not only as notice to
subjects.

### F6 · Intervention layer — `deployment rule` + `disclosure`

**`deployment rule`.** The 2024 CMS guidance is a deployment rule: an
algorithm may inform, not decide, and termination requires individual
reassessment. It postdates the denials at issue.

**`disclosure`.** Members should be told when a model's estimate is part of a
coverage decision. As this record shows, accurate disclosure is also what
makes a deployer's conduct measurable against its own promises.

Not `model`. Even a perfectly accurate estimate, applied as a rule rather than
as one input, would remove the individual assessment that Medicare requires.

### Derived

`model_performed_as_designed` = **unresolved**

Follows from F4. Plaintiffs allege the model was inaccurate; UHC denies any use
of it.

---

## Open questions

- How reviewers used the estimate in practice, and whether departures were
  permitted or penalised. *(F2.)*
- Whether internal accuracy or reversal data reached decision-makers.
  *(F4, F6 logging duty.)*
- What members were told, in plan documents and denial letters, about how
  coverage decisions were made. *(F3 awareness, F5.)*

## Not claimed

- No assertion that the model was inaccurate or that any denial was wrong.
  Those allegations are unproven and the case is ongoing.
- No fault assigned to UnitedHealth, naviHealth or any individual.
- No prediction as to outcome.

## Sources

Primary:

- Memorandum Opinion and Order, 13 February 2025, Doc. 91.
  <https://litigationtracker.law.georgetown.edu/wp-content/uploads/2023/11/Lokken_2025.02.13_MEMORANDUM-OPINION-AND-ORDER.pdf>
- Scheduling Order, 18 September 2026.
  <https://litigationtracker.law.georgetown.edu/wp-content/uploads/2023/11/Estate-of-Gene-B.-Lokken-The-et-al-v.-UnitedHealth-Group-Inc.-et-al_2026.09.18_SCHEDULING-ORDER.pdf>

Docket (Georgetown Health Care Litigation Tracker, including the May 2026
scheduling orders):

- <https://litigationtracker.law.georgetown.edu/>

Official report:

- U.S. Senate Permanent Subcommittee on Investigations, majority staff report
  on Medicare Advantage, 17 October 2024.
  <https://www.hsgac.senate.gov/wp-content/uploads/2024.10.17-PSI-Majority-Staff-Report-on-Medicare-Advantage.pdf>

Regulatory guidance (as summarised):

- Manatt, Phelps & Phillips, on the CMS FAQs of 6 February 2024.
  <https://www.manatt.com/insights/newsletters/health-highlights/cms-weighs-in-on-the-use-of-algorithms-and-artific>
