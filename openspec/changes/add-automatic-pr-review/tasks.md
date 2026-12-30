# Tasks

## 1. Review workflow

- [x] 1.1 Add `.github/workflows/claude-code-review.yml` running the official `code-review` plugin with `--comment`; verify with `actionlint`
- [x] 1.2 Add `.github/` to the structure table and a "Pull request reviews" section to `README.md`; verify it names the app, the secret and what is skipped

## 2. Activation

- [ ] 2.1 Install the Claude GitHub App on the repository and add the secret `CLAUDE_CODE_OAUTH_TOKEN` (maintainer only); verify the secret is listed under Settings > Secrets and variables > Actions
- [ ] 2.2 After merging, verify that the next pull request gets a review comment from Claude

## Workflow follow-up

- Archive the change with `/opsx:archive` once activation is verified, so the requirements are synced into `openspec/specs/`.
