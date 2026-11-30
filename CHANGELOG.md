# Changelog

All changes to the codebook, the method, or a published record are recorded
here with a date and a reason. Records are corrected in place and never
silently revised or withdrawn.

## [1.1] — 2026-10-24

Prepared 24 October 2026; published 30 November 2026.

Codebook and schema:

- F1 Position now permits a second value where the output did both (e.g.
  `retrieve` + `flag`). Reason: RF-001 was coded with two F1 values under v1.0,
  which permitted one. The rule now matches the coding. RF-001 is unchanged.
- F5 Reach failure gains the value `reached`, for a claim that survived against
  the defendant at a stated procedural stage. Reason: the disconfirmation rule
  in `METHOD.md` §2 requires cases where law worked, and v1.0 had no value to
  record one.
- Schema: `provisional` status redefined as "documents needed to settle a field
  are outstanding", so that it applies at any source tier.
- Vocabulary: the codebook is referred to as a coding scheme; a fix "applies"
  at a layer rather than "binds"; regulatory instruments are called
  mechanisms. No change in meaning.

Records:

- RF-002 (Mobley) added, coded against v1.1 at source tier 1, provisional.
  Selected under the disconfirmation rule.
- RF-001: remedy map column headings updated to the new vocabulary. No coding
  change.
- RF-001: header corrected to match `requests/RF-001.md`, which states the
  request is drafted and not yet filed.
- requests/RF-002.md added.

Housekeeping:

- CITATION.cff: placeholder DOI replaced with 10.5281/zenodo.22966983;
  version 1.1.
- records/DEFERRED.md: fixed literal line-break characters.

## [1.0.1] — 2026-09-25

Archival release for DOI registration. No change to codebook, method, or records.

## [1.0] — 2026-09-25

Initial release.

- Codebook v1.0: six fields (F1 position, F2 discretion, F3 stakes,
  F4 failure mode, F5 reach failure, F6 intervention layer) and the derived
  `model_performed_as_designed` flag.
- Method v1.0: inclusion criteria, spread and disconfirmation rules, source
  tiers, coding procedure, stated limitations.
- Record RF-001 (Isaacs), coded at source tier 2, provisional.
