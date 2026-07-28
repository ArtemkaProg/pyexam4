def palindrome_partitioner(s: str) -> int:
    def is_palindrome(sub: str) -> bool:
        return sub == sub[::-1]

    def min_cuts(sub: str) -> int:
        if is_palindrome(sub):
            return 0
        best = len(sub) - 1
        for i in range(1, len(sub)):
            if is_palindrome(sub[:i]):
                best = min(best, 1 + min_cuts(sub[i:]))
        return best

    return min_cuts(s)
