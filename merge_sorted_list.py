def merge_sorted_list(lists: list[list[int]]) -> list[int]:
    merged = []
    for lst in lists:
        if lst:
            merged.extend(lst)
    return sorted(merged)
