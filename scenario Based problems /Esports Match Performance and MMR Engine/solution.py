def calculate_kda(kills, deaths, assists):
    return round((kills + assists) / max(1, deaths), 2)

def update_player_mmr(player_profiles, match_scoreboard):
    summary = {}
    for rec in match_scoreboard:
        p = player_profiles[rec["player_id"]]
        change = 15 if rec["won_match"] else -15
        if calculate_kda(rec["kills"], rec["deaths"], rec["assists"]) >= 3.0:
            change += 10
        p["current_mmr"] += change
        if p["current_mmr"] >= 1200:
            p["rank"] = "Diamond"
        elif p["current_mmr"] >= 1000:
            p["rank"] = "Gold"
        else:
            p["rank"] = "Silver"
        summary[p["gamer_tag"]] = change
    return summary

def get_mvp_player(match_scoreboard, player_profiles):
    best_kda, best_id = -1, None
    for rec in match_scoreboard:
        k = calculate_kda(rec["kills"], rec["deaths"], rec["assists"])
        if k > best_kda:
            best_kda, best_id = k, rec["player_id"]
    return player_profiles[best_id]["gamer_tag"], best_kda
