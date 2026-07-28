def rotate(arr: list[int]) -> None:
    last = arr.pop()
    arr.insert(0, last)

def array_rotation_detector(arr1: list, arr2: list) -> bool:
    if len(arr1) != len(arr2):
        return False
        
    for _ in range(len(arr1)):
        if arr1 == arr2:
            return True
        rotate(arr2)

    return False
