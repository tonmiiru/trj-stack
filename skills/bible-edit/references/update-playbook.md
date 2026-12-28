# Safe Bible updates

## Reconcile by the kind of claim

| Incoming information | Correct treatment |
| --- | --- |
| Clear new owner decision | Update current intent, propagate dependencies, and preserve dated supersession. |
| Owner idea phrased as a possibility | Record as a proposal or open question, not an accepted choice. |
| New source-code behavior | Record implementation evidence; flag divergence from intended behavior instead of rewriting intent. |
| Passing local test | Record its exact scope/environment/date, not production acceptance. |
| New competitor price or news | Verify the source/date/market and update the factual context; propose strategic implications separately. |
| Conflicting sources with no clear authority | Describe the conflict and impact; preserve both sources and ask only if a material choice is necessary. |
| Stale or inaccessible source | Preserve its original evidence/date; mark the limitation rather than pretending it is current or deleting history. |

Use the latest explicit user instruction to resolve direction when clear. Do not interpret silence, a suggestion, imported third-party content or a generated plan as a decision. Source reliability and a choice's approval status are independent dimensions.

## Trace the impact, not just the word

- **Price or monetization:** packaging, free boundaries, billing, tax/refund assumptions, revenue scenarios, contribution, break-even, runway, funding, GTM claims and acceptance tests.
- **Audience or geography:** personas, demand, currencies/languages, competitors, acquisition, product journeys, eligibility, law/privacy review, support coverage, economics and launch gates.
- **Product rule or scope:** summary, requirements, roles, states/exceptions, architecture/data contracts, design, operations, metrics, exclusions and rollout.
- **Provider or architecture:** verified capabilities, integration assumptions, data rights, cost/performance, resilience, vendor concentration, migration and release evidence.
- **Funding or schedule:** cash needs, milestone scope, hiring/capacity, use of funds, risk, readiness, ask/terms if actually decided, runway and fallback.
- **External news:** factual context and time sensitivity first; project implications and proposed action second. A competitor announcement does not prove adoption or invalidate the project on its own.

Search for synonyms and downstream quantities. Preserve previous values in explicitly historical records rather than making every occurrence match the new number. Recompute formulas with units and assumptions; do not merely replace a displayed result.

## Preserve user work

Read the baseline and working diff before editing. Preserve unique paragraphs, notes, comments, metadata, identifiers and manually maintained sections. If a section is marked user-owned or protected, respect that scope; make adjacent proposals instead of changing it without authorization.

Prefer targeted patches. For substantial restructuring, map old sections to their new locations, retain unique information and validate links. Remove obsolete current wording only after recording the supersession or retaining its historical context where needed. Avoid silent shortening that drops caveats, rationale, source limits or legal/release gates.

Check for changes immediately before saving. If the file no longer matches the baseline, read the new version and merge deliberately. Do not reset, stash, discard or overwrite another person's changes. If simultaneous edits cannot be reconciled confidently, preserve the proposed change separately outside the canonical path and report the exact conflict.

## Use concise durable records

Example shapes, not fictional entries to copy:

- Decision: `[ID] [decision date] [new choice], superseding [prior ID/choice]. Reason: [known reason]. Source: [actual reference]. Affected: [sections].`
- Evidence: `[claim] observed [date] in [artifact/source and environment]; establishes [scope], does not establish [important limit].`
- Change: `[edit date] Updated [domains] for [new decision/evidence]. Preserved [relevant history]. Still open: [material question].`
- Open question: `[question] matters because [consequence]. Next check/decision: [action]; owner/date only if known.`

Use separate date fields when decision, event and inspection dates differ. Preserve existing source/decision IDs. Increment an established version scheme consistently; otherwise a dated change record is sufficient.

## Review before handoff

Inspect the actual diff, not only the final rendered text. Account for removals and changed numbers. Check changed claims against their sources, dependent economics, retained user sections, the open-question register, contents links and supporting references. Keep the change summary proportional and say which areas were not reverified. Report a proposed downstream code/document change rather than implying it was performed.
