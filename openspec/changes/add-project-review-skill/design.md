# Design

## Context

The workflow from `add-automatic-pr-review` runs Anthropic's `code-review` plugin. Claude Code also has a separate built-in `/code-review` skill. See proposal.md for the motivation.

## Goals / Non-Goals

**Goals:**
- Keep bug finding maintained upstream; keep only project rules here.
- Same review locally and on GitHub.

**Non-Goals:**
- Copying the specs into the skill. It points to them, and they win if they differ.

## Decisions

**A separate skill that calls the built-in one.** `/project-review` invokes `/code-review` through the Skill tool, then adds its own checks. Alternatives:
- A project skill named `code-review`: it would replace the built-in skill instead of extending it.
- Only a `REVIEW.md` with rules: supported by `/code-review`, but it is not a skill and cannot control how results are posted.
- Keeping the plugin and adding a second review: two sets of comments per pull request.

**The skill posts everything itself.** `/code-review` runs without `--comment`, so its findings and the project findings are checked, merged and posted once.

**The workflow decides whether to review.** It looks for an earlier summary from Claude before starting Claude, so later pushes cost nothing. The plugin left this check to the model.

**`/review` comments start another review.** The same job also listens to `issue_comment`, limited to owners, members and collaborators. Runs started by a comment do not appear among the pull request's checks, so the job reacts to the comment instead: 👀 at the start, 😕 if no summary was posted. This needs `pull-requests: write` for the job token. Alternatives: `@claude review`, which reads like a general assistant that is not set up here, and a label, which is less discoverable and has to be removed each time.

**Subagents stay in the foreground**, because of [claude-code-action#1646](https://github.com/anthropics/claude-code-action/issues/1646).

## Risks / Trade-offs

- [A pull request could change the skill that reviews it] → The action takes `.claude/` from the base branch. Changes to the skill therefore only apply after merging.
- [Rules in the skill drift from the specs] → The skill reads the specs on each run and gives them precedence.
- [Reviews take longer and use more of the subscription than the plugin did] → One review per pull request, `medium` effort, 30-minute timeout.
- [Later pushes are not reviewed] → Accepted; comment `/review` or run the skill locally.

## Migration Plan

Merge, then check the review on the next pull request. Rollback: revert the merge; the app and the secret do not change.
