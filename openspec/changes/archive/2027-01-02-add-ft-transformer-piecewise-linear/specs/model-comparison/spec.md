# model-comparison Delta

## ADDED Requirements

### Requirement: Combined changes are separated
A notebook that combines two changes which were tested alone before, such as an encoding and a network design, SHALL show all four combinations in one table, trained with the same split, seeds and training settings.

#### Scenario: Where does a gain come from
- **WHEN** a reader looks at the table
- **THEN** it shows the score without either change, with each change alone and with both, each over the same seeds
