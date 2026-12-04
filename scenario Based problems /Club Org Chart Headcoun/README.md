## Scenario
Clubs are organised as a pyramid: a President manages leads, who manage team members. The administration wants the headcount under any person.

## Problem Statement
Write a **recursive** function `count_team_headcount(node)` that returns the number of people in a node's branch, including the node itself.

## Concepts Used
- Recursion
- Nested dictionaries and lists
- Accumulating with a loop

## Input
A nested dictionary: `{"name": ..., "sub_teams": [ ...same structure... ]}`

## Output
An integer headcount.

## Sample
```
count_team_headcount(CLUB_ORG_CHART)
-> Total Club Headcount: 6
   (Aarav 1 + Priya's branch 3 + Karthik's branch 2)
```

## Key Points / Clues
- **Base case:** a leader with no sub-teams returns 1 (the loop simply adds nothing).
- **Recursive step:** 1 (this person) + the sum of the headcounts of each sub-team.
- Start `total` at 1, not 0, so the current person is counted.
