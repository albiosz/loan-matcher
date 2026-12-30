# 002 Only features known at prediction time

## Context

A lead is scored before its outcome is known. A field that is filled in or corrected later would leak the outcome and make scores look better than they can be in use. The repository does not say when each field is recorded.

## Decision

Models use only features that were known at prediction time (`prediction_at`).

## Consequence

- Before a field is used as a feature, it must be clear when it is recorded. Nobody has confirmed this for the application fields yet, so it must be checked on the real data.
- Identifiers and the target are never features.
