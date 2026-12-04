## Scenario
Playlist folders can contain tracks and other playlist folders to any depth. We want the total number of playable tracks.

## Problem Statement
Write a **recursive** function `count_total_tracks(folder)` that counts every track in a folder and all its sub-playlists.

## Concepts Used
- Recursion
- Nested dictionaries
- `len()` of a list

## Input
A nested dictionary: `{"title": ..., "tracks": [...], "sub_playlists": [ ...same structure... ]}`

## Output
An integer track count.

## Sample
```
count_total_tracks(SPOTIFY_LIBRARY)
-> Total Playable Tracks: 5
   (2 in the hub + 1 in Late Night Coding + 2 in Lo-Fi Beats)
```

## Key Points / Clues
- Count the tracks at the **current level** with `len(folder["tracks"])`.
- Then add the recursive count of every entry in `sub_playlists`.
- **Base case:** a folder with no tracks and no sub-playlists contributes 0 automatically.
