def list_intersection_finder(lists: list[list[int]]) -> list[int]:
    if not lists:
        return []
        
    common = []
    for num in range(lists[0]):
        if all(num in lst for lst in lists):
            if num not in common:
                common.append(num)
            
    return common
