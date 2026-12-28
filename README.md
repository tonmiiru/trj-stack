# Bible.md Skills

Give your coding agent one place to learn what your project is, what you decided, what actually shipped, and what is still unknown.

| Skill | Use it to |
| --- | --- |
| [`bible-create`](skills/bible-create/SKILL.md) | Build the first project Bible from your notes, docs, code, and evidence. |
| [`bible-edit`](skills/bible-edit/SKILL.md) | Update an existing Bible without losing decisions, sources, or your edits. |

The [coverage guide](skills/bible-create/references/bible-blueprint.md) spans 14 areas, including the ideal customer profile, product, finances, legal entity, design, and roadmap. Use what's relevant. A proposal isn't a decision, and working code isn't proof of a live release.

## Install in Codex

Start with the [step-by-step guide](docs/guide.md) for a pinned install, example prompts, and troubleshooting. If you already have a checkout of this repo, copy the complete skill folders into your project. Run these commands only if those skill folders do not already exist at the destination.

```sh
TARGET="/path/to/your/project"
mkdir -p "$TARGET/.agents/skills"
cp -R skills/bible-create skills/bible-edit "$TARGET/.agents/skills/"
```

For a personal installation across projects, use `~/.agents/skills/` instead. Start a new Codex session in your target project. For other [Agent Skills](https://agentskills.io/) clients, copy the folders to that client's skills directory. The skills are Markdown and don't require a plugin, API key, or external service.

## Try it

```text
Use $bible-create to create Bible.md from the README, my notes, and the
current repo. Separate what I've decided from what you can verify.
```

```text
Use $bible-edit to update Bible.md: we're moving to a two-week pilot.
Preserve the earlier decision in the history, retain my notes,
and show me what changed.
```

[See a fictional before-and-after](examples/README.md). You can also copy the [blank starter](examples/Bible.template.md) without installing either skill.

## Reuse it

Once your Bible is current, ask your agent to read it before drafting a pitch, writing a product brief, or picking up work in a new session. Tell it which claims may be repeated and what should stay internal.

## Keep your project data private

This repository shares the **method**, not anyone's actual project Bible. Before committing your own Bible, check who can read that repository and whether the document contains confidential strategy, customer data, or financial information. Store private Bibles privately; share only a reviewed copy.

## Contributing

Open an issue or PR with a fictional reproduction. If you change the coverage guide, keep the two bundled copies identical so either skill can be installed on its own. Run `python3 tests/check_release.py` before submitting.

## License

[MIT](LICENSE).
