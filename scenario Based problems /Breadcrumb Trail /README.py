## Scenario
Shopping sites show a path such as `Electronics > Laptops & Computers > Gaming Laptops`. Each category only knows its parent.

## Problem Statement
Write a **recursive** function `build_breadcrumb(category_id, category_registry)` that returns the list of names from the root down to the category.

## Concepts Used
- Recursion (base case + recursive step)
- Dictionary lookup
- List concatenation
- `" > ".join()`

## Input
- `category_id` (str)
- `category_registry` (dict): `id -> {"name": ..., "parent": id or None}`

## Output
A list of category names from the root to the given category; `[]` for an unknown id.

## Sample
```
build_breadcrumb("CAT_GAMING_LAPTOPS", R1)
  -> Electronics > Laptops & Computers > Gaming Laptops

build_breadcrumb("CAT_MECHANICAL_KEYBOARDS", R2)
  -> Electronics & Gadgets > Computer Accessories > Mechanical Keyboards

build_breadcrumb("NOPE", R1) -> []
```

## Key Points / Clues
- **Base case:** `category_id` is `None` or not in the registry -> return `[]`.
- **Recursive step:** get the parent id, call the function on it, then add the current name at the **end** of the result.
- Call trace: `GAMING` -> `LAPTOPS` -> `ELECTRONICS` -> `None` (returns `[]`), then names are added while unwinding, so the root ends up first.
- Adding the current name *before* the recursive result gives the path in reverse.
