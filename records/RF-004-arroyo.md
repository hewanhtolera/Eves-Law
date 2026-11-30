# RF-004 · Arroyo

**Coded** 2026-11-30 · **Codebook** v1.2 · **Source tier** 1 (appellate
opinion) · **Status** provisional; see `requests/RF-004.md`

Selected as the mirror of RF-002. Both are vendors whose screening output stood
between a person and an opportunity. In RF-002 the law reached the vendor. Here,
on a full trial record and an appeal, it did not, and the record names the
element where it stopped.

---

## Fact block

Facts as found by the courts. No field is coded from the framing of this
section.

- *Connecticut Fair Housing Center v. CoreLogic Rental Property Solutions,
  LLC*, Nos. 23-1118(L), 23-1166(XAP) (2d Cir. 20 February 2026)
  (Menashi, J., for a panel of Cabranes, Wesley and Menashi). On appeal from
  No. 18-cv-705 (D. Conn.), filed 24 April 2018.
- System: CrimSAFE, a tenant-screening product of CoreLogic Rental Property
  Solutions. Deployer: WinnResidential, the property manager.
- Mikhail Arroyo suffered a traumatic brain injury in 2015. In April 2016 his
  mother, Carmen Arroyo, asked to move him into her two-bedroom unit so he could
  live with her.
- WinnResidential ran Mikhail's application through CrimSAFE, which returned
  "Record(s) Found." The on-site manager told Ms. Arroyo the application was
  denied on 26 April 2016.
- WinnResidential had configured CrimSAFE to suppress the underlying report
  from on-site staff, and applied its own screening policies.
- The record was a pending Pennsylvania shoplifting charge. Ms. Arroyo learned
  what it was in December 2016. In April 2017 she was told it had been
  withdrawn.
- Mikhail was allowed to move in about ten days after a 13 June 2017 hearing
  before the Connecticut Commission on Human Rights and Opportunities, roughly
  fourteen months after the denial.
- District court: partial summary judgment for CoreLogic on disability claims
  (2020); after a ten-day bench trial, judgment on 20 July 2023 that the Fair
  Housing Act did not reach CoreLogic, but that CoreLogic was liable under the
  Fair Credit Reporting Act for failing to disclose Mikhail's file.
- Second Circuit, 20 February 2026:
  - **FHA disparate impact (race and national origin): judgment for CoreLogic
    affirmed, on different reasoning.** The district court had held the FHA
    did not reach this class of defendant. The Second Circuit rejected that:
    "The FHA does not exclude any class of defendants from its scope." The
    claim failed instead at **proximate causation**: "no housing provider who
    uses CrimSAFE could reasonably believe that CoreLogic makes housing
    decisions for them." A cat's-paw theory failed because WinnResidential was
    not "acting as a mere conduit."
  - **FHA disability claims: affirmed for CoreLogic.**
  - **FCRA: reversed.** A consumer's right to the file depends on furnishing
    "proper identification," and there was no evidence that it was furnished.
  - **Connecticut Fair Housing Center: no standing.** An organisation "cannot
    spend its way into standing simply by expending money to gather
    information and advocate against the defendant's action."

## Coding

### F1 · Position — `flag`

CrimSAFE returned a single indicator, "Record(s) Found," against criteria the
landlord had set. A human, the on-site manager, communicated the denial.

### F2 · Discretion — `replaced`

The manager could not see the record. The deployer had configured the system so
that the only thing a human held was the flag. Applying the F2 test: the denial
could not have survived review on non-AI evidence, because there was no other
evidence in front of the person who made it. The human step remained; the
judgment in it did not.

The court's proximate-cause holding treats the landlord as the decision-maker.
That is a legal conclusion about who is responsible, and this record does not
dispute it. F2 records what the configuration left the human able to judge.

### F3 · Stakes — `costly` · `subject` · `unaware`

**Reversibility.** `costly`. Fourteen months in which a man with a brain injury
could not live with his mother and conservator. He did eventually move in.

**Bearer.** `subject`. The application was made to the deploying landlord.

**Awareness.** Neither the applicant nor his mother knew what the record was
for eight months, and the FCRA claim to obtain the file failed.

### F4 · Failure mode — `inference chain` + `routing`

**`inference chain`.** The underlying fact was true: a charge was pending. The
inference built on it, that the applicant was disqualified from housing, turned
an unadjudicated, later-withdrawn charge into a denial.

**`routing`.** The information that would have let a human see the inference
was weak (what the record was) was routed away from the on-site staff by
configuration, and did not reach the applicant for eight months.

### F5 · Reach failure — `element missing`

Named elements:

- **Proximate causation (FHA).** The vendor was within the statute's reach, but
  not the cause of the denial, because a landlord could not reasonably believe
  the vendor made its decisions.
- **Proper identification (FCRA).** The disclosure claim failed at a
  procedural element of the consumer's request.
- **Standing (organisational plaintiff).**

**Comparison with RF-002.** Workday was reached as an agent because it was
alleged to be "participating in the decision-making process." CoreLogic was
not reached because, in law, the landlord made the decision. In both cases the
vendor built the screen; the difference is how the deployment was described.
In this record, the deployer's choice to hide the underlying report from its own
staff is what made the decision look like the landlord's. The same
configuration that removed human judgment (F2) is what kept the vendor outside
the causal chain (F5).

### F6 · Intervention layer — `configuration` + `disclosure` + `liability allocation`

- **`configuration`.** A flag-only output, with the underlying record hidden
  from the person deciding, should not be an available setting for housing
  decisions.
- **`disclosure`.** The applicant should receive the specific record and the
  criterion it triggered, at the time of the decision, without a procedural
  precondition that defeats the request.
- **`liability allocation`.** Where a vendor's output is the only information a
  decision-maker holds, responsibility for that output should not depend on
  whether the landlord "reasonably believed" the vendor was deciding.

### Derived

`model_performed_as_designed` = **true**

The record was real and the system reported it as configured.

---

## Open questions

- The district court's findings on what CrimSAFE's criteria and default
  settings were, and who chose the suppression setting. *(F2, F6
  configuration.)*
- Whether further review is sought. *(F5.)*

## Not claimed

- No fault assigned to CoreLogic, WinnResidential or any individual beyond what
  the courts held.
- No legal conclusion beyond the courts' own.

## Sources

Primary:

- *Connecticut Fair Housing Center v. CoreLogic Rental Property Solutions,
  LLC*, Nos. 23-1118, 23-1166 (2d Cir. 20 February 2026).
  <https://infobytes.orrick.com/wp-content/uploads/CFHC-v-CoreLogic-Rental-Prop-2ndCir-02202026.pdf>
- District court docket, No. 3:18-cv-00705 (D. Conn.).
  <https://docs.justia.com/cases/federal/district-courts/connecticut/ctdce/3:2018cv00705/125021/317>
