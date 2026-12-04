def count_team_headcount(node):
    total = 1                                   # this person
    for sub in node["sub_teams"]:
        total += count_team_headcount(sub)      # + everyone below
    return total
