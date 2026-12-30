# pull-request-review Specification

## Purpose

Defines how pull requests are reviewed: the review skill and what it checks, when it runs (automatically, on request with `/review`, or locally), what it may do, and how its credentials are handled.

## Requirements

### Requirement: Automatic review of pull requests
Each pull request from a branch of this repository SHALL be reviewed automatically once it is open and not a draft, using the review skill kept in this repository. A completed review SHALL end with a summary comment. A pull request that already has such a summary SHALL NOT be reviewed again automatically.

#### Scenario: Pull request opened
- **WHEN** a pull request is opened from a branch of this repository
- **THEN** a review runs without anyone starting it and its result is posted on the pull request

#### Scenario: Nothing found
- **WHEN** the review finds no issues
- **THEN** the summary comment says so

#### Scenario: Push after a review
- **WHEN** commits are pushed to a pull request that already has a review summary
- **THEN** no further review runs automatically

#### Scenario: Draft
- **WHEN** a pull request is a draft
- **THEN** it is not reviewed until it is marked ready for review or a review is requested

#### Scenario: Pull request from a fork
- **WHEN** a pull request comes from a fork
- **THEN** no review runs and no secret is exposed to it

#### Scenario: Run ends without a comment
- **WHEN** a review run ends and the pull request has no review summary
- **THEN** the run shows a warning that no review was posted

### Requirement: Reviews only comment
The automatic review MUST NOT approve, merge or block a pull request, and MUST NOT change code.

#### Scenario: Issues found
- **WHEN** the review finds issues
- **THEN** they appear as comments and the decision to merge stays with the maintainer

### Requirement: Review credentials stay out of the repository
Credentials for the review MUST be stored as GitHub Actions secrets and MUST NOT be committed. `README.md` SHALL document which secret and which GitHub App the review needs.

#### Scenario: Setting up the review
- **WHEN** a maintainer reads the pull request review section in `README.md`
- **THEN** it names the required GitHub App, the secret and how to create it

### Requirement: Review on request
A maintainer SHALL be able to start a review of an open pull request by commenting `/review` on it, even if it was reviewed before or is a draft. The request SHALL get a visible sign that the review started, and one if it ended without a result.

#### Scenario: New review after changes
- **WHEN** a maintainer comments `/review` on a pull request that was already reviewed
- **THEN** a new review of its current state runs and posts a new summary, without repeating inline comments that are already there

#### Scenario: Other people
- **WHEN** someone who is not an owner, member or collaborator comments `/review`
- **THEN** no review runs

#### Scenario: Requested review fails
- **WHEN** a requested review ends without posting a summary
- **THEN** the `/review` comment gets a reaction that shows it

### Requirement: Review skill extends the built-in review
The repository SHALL contain a review skill that uses Claude Code's built-in code review to find bugs and additionally checks the rules in `openspec/specs/`, the notebook conventions, data privacy and modeling mistakes such as data leakage. Findings that break a project rule SHALL name the file that contains the rule. Where the skill and a spec disagree, the spec SHALL take precedence.

#### Scenario: Bug in a notebook
- **WHEN** a change adds a cell that uses an undefined name
- **THEN** the review reports it

#### Scenario: Broken project rule
- **WHEN** a change adds a notebook that is missing from `notebooks/README.md`
- **THEN** the review reports it and names the rule's file

#### Scenario: Data leakage
- **WHEN** a change uses a feature that is not known at prediction time as a model input
- **THEN** the review reports it

### Requirement: Review can be run locally
The review skill SHALL also run in a local Claude Code session on the current branch or a given pull request, and SHALL post to GitHub only when explicitly told to.

#### Scenario: Local run without posting
- **WHEN** the skill is run locally without the option to comment
- **THEN** the findings appear in the session and nothing is posted on GitHub
