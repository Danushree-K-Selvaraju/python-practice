def count_total_tracks(folder):
    total = len(folder["tracks"])
    for sub in folder["sub_playlists"]:
        total += count_total_tracks(sub)
    return total
