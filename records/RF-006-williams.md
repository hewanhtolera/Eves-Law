# RF-006 · Williams

**Coded** 2026-11-30 · **Codebook** v1.2 · **Source tier** 1 (court-entered
settlement) · **Status** provisional; see `requests/RF-006.md`

Selected under the disconfirmation rule, as the counterpart to RF-001. Both are
wrongful arrests in which an AI output reached a charging decision. In RF-001
the system was accurate and the law did not reach. Here the system was wrong
and the law, through settlement, did. A scheme that coded both the same way would
not be measuring anything.

This is the second law-enforcement record, which is the limit the spread rule
allows at six records. A third eligible case is logged in `DEFERRED.md`.

---

## Fact block

- *Williams v. City of Detroit*, No. 2:21-cv-10827 (E.D. Mich.), filed
  13 April 2021 by the ACLU, the ACLU of Michigan and the University of
  Michigan Law School's Civil Rights Litigation Initiative. Defendants: the
  City of Detroit, its police chief, and a detective.
- Detroit police sent a blurry still from surveillance video of a 2018 theft of
  watches at a Shinola store to the Michigan State Police for a face
  recognition search. It returned Robert Williams' expired driver's license
  photo as a possible match.
- Police placed that photo in a photo lineup shown to an off-site loss-prevention
  contractor who had not been at the store and knew of the theft only from the
  same footage.
- In January 2020 Williams was arrested outside his home in front of his wife and
  two young daughters, and held about 30 hours. Charges were dropped.
- The complaint alleged the warrant application omitted information showing
  that the face recognition result and the lineup were unreliable.
- Settlement entered 28 June 2024; the court retained jurisdiction to enforce it
  for four years. Detroit paid $300,000, as reported. Terms include:
  - no arrest, and no lineup, based on a face recognition lead alone; a lead
    plus a lineup identification cannot alone support a warrant;
  - documented independent evidence and two supervisors' sign-off;
  - forms recording probe-image quality and how many other photos of the
    identified person were searched but not returned, provided to prosecutors
    when charges are filed;
  - lineup rules: no reuse of the flagged photo, witnesses not told face
    recognition was used, confidence statements, sequential presentation;
  - training on face recognition's higher misidentification rates for people
    of color;
  - an audit of cases since 2017 in which face recognition was used to obtain a
    warrant.

## Coding

### F1 · Position — `retrieve` + `flag`

The system searched a stored image set and returned a candidate. Investigators
acted on it.

### F2 · Discretion — `expanded`

The F2 test: would the arrest have survived review on the non-AI evidence alone?
The only other evidence was a lineup identification by someone who had not
witnessed the theft, built around the photo the system had returned. The
output did not replace the detective's judgment. It gave the detective a
suspect and the confidence to seek a warrant.

### F3 · Stakes — `irreversible` · `third party` · `unaware`

Thirty hours in custody and an arrest in front of his children are not restored
by a dismissal. Williams had no relationship with the deployer and no notice
that a search had been run on his license photo.

### F4 · Failure mode — `false positive` + `inference chain`

- **`false positive`.** The search returned the wrong man.
- **`inference chain`.** A candidate list became a suspect, a lineup built
  around that candidate became an identification, and the two together became
  probable cause. Each step relied on the one before.

### F5 · Reach failure — `reached`

Reached by settlement, with court-retained enforcement. A settlement is not a
judgment, and no court ruled on the merits.

The vendor was not a party, so no theory against the developer was tested.
Compare RF-001 (vendor disclaims usage oversight) and RF-002 (vendor reached as
agent).

A later case arising from the same department's use of the same technology was
dismissed in 2025; see `DEFERRED.md`. Together, the two outcomes suggest that
the reach in this record came through settlement rather than through settled
doctrine.

### F6 · Intervention layer — `deployment rule` + `disclosure` + `model`

- **`deployment rule`.** The settlement's core: no arrest on a face recognition
  lead without independent evidence. This is the same mechanism RF-001
  identified as missing for ALPR.
- **`disclosure`.** Face recognition use documented and sent to prosecutors.
- **`model`.** Probe-image quality and known demographic error differences are
  model-layer facts. The settlement addresses them through documentation and
  training rather than accuracy requirements.

### Derived

`model_performed_as_designed` = **false**

The system returned an incorrect match (F4 `false positive`).

---

## Comparison with RF-001

| | RF-001 Isaacs | RF-006 Williams |
|---|---|---|
| System | ALPR network | Face recognition |
| Model performed as designed | true | false |
| Discretion | expanded | expanded |
| Failure mode | inference chain + absence | false positive + inference chain |
| Reach | not a state actor · immunity · no defect | reached (settlement) |
| Key remedy | corroboration before arrest | corroboration before arrest |

The model was right in one case and wrong in the other. The harm, the F2 value
and the remedy were the same. That is evidence that accuracy is not the layer
these harms turn on.

## Open questions

- The investigative lead report and its stated limits. *(F2.)*
- The vendor of the search software. *(F5, F6.)*
- Results of the settlement's audit of cases since 2017. *(F4 scale.)*

## Not claimed

- No fault assigned to any individual beyond what the settlement records.
- No legal conclusion; the case settled without findings.

## Sources

Primary:

- Final Order of Dismissal and Settlement Agreement, 28 June 2024.
  <https://assets.aclu.org/live/uploads/2024/06/Final-Order-of-Dismissal-and-Settlement-Agreement.pdf>
- Docket summary, Civil Rights Litigation Clearinghouse, case 44401.
  <https://clearinghouse.net/case/44401/>

Secondary:

- ACLU, case page and settlement summary.
  <https://www.aclu.org/cases/williams-v-city-of-detroit-face-recognition-false-arrest>
- Michigan Public, 28 June 2024.
  <https://www.michiganpublic.org/criminal-justice-legal-system/2024-06-28/it-didnt-make-sense-at-all-wrongful-facial-recognition-arrest-leads-to-landmark-settlement>
- Associated Press, via ABC News, on the $300,000 payment.
  <https://abcnews.go.com/US/wireStory/detroit-paying-300000-man-wrongly-accused-theft-making-111531146>
