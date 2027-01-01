# Proposed Constraints

Draft constraints that wait for the User's approval. They are not rules: no session
reads this folder at start, and no agent applies a file here. Until the User approves a
draft, the rule it describes stays where it was before (for example the host memory).

## Lifecycle

- A draft uses the [constraint template](../templates/constraint.md) with
  `STATUS: proposed`, and its INDEX entry sits under "Proposed, not applied".
- The User approves a draft by moving its file to
  [project-constraints/](../project-constraints/README.md) when they need the rule, or by
  asking an agent to move it there or to [harness-constraints/](../harness-constraints/README.md).
  The draft can wait here with no open record and no reminder.
- The first session that finds a moved draft applies it, sets `STATUS: active` and moves its
  INDEX entry, keeping its ID, creation date and file name.
- On rejection: delete the file and its INDEX entry, and say so in the record that
  proposed it.
- Only the User approves or rejects a draft; an agent proposes, through
  `improve-harness` with its record.

[Harness Index](../INDEX.md)
