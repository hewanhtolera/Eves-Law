# RF-004 · Arroyo

**Coded** 2026-11-30 · **Codebook** v1.2 · **Source tier** 1 (appellate
opinion) · **Status** provisional; see `requests/RF-004.md`

Selected as the mirror of RF-002. Both are vendors whose screening output stood
between a person and an opportunity. In RF-002 the law reached the vendor at the
pleading stage. Here, on a full trial record and an appeal, it did not, and the
record names the element where it stopped.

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
  mother, Carmen Arroyo, asked to move from her one-bedroom apartment to a
  two-bedroom apartment so that he could live with her.
- WinnResidential ran Mikhail's application through CrimSAFE, which returned
  "Record(s) Found." The application was denied on 26 April 2016.
- By default, each CrimSAFE user is authorised to receive the full data.
  WinnResidential configured CrimSAFE to "suppress reports from onsite staff"
  and applied its own screening criteria. WinnResidential's management had the
  full report.
- The leasing agent did not follow the system's message to "verify the
  applicability of these records" before denying the application.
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
    "proper identification." Ms. Arroyo was told what was needed and there was
    no evidence it was ever furnished.
  - **Connecticut Fair Housing Center: no standing.** Quoting *FDA v. Alliance
    for Hippocratic Medicine*, the court held that an organisation "cannot
    spend its way into standing simply by expending money to gather
    information and advocate against the defendant's action."

## Coding

### F1 · Position — `flag`

CrimSAFE returned a single indicator, "Record(s) Found," against criteria the
landlord had set. A human, the leasing agent, denied the application.

### F2 · Discretion — `expanded`

The F2 test: would the denial have survived review on the non-AI evidence alone?
No other evidence was weighed. The underlying report existed and management
held it, but on-site staff could not see it by the landlord's configuration, and
the agent did not act on the system's own prompt to verify the records'
applicability. The flag gave the agent cover to deny without that review.

`replaced` was considered and not coded: the sources do not show that this
decision was previously made by a person without the screen.

### F3 · Stakes — `costly` · `subject` · `unaware`

**Reversibility.** `costly`. Fourteen months in which a man with a brain injury
could not live with his mother and conservator. He did eventually move in.

**Bearer.** `subject`. The application was made to the deploying landlord.

**Awareness.** Neither the applicant nor his mother knew what the record was
for eight months.

### F4 · Failure mode — `inference chain` + `routing`

**`inference chain`.** The underlying fact was true: a charge was pending. The
inference built on it, that the applicant was disqualified from housing, turned
an unadjudicated, later-withdrawn charge into a denial.

**`routing`.** By configuration, the report that would have shown what the
record was did not reach the on-site staff who acted on the flag, and it did
not reach the applicant for eight months.

### F5 · Reach failure — `element missing`

Named elements:

- **Proximate causation (FHA).** The vendor was within the statute's reach, but
  not the cause of the denial, because a landlord could not reasonably believe
  the vendor made its decisions.
- **Proper identification (FCRA).** The disclosure claim failed because the
  identification the statute requires was not furnished.
- **Standing (organisational plaintiff).**

**Comparison with RF-002.** At the pleading stage, Workday was alleged to be
"participating in the decision-making process" and the agent theory survived.
CoreLogic, on a trial record, was held not to be the proximate cause, because
the landlord made the decisions: it chose the criteria, chose the
configuration, and made the final call. In both cases the vendor built the
screen. What differed was how the deployment, and the vendor's role in it, was
described to the court.

### F6 · Intervention layer — `configuration` + `disclosure` + `liability allocation`

- **`configuration`.** A flag-only output, with the underlying record hidden
  from the person acting on it, should not be an available setting for housing
  decisions.
- **`disclosure`.** The applicant should receive the specific record and the
  criterion it triggered at the time of the decision, without having to
  request the file.
- **`liability allocation`.** Where a vendor's output is the only information
  the person deciding holds, responsibility for that output should not turn on
  whether the landlord "reasonably believed" the vendor was deciding.

### Derived

`model_performed_as_designed` = **true**

The record was real and the system reported it as configured.

---

## Open questions

- The district court's findings of fact in full, including how often
  WinnResidential's staff verified flagged records in practice. *(F2.)*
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
