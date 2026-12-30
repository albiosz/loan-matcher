# loan-matcher

Deep Learning course project: predict whether a loan lead converts (is deducted) within 30 days, based on application data such as loan details, income, existing credit and employment.

The notebooks are the main result.

## Structure

| Folder | Contents |
|---|---|
| [notebooks/](notebooks/) | Numbered notebooks (the actual work) and course `examples/` |
| [data/](data/) | Datasets, not committed to git (see its README) |
| [docs/](docs/) | Project brief, data dictionary, journal, decisions, presentations, references |
| [openspec/](openspec/) | Planning artifacts for changes to this project |
| [.github/](.github/) | GitHub Actions workflows (automatic pull request reviews) |
| [AGENTS.md](AGENTS.md) | Structure and conventions for AI agents (imported by `CLAUDE.md`) |

Start with [docs/README.md](docs/README.md) for a map of the documentation.

## Setup

Notebook outputs are stripped on commit by [`nbstripout`](https://github.com/kynan/nbstripout), a git filter that is not part of the clone. Install it once after cloning, and again if you move or recreate `.venv`: see [Stripping outputs](notebooks/README.md#stripping-outputs-nbstripout).

## Pull request reviews

The skill [`/project-review`](.claude/skills/project-review/SKILL.md) extends Claude Code's built-in `/code-review`: it looks for bugs and then checks this project's own rules, such as the specs, notebook conventions, data privacy and data leakage. Change the rules in that file.

- **On GitHub:** [claude-code-review.yml](.github/workflows/claude-code-review.yml) runs it once for each pull request and posts comments. It does not approve, block or change code. Drafts are skipped until they are ready, and pull requests from forks are never reviewed.
- **On request:** comment `/review` on an open pull request, for example after new commits. This also works on drafts. Claude reacts with 👀 when the review starts and with 😕 if it ended without a result. Only maintainers of the repository can do this.
- **Locally:** run `/project-review` in Claude Code for the current branch, or `/project-review 12` for pull request 12. Add `--comment` to post the result there.

The GitHub review uses the skill from `main`, so changes to the skill apply after they are merged. It needs the [Claude GitHub App](https://github.com/apps/claude) on this repository and an Actions secret named `CLAUDE_CODE_OAUTH_TOKEN`, created with `claude setup-token`. Reviews count toward the usage limits of that Claude subscription. Never commit the token.

## Language

All code, documents and notes are written in English.
