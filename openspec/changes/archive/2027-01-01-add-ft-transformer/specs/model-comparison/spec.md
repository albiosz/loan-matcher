# Spec Delta

## ADDED Requirements

### Requirement: Effect of a network design is isolated
A notebook that compares two network designs SHALL train both with the same inputs, split, seeds, optimizer settings and early stopping, and SHALL report the number of weights and the training time of each. The size of a new network and the criterion for calling it better SHALL be stated before its first run.

#### Scenario: New design compared with an earlier network
- **WHEN** a reader looks at the comparison
- **THEN** it shows the scores of both networks over the same seeds, their weights and training times, and whether the gain is larger than the variation between seeds

#### Scenario: Other sizes are tried
- **WHEN** other sizes of the new network are trained as well
- **THEN** all their scores are reported, and the comparison still uses the size stated before the first run
