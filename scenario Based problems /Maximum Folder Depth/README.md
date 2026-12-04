
## Problem Statement
Write a **recursive** function `get_folder_depth(folder)` that returns the maximum number of nested sub-folder levels below the given folder.

## Concepts Used
- Recursion
- Finding a maximum
- Nested dictionaries

## Input
A nested dictionary: `{"name": ..., "sub_folders": [ ...same structure... ]}`

## Output
An integer depth.

## Sample
```
get_folder_depth(DRIVE_STRUCTURE)
-> Maximum Folder Depth: 3   (Root > Documents > Python_Labs > Week_1)

Trace: Week_1 = 0, Python_Labs = 1, Documents = 2, Downloads = 0, Root = 1 + max(2, 0) = 3
```

## Key Points / Clues
- **Base case:** a folder with no sub-folders has depth 0.
- **Recursive step:** depth = 1 + the **maximum** depth among its children.
- Use the **maximum**, not the sum. Adding the children's depths together is the common mistake.
- Keep a `deepest` variable and compare each child's `1 + depth`.
