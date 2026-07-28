def sliding_window_maximium(nums: list[int], k: int) -> list[int]:
    if not nums or k <= 0:
        return []
    
    maximums = []
    for i in range(len(nums) - (k - 1)):
        maximums.append(max(nums[i:i+k]))
    return maximums
