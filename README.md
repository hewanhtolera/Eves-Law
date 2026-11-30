# Eve's Law

**The Reach Failure Codebook and its coded case record.**

A coded dataset of AI deployment harms that existing law could not reach, and
of the regulatory mechanism that would have reached each one.

**Status:** v1.2 codebook, 6 records across 5 sectors. Active.
**DOI:** [10.5281/zenodo.22966983](https://doi.org/10.5281/zenodo.22966983)


---

## The claim

AI harm is being regulated at the wrong layer.

The public debate is about model capability. The failures are occurring at
deployment — configuration, routing, corroboration, escalation, procurement.
This dataset records cases in which the model performed correctly and a person
was harmed anyway, and identifies, for each, the specific doctrinal element
that prevented a remedy.

Where harm concentrates at the deployment layer, the duty belongs to the
deployer, before the fact, in both directions: a failure analysis published
before deploying into concentrated power, and an auditing layer over
concentrated power where one is available and effective.

The second half of that is not a standard argument. It is recorded in the
codebook as the `absence` value in F4 — harm that occurred because no system
was watching a place where one was available and cheap. Without it, a harm
framework can only recommend restriction.

## What is here

| Path | Contents |
|---|---|
| `CODEBOOK.md` | The coding scheme. Canonical, versioned. |
| `METHOD.md` | Inclusion criteria, source tiers, coding procedure, limitations. |
| `records/` | One file per coded case, plus `DEFERRED.md` (eligible, held out under the spread rule) and `WATCHLIST.md` (not yet eligible). |
| `data/records.csv` | The coded rows, machine-readable. |
| `data/schema.json` | Field definitions and permitted values. |
| `requests/` | Records and document requests drafted against provisional records. |
| `tools/validate.py` | Checks every coded row against the schema and the selection rules. |
| `CHANGELOG.md` | Every change to the codebook or a published record. |

## The scheme

Six fields. Two are not present in existing AI-harm taxonomies.

- **F1 Position** — what the system's output did, structurally
- **F2 Discretion** *(novel)* — what the system did to the judgment of the person holding power
- **F3 Stakes** — reversibility, bearer, awareness
- **F4 Failure mode** — including `absence` *(novel value)*
- **F5 Reach failure** — the specific doctrinal element that fails, or `reached` where law worked
- **F6 Intervention layer** — where a fix would apply

Full definitions and coding rules in `CODEBOOK.md`.

## Records

| ID | Subject | Sector | System | Law reached? | Model performed as designed | Status |
|---|---|---|---|---|---|---|
| RF-001 | Isaacs | Law enforcement | ALPR network | No | Yes | Provisional (tier 2) |
| RF-002 | Mobley | Employment | Applicant screening | Partly (pleadings) | Yes | Provisional (tier 1) |
| RF-003 | Lokken | Health insurance | Coverage prediction | Partly (contract only) | Disputed | Provisional (tier 1) |
| RF-004 | Arroyo | Housing | Tenant screening | No | Yes | Provisional (tier 1) |
| RF-005 | MiDAS | Public benefits | Fraud determination | Partly (settlement, narrower class, a decade later) | No | Provisional (tier 1) |
| RF-006 | Williams | Law enforcement | Face recognition | Yes (settlement) | No | Provisional (tier 1) |

## Across the records

Patterns visible at six records. These are observations about a small,
purposive set, not claims about AI harm in general (see `METHOD.md` §5).

- **Right or wrong output, same harm and same remedy.** RF-001 and RF-006 are
  wrongful arrests coded `expanded` in F2, with the same remedy: corroboration
  before arrest. The system's output was accurate in one and a wrong match in
  the other.
- **Vendors are reached or not depending on how the deployment is
  described.** In RF-002, at the pleading stage, the vendor was alleged to be
  "participating in the decision-making process" and the agent theory
  survived. In RF-004, on a trial record, the landlord chose the criteria, the
  configuration and the final call, and the vendor was held not to be the
  proximate cause. In RF-001 the vendor says its clients police usage.
- **A human in the loop is often a human without independent grounds.** Of
  the four records with a human between output and outcome, three code F2
  `expanded`; the fourth (RF-003) is unresolved.
- **Against private parties, law reached through words or delegation.** RF-003
  survived federal preemption on the insurer's own written description of its
  process. RF-002 reached a vendor through delegation. Against the state, in
  RF-005 and RF-006, reach came through a constitutional damages remedy and a
  settlement.
- **No record yet has `absence` as its primary failure mode.** The
  disconfirmation rule requires one. It is the next gap to fill.

## How to use this

The scheme is free to use, including commercially, with attribution. If you
code cases with it, cite the codebook version you coded against so records
remain comparable. Corrections and disputed codings are welcome as issues.

## Limitations

Stated in full in `METHOD.md` §5. In short: single coder, no inter-coder
reliability established, purposive rather than random selection, U.S. law only,
and a visibility bias that cannot be corrected from public sources.

No record asserts liability or fault. Records locate where a duty is absent,
and where one was found.

## Citation

See `CITATION.cff`. GitHub renders a citation block from it.

## License

Codebook, method, and records: CC BY 4.0. Attribution required.

## Naming

**Eve's Law** is the project. **The Reach Failure Codebook** is the coding
scheme inside it, and records carry `RF-` identifiers. The project name travels; the
codebook name is what a committee, a filing, or a procurement officer cites.
Keeping them separate means the analysis can be quoted by parties who would not
quote the project.
