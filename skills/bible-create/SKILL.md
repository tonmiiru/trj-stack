---
name: bible-create
description: Create a comprehensive, living project Bible.md from conversations, project artifacts, and research. Use for Bible Create, a new project bible, founding specification, or whole-project source of truth covering mission, customers, product, competition, pricing, monetization, fundraising, operations, and delivery. For revisions to an existing Bible, use bible-edit instead.
---

# Bible Create

Create the project's single, coherent, editable source of truth. Capture what the project is, why it matters, how it operates and earns or receives funding, what has been decided, what is actually proven, and what must happen next. Write a substantive working document, not a generic outline, promotional pitch, or transcript dump.

## Resolve the project and source material

1. Resolve the canonical project directory and read its applicable instructions. Follow the user's destination and the project's existing conventions. Check for duplicates before creating a new directory.
2. Look for `Bible.md`, project-named Bibles, README links, vault indexes, and competing copies. If a canonical Bible already exists, use `bible-edit` and update that file rather than starting another. If that skill is unavailable, follow the same preservation rules: inspect first, make targeted edits, keep decisions and sources, and review the diff. Ask only if the canonical target is genuinely ambiguous.
3. Gather the relevant accessible conversation history, user-provided documents, product plans, and supporting artifacts. Use available history/search tools when needed. Do not claim to have reviewed all prior discussions if only the current conversation is accessible. Record the coverage and missing sources.
4. For an existing product, inspect enough source, tests, configuration descriptions, and release evidence to distinguish intended behavior from the current implementation. Avoid copying secrets or private customer data.
5. Treat the latest explicit user choices as direction, source/code as evidence of observed behavior, and older plans as historical context. Do not collapse them into one authority ranking: observed code does not override a product decision, and a product decision does not prove that code or production matches it. Surface material conflicts.

Ask a compact question only for essential missing information that prevents a useful draft or changes its direction. Otherwise use safe, clearly labeled assumptions and keep working. Do not require the user to answer a long questionnaire before producing value.

## Build the whole-project narrative

Read [the shared Bible coverage standard](references/bible-blueprint.md) before drafting. Use its 14 domains, including the detailed numbered prompts, to cover every relevant topic. Make the Ideal Customer Profile explicit, distinguish feature intent from verified live behavior, and cover entity, tax and books where applicable. Start numbering at 1, then 1.1, then 1.1.1 for detail. Follow project conventions where compatible; the standard is a coverage checklist, not a form to reproduce verbatim. Omit irrelevant detail and mark material unknowns rather than inventing facts.

Keep these elements easy to find:

- A one-page project summary: concept, mission, vision, problem, audience, solution, first market, differentiation, commercial/funding model, present stage, proof and largest unknown.
- Product/service scope, primary and exception journeys, business rules, design direction, technology/data boundaries, delivery and acceptance gates.
- Customers and demand, market and competitors, monetization, pricing/packaging, unit economics, financial scenarios, explicit fundraising/funding strategy, GTM and retention.
- Operating model, people/decision rights, suppliers, support, legal/compliance review needs, risks, metrics, sequenced roadmap and next actions.
- Distinct decision, assumption, open-question, source, and material-change records. Use compact registers rather than duplicating long prose.

A concept-stage Bible should still contain useful proposed options, tradeoffs, example journeys, economic scenarios and validation plans. Unknowns are not permission for invented facts. Give each consequential unknown its impact and next validation step; name an owner or deadline only when known.

## Keep evidence and status honest

Use a clear, consistent vocabulary, adapting existing labels when present:

- **Founder decision:** Explicit user choice, dated and attributed to the accessible conversation or document.
- **Verified fact:** Supported by a named inspected artifact or source, with an observation date and limits.
- **Assumption / hypothesis:** Untested input or belief, with implications and a way to test it.
- **Proposal:** A recommended choice with rationale and tradeoffs; not accepted merely because it appears here.
- **Open / blocked:** An unresolved question, dependency or contradiction, with the next step and owner if known.

Keep execution state separate: planned, implemented, locally validated, deployed, and verified in use are different claims. Do not infer revenue, traction, partnerships, compliance, launch readiness or a live integration from a plan, screenshot, code, or passing build.

Research volatile claims when relevant using available authorized sources: competitors and prices, provider/platform capabilities, market data, industry requirements, and critical dependencies. Prefer direct primary sources. Put source IDs or links near material claims, retain publication/observation dates and geographic/currency scope, and note limitations. Distinguish news reports from confirmed project impact. Never invent sources or pretend inaccessible evidence was reviewed. If research is unavailable, mark the claim unverified and name the needed check.

For financial models, state inputs, units, currency, period, formulas and sources. Separate transaction volume from revenue, revenue from profit, and profit from cash flow. Use scenarios and sensitivity when evidence is weak. Keep personal wealth, exact account identifiers and unrelated sensitive details out of the document; include only authorized, necessary project financial context.

## Make one maintainable source of truth

Use `Bible.md` for a genuinely new document unless the user or project already establishes another canonical name. Keep the summary, governing decisions and essential cross-domain reasoning in this file. Link lengthy implementation procedures and detailed research instead of producing competing Bibles. Do not merge unrelated projects' content into one Bible.

Include project owner if known, canonical path, last-updated date, evidence coverage, stage, and a navigable contents list. Use the user's/project's known timezone when dating observations. Do not equate the document update date with reverification of every fact.

Read [references/maintenance-and-reuse.md](references/maintenance-and-reuse.md) for the document contract and downstream reuse. Use structures learned from other Bibles without copying their private facts, prices, architecture or decisions into this project. Keep user wording and sources where their meaning matters.

Creating the Bible authorizes this document, not product implementation, publication, outreach, spending, accounts, fundraising solicitation or recurring monitoring. Record proposed next work without performing it unless separately requested.

## Review and deliver

Check substantive coverage, source support, calculations, internal consistency and actionability. Trace dependencies: audience ↔ use case ↔ channel; price ↔ costs ↔ cash needs; scope ↔ capacity; promises ↔ technical/operational controls; funding ↔ milestones. Surface rather than conceal unresolved conflicts.

Verify the saved file exists and is readable, contents links resolve, local supporting links are valid, labels remain distinct, and no scaffolding or invented evidence remains. Do not overwrite a Bible that appeared or changed while drafting: re-read and reconcile first. Review the diff when modifying any existing file. Preserve unrelated files.

Return the canonical document path/link, a brief summary of coverage, the few most consequential open questions, and what was researched versus proposed. State evidence limits and any blocked work. Do not claim the project is approved, built, or launch-ready because the document is complete.
