def get_folder_depth(folder):
    deepest = 0
    for sub in folder["sub_folders"]:
        d = 1 + get_folder_depth(sub)
        if d > deepest:
            deepest = d
    return deepest
