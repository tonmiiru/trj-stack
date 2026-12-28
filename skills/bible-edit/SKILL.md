---
name: bible-edit
description: Update, refine, reconcile, or expand an existing canonical project Bible.md using new decisions, conversation context, research, news, or implementation evidence. Use for Bible Edit or Bible Update, including bringing older Bibles up to the latest shared coverage standard while preserving user edits, sources, and decision history. Do not create a competing Bible.
---

# Bible Edit

Keep the existing Bible precise, current and coherent without erasing its history or the user's work. Treat it as the project's living source of truth, not a disposable generated document. Make the smallest complete change that addresses the request and its real dependencies.

## Establish the baseline

1. Resolve the project and canonical Bible using the requested file, project instructions, README/vault links and repository context. Recognize `Bible.md` and established project-specific names. Do not pick a backup, worktree copy or similarly named project's file by filename alone.
2. If there are several plausible canonical files, compare references, content and provenance; ask only when the ambiguity cannot be safely resolved. If none exists, use `bible-create` when the request includes creation, or ask whether to create one.
3. Read the entire current Bible, not just search hits. Inspect relevant linked specifications, source/verification evidence, current conversation and new inputs. Record which sources are actually accessible. Read applicable file/project instructions.
4. Record a baseline hash or modification time and inspect the existing working diff if the directory is versioned. Preserve uncommitted user edits. Keep a recoverable baseline through existing version history or a private temporary snapshot outside the canonical document path; do not litter the project with competing `Bible-final-v2.md` files.
5. Identify the requested change, supporting evidence, affected sections and dependencies. For “Bible Update,” “bring it up to the current standard,” or another full refresh, first read [the current shared Bible coverage standard](references/bible-blueprint.md) bundled with this skill. For a narrow correction, only change relevant domains.

## Upgrade an older Bible to the current standard

1. Map the current document against all 14 domains in the shared standard. Internally classify each as covered, partial, missing, not applicable, or blocked by evidence. Treat equivalent existing sections as covered; headings and word count alone are not evidence of coverage.
2. Fill relevant gaps from verified project material. Prioritize missing decisions, ICP, actual feature status, financial assumptions, and entity/tax/bookkeeping where applicable. If a material answer is unknown, add a labeled open question, why it matters, and the next check. Never fabricate facts to fill the outline.
3. Make the smallest structural changes that improve coverage. Preserve unique content, dated decisions and reversals, existing useful anchors, user edits, and project-specific conventions. Use the standard’s numbering for added structure when practical, but do not renumber or rewrite solely for conformity.
4. Verify coverage again after saving, review the actual diff, and report the domains added, meaningful gaps left open, and any evidence limits. A standard upgrade applies to the requested Bible only, not other projects or downstream documents.

## Reconcile new information

Read [references/update-playbook.md](references/update-playbook.md) for source reconciliation, preservation, impact analysis and change records.

Keep these distinctions explicit, preserving compatible existing terminology:

- **Founder decision:** An explicit user choice. A later clear user decision can supersede an earlier one; retain the dated history and rationale when known.
- **Verified fact:** An observed, cited fact with a date and evidence limits.
- **Assumption / hypothesis:** An untested belief or model input with a validation path.
- **Proposal:** A suggested choice, not silently promoted to a decision.
- **Open / blocked:** A material unresolved question, conflict or dependency.

Separate all of these from execution status: planned, implemented, locally validated, deployed and verified in use. Code can establish implementation, not business intent or production verification. An owner decision establishes intent, not implementation or permission for unrelated actions.

Check the latest relevant sources for changing prices, competitor capabilities, regulations, provider features and consequential news. Prefer primary sources and preserve source dates, scope and limitations. New external information may invalidate a factual assumption; it does not authorize changing the founder's strategy. Label proposed responses separately. If the conflict materially changes direction and cannot be resolved from the user's latest instruction, ask one focused question and continue independent edits.

Do not imply an unchanged section was reverified. If evidence cannot be accessed, retain its historical attribution, label stale/unverified status when consequential, and record the missing check. Do not delete sources simply because a link is now broken or rewrite old observations as current facts.

## Apply a coherent, minimal update

Edit the canonical file in place. Preserve user-authored prose, comments, frontmatter, protected blocks, custom sections, IDs, anchors, wikilinks and established organization unless the requested change needs them altered. Preserve meaning when tightening wording. Never replace an entire Bible from memory or a generic template.

Propagate accepted changes to affected summaries, journeys, scope, pricing/economics, funding, architecture, operations, GTM, risks, metrics, acceptance criteria and roadmap. Search for affected concepts and numbers, not just literal strings. Do not globally replace historical values that must remain as dated prior decisions. Recalculate dependent numbers with explicit assumptions.

Keep current truth easy to read. Move superseded direction into a concise dated decision/change entry, preserving evidence and why it changed; do not leave contradictory current promises scattered across the file. Record unresolved discrepancies explicitly when user intent and observed implementation differ.

Add missing relevant domains with substance, or a specific open question and its consequence when information is unavailable. Use the coverage checklist proportionally. Include funding/fundraising even if the correct current position is bootstrapping, no raise planned, or funding direction still open.

Update the document date and a concise material-change record with affected sections, reason and supporting source. Keep decision dates, event dates, observation dates and review dates distinct. Preserve IDs where present. Do not fabricate version increments, sources, approvals, owners or deadlines.

If consolidating duplicates, merge unique valid content into the established canonical file and preserve conflicting history. Do not delete, rename or redirect other files without authorization; report remaining duplicate pointers and propose cleanup. Keep supporting details linked, with the Bible retaining the governing summary.

Document work grants no permission to deploy, purchase, contact others, move customer data or schedule monitoring. Do not edit application code or unrelated documents merely because the Bible identifies needed changes. List affected downstream artifacts and update them only when included in the request.

## Verify preservation and deliver

Before writing, re-read the target or compare the baseline hash. If it changed, rebase the planned edits onto the latest content. After writing, inspect the actual diff against the baseline: every change must be requested, evidentiary, necessary for coherence, or a clearly labeled proposal. Restore any unintended deletion or unrelated rewrite.

Verify:

- User edits, unique sections, comments, sources and material decisions are retained.
- Accepted changes are consistently reflected across dependent sections; historical records remain truthful.
- New factual claims have support; unverified information and open conflicts remain visible.
- Pricing, units, currency, period and calculations reconcile; targets are not measured results.
- Dates, contents links, anchors, wikilinks and local supporting links still work.
- No stale promise is accidentally presented as current; no deployment or acceptance is invented.
- The saved file is readable, and only intended files changed.

Return the canonical path/link, a short account of material changes and affected domains, retained or superseded decisions, and any unresolved questions or evidence gaps. State the scope of verification honestly. Do not report a full refresh if only a narrow section was checked.
