def build_breadcrumb(category_id, category_registry):
    if category_id is None or category_id not in category_registry:
        return []                                     # base case
    parent_id = category_registry[category_id]["parent"]
    return build_breadcrumb(parent_id, category_registry) + [category_registry[category_id]["name"]]

R1 = {"CAT_GAMING_LAPTOPS": {"name": "Gaming Laptops", "parent": "CAT_LAPTOPS"},
      "CAT_LAPTOPS": {"name": "Laptops & Computers", "parent": "CAT_ELECTRONICS"},
      "CAT_ELECTRONICS": {"name": "Electronics", "parent": None}}
print("Generated Breadcrumb:", " > ".join(build_breadcrumb("CAT_GAMING_LAPTOPS", R1)))
