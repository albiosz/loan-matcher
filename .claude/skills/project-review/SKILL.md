---
name: project-review
description: Review a pull request, branch or local changes in loan-matcher. Runs Claude Code's built-in /code-review for bugs, then checks the project's own rules (OpenSpec specs, notebooks, data privacy, data leakage). Use for any review in this repository, and in CI for pull requests.
argument-hint: "[PR number | branch range] [--comment]"
allowed-tools: Skill(code-review), Skill(code-review *), Read, Grep, Glob, Bash(git diff *), Bash(git log *), Bash(gh pr view *), Bash(gh pr diff *), Bash(gh pr comment *), Bash(gh api --paginate repos/albiosz/loan-matcher/pulls/*/comments), mcp__github_inline_comment__create_inline_comment
---

# Project review

Review target and flags: `$ARGUMENTS`

The target is a pull request number, a range such as `main...my-branch`, or empty for the current branch against `main` plus uncommitted changes. Only post to GitHub when `--comment` is given. Never approve, merge, push or edit files.

## 1. Find bugs with the built-in review

Invoke the built-in `code-review` skill with the Skill tool, passing `medium` and the target. Do not pass `--comment` or `--fix`: this skill posts everything together in step 4. Wait for its findings before you continue.

If the skill is unavailable or fails, review the diff for bugs yourself and say so in the summary.

## 2. Check the project's rules

Read the diff, then the rules that apply to it. The specs are the source of truth; if this list and a spec disagree, the spec wins.

- Always: `openspec/specs/project-layout/spec.md`
- For each changed file: the spec in `openspec/specs/` that covers it, if any
- If the diff touches `openspec/changes/<name>/`: that change's proposal, specs and tasks. A rule changed by an active change in the same diff counts in its new form.

Then check what the diff adds or changes:

**Structure**
- A new notebook uses the next free `NN_` number and is listed in `notebooks/README.md`.
- Files in `notebooks/examples/` are not modified in place.
- New folders, decision records and journal entries follow the layout and naming rules.
- A change to structure or conventions comes with an OpenSpec change.
- A change that adds or alters a decision, data, a model, a result or a lesson that a grading criterion in `docs/project/requirements.md` asks about also updates `docs/report.md`, with the reason for any choice.
- Everything is written in English.

**Notebooks**
- No committed outputs or execution counts.
- Starts with a short goal and ends with a short conclusion.
- Runs top to bottom from a clean kernel: no undefined names, hidden state or manual steps.

**Data and privacy**
- No dataset, real customer record, identifier or credential is committed.
- Notebooks that read lead data show aggregates, not individual rows.
- Columns match `docs/data/data-dictionary.md`.

**Modeling**
- No leakage: features are known at prediction time, the target and anything derived from it are not inputs, and preprocessing is fitted on training data only.
- Train and test data are split by time, not at random.
- Metrics suit a rare target; plain accuracy alone is not evidence of a good model.
- Scores on synthetic data are presented as a pipeline check, never as expected real performance.

## 3. Keep only findings that hold

Check every finding from steps 1 and 2 against the actual files. Drop it if it:
- is not caused by this diff,
- is a matter of taste, or
- cannot be backed by a concrete failure or by a rule you can quote with its file.

Merge duplicates. Order: bugs, leakage and privacy first, then broken project rules.

## 4. Report

Without `--comment`, list the findings in your reply as `file:line`, the problem, and the fix.

With `--comment`:
1. Read Claude's earlier inline comments with `gh api --paginate repos/albiosz/loan-matcher/pulls/<number>/comments`. Do not post a finding again that is already there; if it still applies, list it in the summary as still open.
2. Post one inline comment per finding with `mcp__github_inline_comment__create_inline_comment` and `confirmed: true`. State the problem, why it matters (for a rule, name its file) and the fix. Add a suggestion block only if it fixes the problem completely. If that tool is not available, put the findings in the summary instead.
3. Always finish with exactly one summary, posted with `gh pr comment <number> --body "..."`, even when there are no findings:

```markdown
## Code review

<"No issues found." or "Found N issues:" with one line each>

Checked: bugs (built-in /code-review) and project rules (<the spec files you read>).
```
