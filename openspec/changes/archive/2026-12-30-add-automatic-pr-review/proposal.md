# Proposal

## Why

Pull requests in this solo project get no second pair of eyes unless a review is started by hand. An established review tool that runs on every pull request closes that gap without a self-written review prompt to maintain.

## What Changes

- Add a GitHub Actions workflow that runs Anthropic's official `code-review` plugin through `claude-code-action` on each pull request and posts the result there.
- Add `.github/` to the documented top-level layout, because GitHub only reads workflows from that folder.
- Document the behavior and the one-time setup (GitHub App, repository secret) in `README.md`.

Out of scope: `@claude` mentions, automatic fixes, making the review a required check, and custom review rules.

## Capabilities

### New Capabilities

- `pull-request-review`: which pull requests are reviewed automatically, what the review may do, and how its credentials are handled.

### Modified Capabilities

- `project-layout`: the top-level layout includes `.github/`.

## Impact

- New: `.github/workflows/claude-code-review.yml`
- `README.md`, `openspec/specs/project-layout/spec.md` (via delta, synced on archive)
- External dependencies: the Claude GitHub App, `anthropics/claude-code-action`, the `claude-plugins-official` marketplace, and a Claude subscription whose usage the reviews consume
- No notebooks or data change
