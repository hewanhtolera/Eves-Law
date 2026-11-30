# RF-002 · Mobley

**Coded** 2026-10-24 · **Codebook** v1.1 · **Source tier** 1 (court orders)
· **Status** provisional. Earlier orders are read through quotation, not in
full; see `requests/RF-002.md`.

Selected under the disconfirmation rule (`METHOD.md` §2). In this case,
existing law reached the developer. A coding scheme that returns a reach
failure regardless of input is not measuring anything.

The case is ongoing. This record describes it as of 24 October 2026 and will be
updated in place as rulings issue.

---

## Fact block

Established facts and alleged facts are kept separate. No field is coded from
the framing of this section.

**Established (court record):**

- *Mobley v. Workday, Inc.*, No. 3:23-cv-00770-RFL (N.D. Cal.), filed
  21 February 2023. Assigned to Judge Rita F. Lin since November 2023.
- Workday, Inc. is a human-resources software vendor. Its applicant screening
  tools are used by employers, which are not parties.
- 19 January 2024: the first motion to dismiss was granted with leave to amend.
  An amended complaint followed on 20 February 2024.
- 2 May 2024: the court granted the EEOC leave to file an amicus brief.
- 12 July 2024 (740 F. Supp. 3d 796): motion to dismiss granted in part and
  denied in part.
  - **Agent theory survives.** The court held that Workday could be liable as
    an agent of the employers, because its tools are alleged to "perform a
    traditional hiring function of rejecting candidates at the screening stage
    and recommending who to advance to subsequent stages, through the use of
    artificial intelligence and machine learning." It found the software "is
    not simply implementing in a rote way the criteria that employers set
    forth, but is instead participating in the decision-making process."
  - The court reasoned that the contrary rule would let companies escape
    liability by saying the hiring function had been handed over to software.
  - **Employment agency theory dismissed** without leave to amend. Workday was
    not alleged to procure employees or bring job opportunities to applicants.
  - **Intentional discrimination claims dismissed** (Title VII, ADEA, § 1981).
    No specific facts showing that Workday intended its tools to discriminate.
  - **Disparate impact claims survive** under Title VII, the ADEA and the ADA.
  - California FEHA aiding-and-abetting claim dismissed with leave to amend.
- 16 May 2025: preliminary certification of a nationwide ADEA collective of
  applicants aged 40 and over who were denied employment recommendations
  through Workday's platform since 24 September 2020.
- July 2025: the collective was held to include applicants scored, ranked or
  screened by Workday's HiredScore AI features. Workday was ordered to identify
  the customers that enabled them.
- The opt-in notice period for the collective closed on 7 March 2026.
- 6 March 2026 (ECF 267): the court rejected Workday's argument that the ADEA
  does not allow applicants to bring disparate impact claims, including its
  argument under *Loper Bright*. A California FEHA claim and one plaintiff's
  physical-disability ADA claim were dismissed with leave to amend.
- 22 June 2026: the court largely denied Workday's motion to dismiss the
  amended complaint. California law may reach applicants screened outside
  California, and an ADA claim alleging exclusion through proxy indicators
  such as employment gaps proceeds. A newly added claim on behalf of Asian
  American applicants was dismissed.
- 13 July 2026: class certification deadlines were extended after Workday
  produced three bias evaluation reports in discovery. The class certification
  hearing is set for 9 March 2027.
- Workday denies the allegations.

**Alleged (not established):**

- That Derek Mobley, who describes himself as an African American man over 40
  with anxiety and depression, was rejected from more than 100 positions he was
  qualified for, all through employers using Workday's platform.
- That some rejections arrived within an hour of applying and outside business
  hours, including one at 1:50 a.m.
- That Workday's screening has a disparate impact on the basis of race, age and
  disability.

Nothing below asserts that the alleged discrimination occurred. The coding
describes the structure of the deployment and the legal terrain, both of which
are established.

## Coding

### F1 · Position — `filter` + `decide`

The tools are alleged to remove candidates before any human reviewer sees
them. The court's description is "rejecting candidates at the screening stage."
A rejection sent within an hour, at night, is alleged to have been applied
without human review, which places it at `decide` rather than `flag`.

The court also describes the tools as "recommending who to advance." That is
the `flag` half of the same system. It is not coded here because the alleged
harm runs through the rejections. If discovery shows a human reviewed every
rejection, F1 moves to `filter` + `flag`.

### F2 · Discretion — `replaced`

This is the opposite of RF-001, and the reason this case was selected second.

Employers delegated a decision they had previously made themselves. The system
did not give a human cover to act. It removed the human from that step. The
court's agent reasoning turns on exactly this line: a system "participating in
the decision-making process" as opposed to one "implementing in a rote way the
criteria that employers set forth." A court already treats the F2 distinction
as legally significant.

### F3 · Stakes — `costly` · `subject` · `unaware`

**Reversibility.** `costly` rather than `irreversible`. Foreclosed job
opportunities and time without work are not restored by a later judgment, but
they are compensable in a way that time in custody is not.

**Bearer.** `subject` rather than `third party`. Applicants entered a
relationship with the deploying employers. They were not Workday's customers;
the employers were.

**Awareness.** Applicants are alleged not to have known that automated
screening applied, on what basis, or how to contest an outcome.

### F4 · Failure mode — `unresolved`

The alleged mechanism is disparate impact: outputs that reproduce a disparity
across a protected characteristic, with no component malfunctioning. None of
the current values describe this. `false negative` frames it as an accuracy
problem, which misses the point. `taxonomy gap` describes a harm outside the
categories the system was built to recognise, which is not what is alleged.

**Candidate value exposed by this record:** `encoded disparity`, meaning
outputs that reproduce a disparity present in training data or proxy features
while the system performs as designed. Not adopted. Recorded so the gap is
visible.

**`absence` is not coded.** Workday produced three bias evaluation reports in
discovery, so some auditing layer existed. Whether it was effective, and
whether its findings reached employers or applicants, is an open question.

### F5 · Reach failure — `element missing` + `reached`

This is the finding the record was selected to produce.

**Where law failed: `element missing`.**

- *Intent.* The intentional discrimination claims under Title VII, the ADEA and
  § 1981 were dismissed for lack of facts showing that Workday intended its
  tools to discriminate. Intent is hard to establish against a model: there is
  no state of mind to prove, and the humans in the chain did not choose the
  criteria the system learned.
- *Procures employees.* The employment agency theory failed at the element of
  procuring employees or bringing job opportunities to applicants.

**Where law reached: `reached`**, at the pleading and preliminary-certification
stage.

- Disparate impact does not require intent, so the claims survived without it.
- The agent theory reached the vendor directly. Because the employers had
  delegated the function, Workday could not place itself outside employment law
  by pointing to its clients.
- The ADEA collective was preliminarily certified, and the applicant-coverage
  challenge was rejected in March 2026.

None of this is a judgment. Surviving a motion to dismiss means the claim may
proceed, not that it will succeed.

**Comparison with RF-001.** There, the vendor's position was that clients police
their own usage, and no doctrine reached past it. The difference is not that one
vendor behaved worse. Employment law already contains an intent-free theory of
liability and a rule for delegated functions. The law governing ALPR
deployment contains neither.

**General result.** Where a claim requires intent, an AI deployment defeats it.
Where an intent-free theory and a delegation rule both exist, law reaches the
developer without new legislation.

### F6 · Intervention layer — `liability allocation` + `disclosure`

**`liability allocation`.** Achieved here through existing doctrine rather than
statute. The agent holding places responsibility on the party that performed
the delegated function. This is the layer RF-001 found missing, and this record
shows it working.

**`disclosure`.** The gap that remains. Nothing alleged in the record required
applicants to be told that automated screening applied, on what basis, or how to
contest it. Liability after the fact gives a rejected applicant no notice at the
time.

### Derived

`model_performed_as_designed` = **true**

No party alleges a malfunction. The dispute is about what the system was built to
do, not whether it did it.

---

## Comparison with RF-001

| | RF-001 | RF-002 |
|---|---|---|
| Sector | Law enforcement | Employment |
| Position | retrieve + flag | filter + decide |
| Discretion | expanded | replaced |
| Stakes | irreversible · third party | costly · subject |
| Failure mode | inference chain + absence | unresolved |
| Reach | not a state actor · immunity · no defect | element missing (intent; procures employees) · reached |
| Layer | deployment rule · logging duty · procurement standard | liability allocation · disclosure |
| Model performed as designed | true | true |

The flag is true in both. Neither harm turns on a malfunction.

---

## Open questions

Fields that would change on documents not yet read in full:

- The 12 July 2024 order, read in full rather than through quotation.
  *(F1, F2, F5.)*
- Whether screening operated as a hard rejection or as a ranking with a
  configurable cutoff, and who set the cutoff. *(F1, F6 configuration.)*
- What the three bias evaluation reports found, when, and who received them.
  *(F4, F6 disclosure and logging duty.)*
- Whether Workday's documentation recommended human review at the screening
  stage. *(F2, and the split between developer and deployer in F5.)*
- The outcome of class certification and decertification, set for March 2027.
  *(F5.)*

## Not claimed

- No assertion that discrimination occurred. Those allegations are unproven
  and the case is ongoing.
- No fault assigned to Workday, to any employer, or to any individual.
- No prediction as to outcome.

## Sources

Primary:

- Order of 6 March 2026, ECF 267.
  <https://www.govinfo.gov/content/pkg/USCOURTS-cand-3_23-cv-00770/pdf/USCOURTS-cand-3_23-cv-00770-13.pdf>
- Order of 13 July 2026 extending class certification deadlines.
  <https://caselaw.findlaw.com/court/us-dis-crt-n-d-cal/239454.html>

Docket summaries and analyses of earlier orders:

- Civil Rights Litigation Clearinghouse, case 44074. <https://clearinghouse.net/case/44074/>
- Cooley LLP, 24 July 2024, on the 12 July 2024 order.
  <https://www.cooley.com/news/insight/2024/2024-07-24-california-federal-court-clears-path-for-software-developers-potential-employment-discrimination-liability>
- Seyfarth Shaw LLP, on the agent holding.
  <https://seyfarth.com/news-insights/mobley-v-workday-court-holds-ai-service-providers-could-be-directly-liable-for-employment-discrimination-under-agent-theory.html>
- Reavis Page Jump LLP via Legal 500, 9 July 2026, on the 22 June 2026 order.
  <https://www.legal500.com/intelligence/united-states/employment-and-hr/recent-developments-in-mobley-v-workday-california-court-allows-key-ai-hiring-bias-claims-to-move-forward>
