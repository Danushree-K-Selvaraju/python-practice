## Scenario
After a match, each player's matchmaking rating (MMR) changes based on the result and their KDA, and their rank title is updated.

## Problem Statement
Write `calculate_kda`, `update_player_mmr` and `get_mvp_player`.

## Concepts Used
- Nested dictionaries
- List of dictionaries
- In-place update of a dictionary
- `if/elif/else` rank ladder
- Avoiding division by zero

## Input
- `player_profiles` (dict): `player_id -> {gamer_tag, current_mmr, rank}`
- `match_scoreboard` (list of dicts): `player_id`, `kills`, `deaths`, `assists`, `won_match`

## Output
- `calculate_kda`: float rounded to 2 decimals
- `update_player_mmr`: updates profiles in place, returns `{gamer_tag: mmr_change}`
- `get_mvp_player`: the player with the highest KDA

## Sample
```
Blaze  1190 Gold   won,  K12 D3 A4  (KDA 5.33)  -> +15 +10 = +25  -> 1215 Diamond
Ghost  1005 Gold   lost, K5  D0 A1  (KDA 6.0)   -> -15 +10 = -5   -> 1000 Gold
Nova    995 Silver lost, K2  D8 A3  (KDA 0.63)  -> -15       = -15  ->  980 Silver

update_player_mmr(...) -> {'Blaze': 25, 'Ghost': -5, 'Nova': -15}
get_mvp_player(...)    -> ('Ghost', 6.0)
```

## Key Points / Clues
- KDA = (kills + assists) / max(1, deaths).
- MMR change: win +15, loss -15, and **+10** extra if KDA >= 3.0.
- Rank is decided from the **new** MMR: >= 1200 Diamond, 1000-1199 Gold, below 1000 Silver.
- Editing `player_profiles[id]` changes the caller's data because it is the same dictionary object.
