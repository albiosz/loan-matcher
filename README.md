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

After cloning, install the notebook output filter once: see [Stripping outputs](notebooks/README.md#stripping-outputs-nbstripout).

## Pull request reviews

[claude-code-review.yml](.github/workflows/claude-code-review.yml) reviews each pull request with Anthropic's [`code-review`](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/code-review) plugin and comments on the pull request. It only comments: it does not approve, block or change code. Drafts, pull requests from forks and changes it judges trivial are skipped, and a pull request that already has a comment from Claude is not reviewed again.

It needs the [Claude GitHub App](https://github.com/apps/claude) on this repository and an Actions secret named `CLAUDE_CODE_OAUTH_TOKEN`, created with `claude setup-token`. Reviews count toward the usage limits of that Claude subscription. Never commit the token.

## Language

All code, documents and notes are written in English.
