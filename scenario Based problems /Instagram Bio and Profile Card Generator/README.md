## Scenario
A profile card has mandatory fields, any number of bio tags, an optional verified flag and any number of social links.

## Problem Statement
Write `create_profile_card(username, fullname, *hashtags, verified=False, **custom_links)` that returns a profile dictionary, then print a few cards.

## Concepts Used
- `*args` (tuple)
- `**kwargs` (dictionary)
- Keyword-only default parameter
- Building and returning a dictionary
- f-strings

## Input
- `username`, `fullname`: required
- `*hashtags`: any number of tags such as `"#coder"`
- `verified`: optional, default `False`
- `**custom_links`: e.g. `github="arjun_dev"`

## Output
A dictionary with keys: `handle`, `name`, `is_verified`, `interests`, `social_links`.

## Sample
```
create_profile_card("arjun_k", "Arjun Kumar", "#coder", "#gamer",
                    verified=True, github="arjun_dev", linkedin="arjun-kumar")
-> {'handle': '@arjun_k', 'name': 'Arjun Kumar', 'is_verified': True,
    'interests': ['#coder', '#gamer'],
    'social_links': ['github: arjun_dev', 'linkedin: arjun-kumar']}

create_profile_card("meera", "Meera S")
-> {'handle': '@meera', 'name': 'Meera S', 'is_verified': False,
    'interests': [], 'social_links': []}
```

## Key Points / Clues
- `*hashtags` arrives as a **tuple**; convert it with `list()` for the `interests` field.
- `**custom_links` arrives as a **dictionary**; loop over it to build the formatted link strings.
- `verified` comes after `*hashtags`, so it must be passed **by name** (`verified=True`).
- Test with no extras to confirm empty lists are handled.
