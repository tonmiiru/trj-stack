# Bible.md Skills: user guide

A project Bible is a single working document for the project's context and decisions. It is not a transcript, a pitch deck, or proof that a feature shipped. Treat it as the source for briefs, specs, and decks, and keep detailed evidence linked from it so there is only one copy to maintain.

## 1. Install and verify

These are [Agent Skills](https://agentskills.io/specification). Each skill is a complete directory with a `SKILL.md` and its own references. Neither skill needs the other installed for its primary workflow.

### Codex, project-only

Clone the tagged release from a terminal, then copy the two directories into the project that should use them:

```sh
git clone --branch v0.1.0 --depth 1 https://github.com/tonmiiru/bible-md-skills.git
cd bible-md-skills
TARGET="/path/to/your/project" # Replace with an existing project directory.
(
  set -e
  test -d "$TARGET"
  mkdir -p "$TARGET/.agents/skills"
  for skill in bible-create bible-edit; do
    if [ -e "$TARGET/.agents/skills/$skill" ] || [ -L "$TARGET/.agents/skills/$skill" ]; then
      printf 'Already installed: %s. Review the existing copy before upgrading.\n' "$skill" >&2
      exit 1
    fi
  done
  cp -R skills/bible-create skills/bible-edit "$TARGET/.agents/skills/"
)
```

Open a new Codex session in the target project and look for the skills in the skill picker, or invoke them by name. Install just one by copying its complete folder instead. For a user-wide install, copy the folders into `~/.agents/skills/` after checking that the destination doesn't already contain copies. The [Codex skills docs](https://developers.openai.com/api/reference/cli) describe project and user scopes.

### Other Agent Skills clients

Follow the client's instructions for where it discovers `SKILL.md` folders. Copy the entire folder, not just the Markdown entry point. These skills need no bundled executable, custom MCP server, or credentials. Access to a repo, chat history, or research source depends on the host and the permissions you grant. This release documents Codex installation; it does not claim verified behavior in every compatible client.

## 2. Create a Bible

Start with whatever you have: a dictated idea, notes, an existing README, customer evidence, or a repo. Tell the agent which sources it can use and where the canonical file belongs. You don't need answers to all 14 areas first.

> Use $bible-create to create Bible.md in this project. Use the README and these notes: we help volunteer garden coordinators cover missed watering shifts; we think email reminders might work; no one has tried it yet. Separate decisions, supporting evidence, proposals, and open questions.

Review the output before using it downstream. Check that there is only one canonical file, missing evidence is identified, and ideas are not reported as launched. An existing project Bible should be updated rather than duplicated.

## 3. Update a Bible

Give the agent the specific decision or evidence that changed. Name the canonical file if it is not obvious.

> Use $bible-edit on Bible.md. We're shortening the pilot from four weeks to two. Keep my note about the printed rota, preserve the original date and decision in the history, and review any metrics that depend on the pilot length. Show me the diff.

Check that the edit carries through to related sections, leaves unrelated text intact, and distinguishes a proposed change from a decision. To bring an older Bible up to the current standard, ask for a coverage review first. Keep the sections that already work rather than renumbering just to match the template.

## 4. What the guide covers

1. Project overview
2. Project idea and purpose
3. Customers and demand
4. Market and competition
5. Business model and pricing
6. Finances and fundraising
7. Product or service
8. Technology and data
9. Brand and design
10. Launch, growth, and retention
11. Operations and team
12. Metrics, risks, and roadmap
13. Evidence and project history
14. Project-specific sections, when relevant

The [full coverage guide](../skills/bible-create/references/bible-blueprint.md) shows what goes within each section. Use the depth that helps the project make decisions. The [fictional example](../examples/README.md) shows how an update preserves history and a hand-written note.

## 5. Reuse it for a brief or pitch

> Read Bible.md and draft a five-slide competition pitch. Lead with the problem and who has it. Use only verified claims about traction. Keep financial forecasts labeled as scenarios, and do not change Bible.md.

The skills maintain the underlying document. They do not generate or publish a deck automatically. Ask for the deck or export separately.

## Troubleshooting

- **The skill isn't listed:** Check the client’s skill directories, confirm the full folder and its `SKILL.md` are present, and start a new session in the target project.
- **Two copies appear:** Check project and user scope. Keep or invoke the version you intended, rather than overwriting an existing local customization.
- **The agent can't read a source:** Provide the relevant excerpt or give the host access explicitly. An inaccessible source is not verified evidence.
- **The output feels too long:** Ask for a one-page summary with links and a proportionate review of the 14 areas, not a filled-out form.
- **The project contains confidential details:** Keep the actual Bible out of public repos and share only reviewed extracts. This repository contains fictional examples, not private project files.
