# Architecture One Pager

Decision-oriented architecture one-pagers for technologies, frameworks, platforms, products, methods, architecture practices and IT trends.

Ask for a specific topic, for example “Skapa en one-pager om Event Storming”. Generic starters ask one concise question for the missing topic. The report follows an eight-step workflow, matches the latest request's language and ends with exactly one recommendation. Current and material claims require inspectable sources.

## Source and distributions

The authoritative behavior is in [canonical/core.md](canonical/core.md) and [the one-pager Skill](canonical/skills/architecture-one-pager/behavior.md). Knowledge and three golden examples are optional supporting material. The historical Custom GPT instructions are preserved in `gpt-configuration/` but no longer drive builds.

Six active distributions derive from the same sources:

- ChatGPT Chat: attach the chat ZIP and request START-HERE.md.
- ChatGPT Plugin: install the plugin ZIP.
- Claude Project: import the project instructions and optional knowledge.
- Claude Skills: import the skill package.
- Claude Plugin: install the plugin and invoke `/architecture-one-pager:architecture-one-pager`. No start router is needed for a single skill.
- OpenCode: unpack into a workspace and use AGENTS.md.

The checked-in canonical GPT Byggaren **1.7.1** builder is separate from product version **1.4.0**. No project-specific Engine ZIP or MCP tool is required.

## Build and verification

```bash
export PYTHONDONTWRITEBYTECODE=1
python3 -m pip install pyyaml jsonschema
python3 scripts/lint_gpt_project.py
python3 scripts/build_distributions.py
python3 scripts/validate_gpt_builder_tests.py
python3 scripts/validate_runtime_parity.py
python3 scripts/validate_runtime_regressions.py
python3 -m unittest discover -s tests -p 'test_generated_one_pager.py' -v
python3 scripts/validate_distributions.py
python3 scripts/validate_generated_delivery.py --project-root . --version "$(cat VERSION)" --require-current-targets
```

The build produces seven ZIPs in `dist/`: project, chat, plugin, claude-project, claude-skills, claude-plugin and opencode, plus checksums and a delivery manifest. CI uses VERSION for normal builds and the release tag for releases. Static verification does not establish functional parity in the six hosts.

See [PROJECT.md](PROJECT.md), [STATUS.md](STATUS.md), [migration notes](docs/gpt-builder-1.7.1-migration.md) and [acceptance tests](docs/generated-output-acceptance.md).
