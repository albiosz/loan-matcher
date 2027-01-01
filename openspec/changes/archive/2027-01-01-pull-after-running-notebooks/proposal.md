# Proposal

## Why

After running a notebook, `git status` lists it as modified although only outputs changed, and `git pull` refuses to update it. Git compares the file size before it applies the `nbstripout` filter, so it reports a change that the filter would remove.

## What Changes

- Add `merge.autoStash` and `rebase.autoStash` to the one-time setup in `notebooks/README.md`.
- Explain there what a pull does to local edits and outputs, and how to keep the outputs.

Alternative: run `git add` on the notebooks before each pull. It keeps more outputs but has to be remembered every time, so it is documented as an option.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `project-layout`: adds the requirement that notebooks with only changed outputs do not block a pull.

## Impact

- `notebooks/README.md`; each existing clone needs the two `git config` commands once
