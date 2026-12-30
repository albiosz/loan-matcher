# 002 Only features known at prediction time

Date: 2026-12-30

## Context

A lead is scored before its outcome is known. A field that is filled in or corrected later would leak the outcome and make scores look better than they can be in use. The repository does not say when each field is recorded.

## Decision

Models use only features that were known at prediction time (`prediction_at`).

## Consequence

- The data dictionary records for each field whether it is known at prediction time: `yes`, `no` or `assumed`.
- The application fields start as `assumed`, because nobody has confirmed when the company records them. They must be confirmed on the real data.
- Identifiers, the target, the commission date and the observation date are never features.
