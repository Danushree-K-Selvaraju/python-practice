def create_profile_card(username, fullname, *hashtags, verified=False, **custom_links):
    tag_list = list(hashtags)
    formatted_links = []
    for platform in custom_links:
        formatted_links.append(f"{platform}: {custom_links[platform]}")
    return {"handle": f"@{username}", "name": fullname, "is_verified": verified,
            "interests": tag_list, "social_links": formatted_links}

print(create_profile_card("arjun_k", "Arjun Kumar", "#coder", "#gamer", verified=True, github="arjun_dev", linkedin="arjun-kumar"))
print(create_profile_card("meera", "Meera S"))
