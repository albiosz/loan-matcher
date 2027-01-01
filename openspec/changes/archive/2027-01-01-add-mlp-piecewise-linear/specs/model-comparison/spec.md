# Spec Delta

## ADDED Requirements

### Requirement: Bins of encoded numbers come from training only
When numbers are split into bins for a network, the bin edges SHALL be learned from the training part only and without the target.

#### Scenario: Validation data changes
- **WHEN** the values in the validation part change
- **THEN** the bin edges stay the same

#### Scenario: Value outside the training range
- **WHEN** a lead has a number below or above every training value
- **THEN** the network still gives a probability

### Requirement: Effect of an encoding is isolated
A notebook that claims an effect of an encoding SHALL compare networks that differ only in the encoding, with the same seeds, and SHALL report the scores of every setting that was tried.

#### Scenario: Encoding compared with the plain network
- **WHEN** a reader looks at the comparison
- **THEN** it shows the scores of both networks over the same seeds and whether the gain is larger than the variation between seeds

### Requirement: Networks share one implementation
Network classes, their input preparation and the training loop that several notebooks use SHALL be implemented once, in a shared module next to the notebooks.

#### Scenario: Two notebooks train the same network
- **WHEN** both use the same seed and settings on the same computer
- **THEN** both get the same probabilities
