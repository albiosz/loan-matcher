# Proposal

## Why

The course grades a project report. What it needs is spread over decisions, journal, specs and notebooks, so writing it would mean going through everything again and deciding what matters.

## What Changes

- Add `docs/report.md`: the material that is relevant for the report, ordered by the grading criteria. It is a collection of notes, not the report itself.
- Fill in the grading criteria in `docs/project/requirements.md`.
- Add a rule to `AGENTS.md` to update `docs/report.md` together with the work it describes, without being asked.
- Back the rule up: planned changes get a task for it (`openspec/config.yaml`), and the pull request review reports a missing update (`project-review` skill).

Out of scope: writing the report or the presentation.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `project-layout`: `docs/report.md` exists, and has rules for its content and upkeep.

## Impact

- `docs/report.md` (new), `docs/project/requirements.md`, `docs/README.md`, `AGENTS.md`
- `openspec/config.yaml`, `.claude/skills/project-review/SKILL.md`
