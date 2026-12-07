# Install OCTFIS Functional QA

The package has one skill folder, `octfis-functional-qa/`, containing `SKILL.md`, `assets/`, `references/`, and `scripts/`. Download a packaged release, or build a ZIP from the checked-out source.

```sh
python tools/build_skill.py dist/octfis-functional-qa.zip
```

The build uses the tracked [package manifest](../tools/skill-files.txt). When downloading from GitHub, the release attestation can be checked with `gh release verify-asset VERSION PATH_TO_ZIP` for immutable releases. [GitHub verification guide](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/verify-release-integrity)

Use one installation per client and scope. Keep the folder name `octfis-functional-qa`. Use your home directory for `~`, typically `%USERPROFILE%` on Windows.

| Client | Place the extracted skill folder inside | Invoke it |
| --- | --- | --- |
| Codex | Application workspace `.agents/skills/` or personal `~/.agents/skills/` | Pick the skill or use `$octfis-functional-qa`. [Codex skill docs](https://learn.chatgpt.com/docs/build-skills) |
| Claude Code | Application workspace `.claude/skills/` or personal `~/.claude/skills/` | Use `/octfis-functional-qa`. [Claude Code skill docs](https://code.claude.com/docs/en/skills) |
| Claude.ai | Upload the ZIP with its top-level skill folder through the custom Skills settings. Follow the account prerequisites shown by Claude. | Enable the skill and ask Claude to use OCTFIS Functional QA. [Claude custom skill docs](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) |
| Google Antigravity | Application workspace `.agents/skills/` or personal `~/.gemini/config/skills/` on the current App, CLI, and IDE | Mention the skill by name or use `/octfis-functional-qa` where the client exposes skill commands. [Antigravity skill docs](https://antigravity.google/docs/skills/) |

**Check discovery and browser access separately.** First ask for a plan with a fictional requirement. The agent should return proposed cases and identify missing facts. Next, confirm that the client has an approved browser tool that can see the designated test session. Skill installation provides the instructions. Browser control and sign-in depend on the client and tools. If browser access is unavailable, use plan-only mode or provide separately collected, redacted evidence.

See [the first-run guide](first-run.md) for a copyable prompt and [the evaluation guide](evaluation.md) for smoke scenarios.
