# Design

## Context

The repository is public, has one contributor and had no GitHub Actions so far. Motivation: see proposal.md.

## Goals / Non-Goals

**Goals:**
- Use a maintained, widely used reviewer as published.
- Keep credentials out of the repository.

**Non-Goals:**
- Tuning what the reviewer flags. It reads `CLAUDE.md`, which is enough to start.

## Decisions

**Official `code-review` plugin through `claude-code-action`.** The workflow follows the [documented example](https://code.claude.com/docs/en/github-actions#run-a-skill). Alternatives:
- Managed [Code Review](https://code.claude.com/docs/en/code-review): no workflow file, but only for Team and Enterprise plans.
- A self-written prompt or skill: would have to be tuned and maintained here.

**Subscription token instead of an API key.** `CLAUDE_CODE_OAUTH_TOKEN` uses the existing Claude subscription, so there is no separate API bill. To switch to an API key, replace the input with `anthropic_api_key` and add the secret `ANTHROPIC_API_KEY`.

**Same-repository, non-draft pull requests only.** GitHub withholds secrets from fork pull requests. `pull_request_target` would expose them, so it is not used.

**Trigger on pushes as well as on opening.** The plugin skips pull requests that already have a comment from Claude, so a push normally costs only a short check. It does give a pull request its first review if it was opened before the setup or if an earlier run failed.

**Subagents run in the foreground.** `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1` is set for the job. The first real run ended after two turns without a comment, which matches a [known bug](https://github.com/anthropics/claude-code-action/issues/1646): the action ends the session while the plugin's background agents are still working. Remove the setting once that is fixed.

**Warn when nothing was posted.** A last step adds a warning to the run if the pull request has no comment from Claude. It does not fail the job, because skipping a trivial change is a valid outcome.

## Risks / Trade-offs

- [Later commits on an already reviewed pull request are not reviewed] → Accepted; run `/code-review` locally for another pass.
- [Reviews use up subscription limits] → One full review per pull request, and a 30-minute job timeout.
- [`@v1` and the plugin marketplace are moving references] → Accepted, since both are first-party and updates are wanted.
- [The action authenticates as the Claude GitHub App, whose token could write to the repository] → The plugin is instructed and pre-approved only for reading and commenting; tool calls beyond that need to pass the action's safety review. This is not a hard technical limit.
- [The review can miss bugs or be wrong] → It only comments; merging stays a human decision.

## Migration Plan

1. Install the Claude GitHub App and add the secret.
2. Merge the workflow.
3. Check the review on the next pull request, or on an open one after a push.

Rollback: delete the workflow file and the secret.
