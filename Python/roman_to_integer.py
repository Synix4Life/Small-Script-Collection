INT_MAX = 2**31 - 1 

VALUES : dict = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}


def solve(roman: str) -> int:
    result : int = 0
    prev : int = INT_MAX
    for c in roman:
        curr : int = VALUES.get(c, 0)
        if prev >= curr:
            result = result + prev if not prev == INT_MAX else result
            prev = curr
        else:
            result = result + curr - prev
            prev = INT_MAX
    return result

print(solve("XVI")) # 15
print(solve("XXXIII")) # 33
print(solve("LXIV")) # 64
print(solve("XLIX")) # 49
