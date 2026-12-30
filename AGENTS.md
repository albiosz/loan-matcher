# Agent guide: loan-matcher

Deep Learning course project (solo): predict whether a loan lead converts (its commission is received). The notebooks are the main deliverable.

This repository uses OpenSpec. Everything about structure and conventions is defined there:

- `openspec/specs/`: source of truth for the repository layout and conventions (start with `project-layout`).
- `openspec/changes/`: work in flight. Read the active change before editing related files.

To change the structure or conventions, use the `/opsx:*` commands instead of editing files ad hoc, so the specs stay accurate.

## Keep the report material up to date

`docs/report.md` collects what matters for the graded report. When your work adds or changes a decision, data, a model, a result or a lesson that a [grading criterion](docs/project/requirements.md#grading-criteria) asks about, update it in the same pull request. Do this without being asked: the author should not have to think about it.

- When the author chooses something, such as a model, write a record in `docs/decisions/` with the reason and the alternatives, and add the choice to `docs/report.md`. If the author gave no reason, ask for it once and mark it as open until then.
- Say what was done and why, briefly, and link to the source.
- Replace outdated statements and figures instead of adding to them.
- Never invent results or personal opinions. Label results on synthetic data.

## Before committing notebooks

Notebook outputs must not be committed. The `nbstripout` git filter removes them, but it is installed per clone, so a fresh clone (including a cloud session) does not have it. Check first:

```bash
git config --get filter.nbstripout.clean
```

If this prints nothing, create `.venv` if it is missing and follow [Stripping outputs](notebooks/README.md#stripping-outputs-nbstripout) before staging any `*.ipynb`.
