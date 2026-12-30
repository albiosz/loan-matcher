# Agent guide: loan-matcher

Deep Learning course project (solo): predict whether a loan lead converts (its commission is received). The notebooks are the main deliverable.

This repository uses OpenSpec. Everything about structure and conventions is defined there:

- `openspec/specs/`: source of truth for the repository layout and conventions (start with `project-layout`).
- `openspec/changes/`: work in flight. Read the active change before editing related files.

To change the structure or conventions, use the `/opsx:*` commands instead of editing files ad hoc, so the specs stay accurate.

## Before committing notebooks

Notebook outputs must not be committed. The `nbstripout` git filter removes them, but it is installed per clone, so a fresh clone (including a cloud session) does not have it. Check first:

```bash
git config --get filter.nbstripout.clean
```

If this prints nothing, create `.venv` if it is missing and follow [Stripping outputs](notebooks/README.md#stripping-outputs-nbstripout) before staging any `*.ipynb`.
