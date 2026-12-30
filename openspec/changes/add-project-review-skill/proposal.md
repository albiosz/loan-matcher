# Proposal

## Why

The automatic review finds bugs but misses this project's own rules. In a test pull request it reported both planted bugs, but not the wrong notebook number or the missing entry in `notebooks/README.md`. The maintainer also wants the review to be a skill in this repository that can be adjusted and run locally.

## What Changes

- Add the project skill `/project-review`. It runs Claude Code's built-in `/code-review` and then checks the project's rules: specs, notebooks, data privacy and modeling mistakes such as leakage.
- The GitHub workflow runs this skill instead of the `code-review` plugin.
- A maintainer can start another review by commenting `/review` on the pull request.
- The workflow checks for an earlier review before it starts Claude, and every completed review ends with a summary comment.

Out of scope: blocking merges, automatic fixes, reviewing every push, and answering other comments to Claude.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `pull-request-review`: the review uses a skill in this repository that builds on Claude Code's maintained review, checks project rules, and can be run locally.

## Impact

- New: `.claude/skills/project-review/SKILL.md`
- `.github/workflows/claude-code-review.yml`, `README.md`
- The `claude-plugins-official` marketplace is no longer needed; app and secret stay the same
