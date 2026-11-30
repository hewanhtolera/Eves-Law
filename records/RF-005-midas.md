# RF-005 · MiDAS

**Coded** 2026-11-30 · **Codebook** v1.2 · **Source tier** 1 (federal
appellate and state supreme court opinions) · **Status** provisional; see
`requests/RF-005.md`

Named for the system rather than a person, because the harm fell on a large
group of claimants.

Selected for the spread rule (first record in public benefits; first `decide`
as the primary F1 value) and the disconfirmation rule: the first record whose
F4 includes `false positive`, and the first in which a state court created the
remedy.

---

## Fact block

Facts as stated in the opinions and official announcements. No field is coded
from the framing of this section.

- System: the Michigan Integrated Data Automated System (MiDAS), designed and
  implemented by Michigan's Unemployment Insurance Agency (UIA). Private
  contractors were also named as defendants in federal litigation.
- MiDAS searched claimant records for discrepancies and flagged possible fraud.
  A claimant who reported no income for a week in a quarter in which they had
  earned income was automatically flagged.
- MiDAS sent multiple-choice questionnaires to claimants' online accounts, many
  of them dormant, with no further notice by mail, email or phone. If a
  claimant did not respond within ten days, the system decided the fraud issue.
- As alleged and recounted by the Sixth Circuit: "From October 2013 to August
  2015, MiDAS exclusively determined whether claimants engaged in fraud—no
  human being took part in this process."
- Penalties of up to four times the benefits were assessed, and collected
  through wage garnishment and tax refund interception.
- The Michigan Supreme Court cites a study by the agency finding that about
  93% of the system's fraud determinations were incorrect. The *Cahoo*
  plaintiffs attribute a 93% finding, on more than 22,000 determinations, to
  the state Auditor General. The Michigan Supreme Court, citing a press
  estimate, notes that about 40,000 people were wrongfully accused between
  2013 and 2015.
- *Cahoo v. SAS Analytics Inc.*, 912 F.3d 887 (6th Cir. 3 January 2019): denial
  of qualified immunity to six agency officials on the due process claim
  affirmed. The officials "implemented and oversaw MiDAS" and "knowingly
  enforced" its determinations.
- *Cahoo v. SAS Institute*, Nos. 21-1407/2672 (6th Cir. 15 June 2023): qualified
  immunity granted to two officials on the post-deprivation fraud-finding
  process, because no clearly established law covered it. Class certification
  had been denied below. Claims against two private defendants remained
  pending.
- *Bauserman v. Unemployment Insurance Agency*, No. 160813 (Mich. 26 July
  2022), 4–3: money damages are available for violations of the Michigan
  Constitution, including due process, and the state can be liable under
  respondeat superior.
- The *Bauserman* class settlement of $20 million was announced on 20 October
  2022 and received final approval from the Michigan Court of Claims on
  29 January 2024. The class was narrower than everyone accused: it covered
  claimants first collected from on or after 9 March 2015, about 3,000 people.

## Coding

### F1 · Position — `decide`

For the period coded, determinations were applied without human review.
Non-response to a questionnaire became a fraud finding automatically.

### F2 · Discretion — `replaced`

The Sixth Circuit's account bounds the period in which "no human being took
part," which places human involvement in fraud determination outside it. The
agency's practice before MiDAS is not described in the sources read and is an
open question.

### F3 · Stakes — `costly` · `subject` · `unaware`

**Reversibility.** `costly`, the most severe outcome established in the
sources: penalties collected by garnishment and refund interception, refunded
to settlement class members. Loss of homes and bankruptcy are reported in
secondary sources, not established here.

**Bearer.** `subject`. Claimants had applied to the agency.

**Awareness.** `unaware`. Notice went to online accounts many claimants no
longer used, and most learned of the finding after the appeal window closed.

### F4 · Failure mode — `false positive` + `routing`

- **`false positive`.** The system asserted fraud that, by the agency's own
  study, did not exist in about 93% of determinations.
- **`routing`.** Notice was sent where it would not be seen.

`absence` was considered and is not coded. The missing check is the human
determination already recorded in F2, not a separate auditing capability.

### F5 · Reach failure — `immunity` + `reached`

**Where law failed: `immunity`.** In 2023 the Sixth Circuit granted qualified
immunity to two officials on the post-deprivation fraud-finding process,
because no clearly established law covered it.

**Where law reached: `reached`**, by final settlement. *Bauserman* recognised a
damages remedy for state constitutional violations. The remedy came from a state
supreme court, against the state itself, paid out about a decade after the
harm, and reached a class of about 3,000 rather than everyone accused.

Claims against the private contractors are not coded: their outcome is not
established in the sources read.

### F6 · Intervention layer — `deployment rule` + `disclosure` + `model`

- **`deployment rule`.** No adverse fraud finding without a human determination.
- **`disclosure`.** Notice by a channel the claimant actually uses, before a
  penalty takes effect.
- **`model`.** An accuracy evaluation of the detection logic before
  deployment. Whether one would have caught the error rate depends on how it
  was designed.

### Derived

`model_performed_as_designed` = **false**

Follows from F4 (`false positive`) under the codebook's derivation rule.
The sources describe MiDAS as designed to adjudicate automatically, so its false
findings came from its design rather than a malfunction. This exposes an
ambiguity in the derivation rule, logged in `CHANGELOG.md` as an open codebook
question.

---

## Open questions

- The outcome of the claims against the private contractors, and on what
  element they were resolved. *(F5 — would move responsibility between
  developer and deployer.)*
- How fraud was determined before MiDAS. *(F2.)*
- The Auditor General's review itself, in full. *(F4; would add tier 2
  corroboration.)*
- Whether the contractors' design documents specified automated adjudication,
  or the agency configured it. *(F6, developer/deployer split.)*

## Not claimed

- No fault assigned to any individual or contractor beyond what courts held.
- No legal conclusion beyond the courts' own.

## Sources

Primary:

- *Cahoo v. SAS Analytics Inc.*, 912 F.3d 887 (6th Cir. 2019).
  <https://law.justia.com/cases/federal/appellate-courts/ca6/18-1296/18-1296-2019-01-03.html>
- *Cahoo v. SAS Institute*, Nos. 21-1407/2672 (6th Cir. 2023).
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
