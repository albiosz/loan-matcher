# pull-request-review Specification

## Purpose

Defines the automatic review of pull requests: which ones are reviewed, what the review may do, and how its credentials are handled.

## Requirements

### Requirement: Automatic review of pull requests
Each pull request from a branch of this repository SHALL be reviewed automatically once it is open and not a draft, using a published, maintained review tool rather than a review prompt kept in this repository. The tool MAY skip changes it judges trivial and pull requests it has already commented on.

#### Scenario: Pull request opened
- **WHEN** a non-trivial pull request is opened from a branch of this repository
- **THEN** a review runs without anyone starting it and its result is posted on the pull request

#### Scenario: Nothing found
- **WHEN** the review finds no issues
- **THEN** a comment on the pull request says so

#### Scenario: Draft
- **WHEN** a pull request is a draft
- **THEN** it is not reviewed until it is marked ready for review

#### Scenario: Pull request from a fork
- **WHEN** a pull request comes from a fork
- **THEN** no review runs and no secret is exposed to it

#### Scenario: Run ends without a comment
- **WHEN** a review run ends and the pull request has no comment from the reviewer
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
