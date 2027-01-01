# project-layout Specification

## Purpose

Defines the repository layout and conventions of the loan-matcher project so that people and agents know where each kind of material belongs and keep following the same patterns.

## Requirements

### Requirement: Top-level layout
The repository SHALL contain the top-level folders `notebooks/`, `data/`, `docs/`, `openspec/` and `.github/`, where `.github/` holds only GitHub configuration such as workflows. Adding another top-level folder MUST be accompanied by an update to this spec and to `README.md`.

#### Scenario: New top-level folder proposed
- **WHEN** a change adds a top-level folder
- **THEN** the change updates this spec and `README.md` to include it

#### Scenario: Looking for automation
- **WHEN** a reader looks for the GitHub Actions workflows
- **THEN** they are in `.github/workflows/`

### Requirement: Numbered notebooks
Project notebooks SHALL live in `notebooks/` and be named `NN_name.ipynb`, numbered in run order, and each SHALL be listed in `notebooks/README.md`.

#### Scenario: New notebook added
- **WHEN** a notebook is added to `notebooks/`
- **THEN** its name starts with the next free two-digit number and it appears in the `notebooks/README.md` index

### Requirement: Course examples are read-only
Course examples SHALL be kept in `notebooks/examples/` and MUST NOT be modified in place; a copy is made to a numbered notebook before any changes.

#### Scenario: Modifying an example
- **WHEN** an example needs changes
- **THEN** it is copied to `notebooks/NN_name.ipynb` and the copy is edited

### Requirement: Data is never committed
Datasets MUST NOT be committed to git. `data/` SHALL be git-ignored except for `data/README.md` and `data/.gitkeep`, and `data/README.md` SHALL document how to obtain the data.

#### Scenario: Dataset file placed in data folder
- **WHEN** a dataset file is placed in `data/`
- **THEN** git ignores it

#### Scenario: Data README present
- **WHEN** the repository is cloned
- **THEN** `data/README.md` is present and explains how to obtain the dataset

### Requirement: Documentation layout
`docs/` SHALL contain `project/`, `data/`, `journal/`, `decisions/`, `presentations/` and `references/`. Journal entries SHALL be named `YYYY-MM-DD.md` and decision records `NNN-title.md`. Small PDFs and slides MAY be committed.

#### Scenario: Recording a work session
- **WHEN** a work session is documented
- **THEN** it is written to `docs/journal/YYYY-MM-DD.md` with Did, Learned and Next sections

#### Scenario: Recording a decision
- **WHEN** a model or approach is chosen
- **THEN** a record `docs/decisions/NNN-title.md` states context, decision and consequence

### Requirement: Data dictionary
`docs/data/data-dictionary.md` SHALL list every field of the dataset with its data type and identify the target variable.

#### Scenario: Looking up the target
- **WHEN** a reader opens the data dictionary
- **THEN** `deducted` is marked as the target variable

#### Scenario: Looking up a type
- **WHEN** a reader looks up any field
- **THEN** its type is one of the types explained in the data dictionary

### Requirement: Folder index READMEs
Each project folder (`notebooks/`, `notebooks/examples/`, `data/`, `docs/` and its subfolders) SHALL contain a README or index file stating its purpose, and `docs/README.md` SHALL map all docs subfolders.

#### Scenario: Folder added to docs
- **WHEN** a docs subfolder is added
- **THEN** it has a README and is listed in `docs/README.md`

### Requirement: English language
All code, documents, notes and OpenSpec artifacts SHALL be written in English.

#### Scenario: Writing a new document
- **WHEN** a document or artifact is created
- **THEN** it is written in English

### Requirement: Agent entry point
`AGENTS.md` SHALL point agents to `openspec/specs/` as the source of truth for structure and conventions and to `openspec/changes/` for work in flight, and `CLAUDE.md` SHALL import `AGENTS.md`.

#### Scenario: Agent starts working in the repository
- **WHEN** an agent loads `CLAUDE.md` or `AGENTS.md`
- **THEN** it is directed to `openspec/specs/` and `openspec/changes/` for the layout and conventions

### Requirement: Notebook outputs are not committed
Committed notebooks SHALL NOT contain cell outputs or execution counts. Output stripping SHALL be done with `nbstripout` installed as a git filter in each clone, and `notebooks/README.md` SHALL document the one-time setup and how to verify it.

#### Scenario: Committing a notebook with outputs
- **WHEN** a notebook with cell outputs is committed in a clone where the filter is installed
- **THEN** the committed version contains no outputs or execution counts

#### Scenario: Setting up a fresh clone
- **WHEN** someone clones the repository
- **THEN** `README.md` points to the `notebooks/README.md` section that explains how to install the filter

#### Scenario: Verifying the filter
- **WHEN** a contributor follows the verification step in `notebooks/README.md`
- **THEN** they can tell whether the filter is active in their clone

### Requirement: Pulling after running notebooks
The one-time setup in `notebooks/README.md` SHALL configure each clone so that a notebook with only changed outputs does not block `git pull`, and SHALL explain what happens to local edits and outputs.

#### Scenario: Pull after running a notebook
- **WHEN** a notebook was only run locally and the pull updates the same notebook
- **THEN** the pull succeeds without a manual stash or commit

#### Scenario: Pull with real edits
- **WHEN** a notebook has local edits to its code or text
- **THEN** the pull keeps them, in the notebook or, after a conflict, also in the stash

#### Scenario: Keeping outputs
- **WHEN** a contributor wants to keep local outputs during a pull
- **THEN** `notebooks/README.md` gives the command for it

### Requirement: Report material
`docs/report.md` SHALL collect the material that is relevant for the project report, ordered by the grading criteria in `docs/project/requirements.md`. It SHALL give the reasons behind choices and link to the source of each topic instead of repeating all details. Parts of the project that have not happened yet MUST be marked as open, and results on synthetic data MUST be labeled as such.

#### Scenario: Work that matters for the report
- **WHEN** a change adds or alters a decision, a dataset, a model, a result or a lesson that a grading criterion asks about
- **THEN** the same change updates `docs/report.md`

#### Scenario: Model chosen
- **WHEN** the author chooses a model
- **THEN** the choice, its reason and the alternatives are recorded in `docs/decisions/` and added to `docs/report.md` without a separate request

#### Scenario: Update forgotten
- **WHEN** a pull request changes something a grading criterion asks about but not `docs/report.md`
- **THEN** the pull request review reports it

#### Scenario: Work that does not matter for the report
- **WHEN** a change only affects tooling or wording
- **THEN** `docs/report.md` stays unchanged

#### Scenario: Criterion without any work yet
- **WHEN** nothing has been done for a grading criterion
- **THEN** its section says so and contains no assumed results

#### Scenario: Personal reflection
- **WHEN** a lesson is recorded for the self-reflection
- **THEN** it states what happened, and the author's own opinions are left for the author to write
