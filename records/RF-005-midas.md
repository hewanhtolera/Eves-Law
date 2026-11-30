# RF-005 · MiDAS

**Coded** 2026-11-30 · **Codebook** v1.2 · **Source tier** 1 (appellate and
state supreme court opinions), with tier 2 corroboration (state Auditor General
review) · **Status** provisional; see `requests/RF-005.md`

Named for the system rather than a person, because the harm fell on a class of
roughly 40,000 people.

Selected for the spread rule (first record in public benefits; first `decide`
as the primary F1 value) and the disconfirmation rule: this is the first record
in which the model did **not** perform as designed, and the first in which a
state court created the remedy.

---

## Fact block

Facts as stated in the opinions and official findings. No field is coded from
the framing of this section.

- System: the Michigan Integrated Data Automated System (MiDAS), deployed by
  Michigan's Unemployment Insurance Agency (UIA), built with private
  contractors.
- MiDAS searched claimant records for discrepancies and flagged possible fraud.
  A claimant who reported no income for a week in a quarter in which they had
  earned income was automatically flagged.
- MiDAS sent multiple-choice questionnaires to claimants' online accounts, many
  of them dormant, with no further notice by mail, email or phone. If a
  claimant did not respond within ten days, the system decided the fraud issue.
- According to the complaint described by the Sixth Circuit, "no human being
  took part in the fraud determination" from October 2013 to August 2015.
- Penalties of up to four times the benefits were assessed, and collected
  through wage garnishment and tax refund interception.
- The Michigan Auditor General reviewed more than 22,000 determinations and
  found that 93% did not actually involve fraud. The Michigan Supreme Court
  estimates about 40,000 people were wrongfully accused between 2013 and 2015.
- *Cahoo v. SAS Analytics Inc.*, 912 F.3d 887 (6th Cir. 3 January 2019): denial
  of qualified immunity to six agency officials on the due process claim
  affirmed. The officials "implemented and oversaw MiDAS" and "knowingly
  enforced" its determinations. Three government contractors were also named
  as defendants.
- *Cahoo v. SAS Institute*, No. 21-2672 (6th Cir. 15 June 2023): qualified
  immunity granted to two officials on the notice and questionnaire claims,
  because no clearly established law covered that process. Class
  certification had been denied below. Claims against two private defendants
  remained pending.
- *Bauserman v. Unemployment Insurance Agency*, No. 160813 (Mich. 26 July
  2022), 4–3: money damages are available for violations of the Michigan
  Constitution, including due process, and the state can be liable under
  respondeat superior.
- The *Bauserman* class settlement of $20 million was announced on 20 October
  2022 and received final approval from the Michigan Court of Claims on
  29 January 2024.

## Coding

### F1 · Position — `decide`

For the period coded, determinations were applied without human review.
Non-response to a questionnaire became a fraud finding automatically.

### F2 · Discretion — `replaced`

Fraud adjudication had been a human function. The system substituted for it.

### F3 · Stakes — `costly` · `subject` · `unaware`

**Reversibility.** `costly` for the class: amounts were refunded through the
settlement. For individuals who lost homes or entered bankruptcy, as reported,
the harm was irreversible. Coded at the class level; the individual
irreversibility is noted rather than averaged away.

**Bearer.** `subject`. Claimants had applied to the agency.

**Awareness.** `unaware`. Notice went to online accounts many claimants no
longer used, and most learned of the finding after the appeal window closed.

### F4 · Failure mode — `false positive` + `routing` + `absence`

- **`false positive`.** The system asserted fraud that, in 93% of reviewed
  determinations, did not exist.
- **`routing`.** Notice was sent where it would not be seen.
- **`absence`.** Threshold check: (a) human adjudication was the agency's
  prior practice and was available; (b) its cost was low against penalties of
  up to four times benefits and tens of thousands of false findings; (c) it was
  not in force during the period coded.

### F5 · Reach failure — `immunity` + `reached`

**Where law failed: `immunity`.** In 2023 the Sixth Circuit granted qualified
immunity to two officials on the notice process, because no clearly
established law governed it. An automated process new enough to have no case
law is, for that reason, hard to reach through individual liability.

**Where law reached: `reached`**, by final settlement. *Bauserman* recognised a
damages remedy for state constitutional violations. The remedy came from a state
supreme court, against the state itself, and paid out about a decade after the
harm.

Claims against the private contractors are not coded: their outcome is not
established in the sources read. See open questions.

### F6 · Intervention layer — `deployment rule` + `disclosure` + `model`

- **`deployment rule`.** No adverse fraud finding without a human determination.
- **`disclosure`.** Notice by a channel the claimant actually uses, before a
  penalty takes effect.
- **`model`.** The detection logic treated an income discrepancy as fraud. A
  validation requirement before deployment would have caught a 93% error rate.

This is the first record in which `model` is a correct F6 value. It is still
not the only one.

### Derived

`model_performed_as_designed` = **false**

The system asserted fraud that did not exist (F4 `false positive`).

---

## Open questions

- The outcome of the claims against the private contractors, and on what
  element they were resolved. *(F5 — would move responsibility between
  developer and deployer.)*
- Whether the contractors' design documents specified automated adjudication,
  or the agency configured it. *(F6, developer/deployer split.)*
- The Auditor General's report itself, in full. *(F4.)*

## Not claimed

- No fault assigned to any individual or contractor beyond what courts held.
- No legal conclusion beyond the courts' own.

## Sources

Primary:

- *Cahoo v. SAS Analytics Inc.*, 912 F.3d 887 (6th Cir. 2019).
  <https://law.justia.com/cases/federal/appellate-courts/ca6/18-1296/18-1296-2019-01-03.html>
- *Cahoo v. SAS Institute*, No. 21-2672 (6th Cir. 2023).
  <https://law.justia.com/cases/federal/appellate-courts/ca6/21-2672/21-2672-2023-06-15.html>
- *Bauserman v. Unemployment Insurance Agency*, No. 160813 (Mich. 2022).
  <https://www.courts.michigan.gov/siteassets/case-documents/uploads/OPINIONS/FINAL/SCT/160813_113_01.pdf>

Official:

- Michigan Department of Attorney General, settlement announcement,
  20 October 2022.
  <https://michigan.gov/ag/news/press-releases/2022/10/20/som-settlement-of-civil-rights-class-action-alleging-false-accusations-of-unemployment-fraud>
- Michigan Department of Attorney General, final approval, 30 January 2024.
  <https://www.michigan.gov/ag/news/press-releases/2024/01/30/class-action-settlement-approved-by-court-of-claims>

Secondary:

- University of Michigan Science, Technology, and Public Policy program, MiDAS
  explainer (2024).
  <https://stpp.fordschool.umich.edu/sites/stpp/files/2024-08/stpp-midas-explainer.pdf>
