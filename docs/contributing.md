# Add a skill to TRJ Stack

Add one independently installable workflow at a time.

```text
skills/
  skill-name/
    SKILL.md
    agents/openai.yaml      # Optional client metadata
    references/            # Optional task-specific guidance
    scripts/               # Optional reviewed, tested helpers
```

1. Use a concise lowercase hyphenated skill name and a precise `name` and `description` in the SKILL.md frontmatter.
2. Write a concrete workflow with scope, deliverable and observable verification steps. Keep task-specific details in bundled references and link them using relative paths.
3. Declare real dependencies and permission boundaries. Do not embed credentials, customer files, private project examples, or installation steps that silently alter unrelated systems.
4. Add the skill and an example invocation to the appropriate category in [the skills index](../README.md). Document any client-specific requirements and test the workflow on safe, fictional inputs.
5. Run `python3 tests/check_release.py` and the appropriate skill validator. The package check validates structure and bundled references; it does not certify real-world agent behavior.

For the Bible skills specifically, update both bundled coverage guides together so either skill remains independently installable. Preserve the original names and examples when updating the workflows.

The repository is MIT-licensed. Include the appropriate attribution and compatible licensing for any adapted contribution; only publish content you have the right to share.
