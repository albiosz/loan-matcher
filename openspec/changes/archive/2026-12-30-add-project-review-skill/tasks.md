# Tasks

## 1. Review skill

- [x] 1.1 Add `.claude/skills/project-review/SKILL.md`; verify that the built-in `/code-review`, invoked the way the skill does it, reports both planted bugs of pull request 5

## 2. GitHub workflow

- [x] 2.1 Run `/project-review` in `claude-code-review.yml` and skip pull requests that already have a summary; verify with `actionlint` and by running the summary lookup against pull requests 1 and 5
- [x] 2.2 Start a review when a maintainer comments `/review`; verify with `actionlint`
- [x] 2.3 Update "Pull request reviews" in `README.md`; verify it covers GitHub, local use and where to change the rules

## 3. Check on GitHub

- [x] 3.1 After merging, open a test pull request with a planted bug and planted rule violations; verify that both kinds are reported, a summary is posted, and a later push does not start a second review, but a `/review` comment does (done in pull request 8 after pull request 7 was merged)

## Workflow follow-up

- Archive the change with `/opsx:archive` once 3.1 is done.
