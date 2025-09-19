# link : https://app.codility.com/c/run/training852SBZ-Q9N/
# Answer:

def solution(S):
    n = len(S)
    if n < 2:
        return 0

    d1 = [0] * n
    l = 0
    r = -1
    for i in range(n):
        k = 1 if i > r else min(d1[l + r - i], r - i + 1)
        while i - k >= 0 and i + k < n and S[i - k] == S[i + k]:
            k += 1
        d1[i] = k
        if i + k - 1 > r:
            l, r = i - k + 1, i + k - 1

    d2 = [0] * n
    l = 0
    r = -1
    for i in range(n):
        k = 0 if i > r else min(d2[l + r - i + 1], r - i + 1)
        while i - k - 1 >= 0 and i + k < n and S[i - k - 1] == S[i + k]:
            k += 1
        d2[i] = k
        if i + k - 1 > r:
            l, r = i - k, i + k - 1

    result = 0
    for i in range(n):
        result += max(0, d1[i] - 1)  
        result += d2[i]              
        if result > 1_000_000_000:
            return -1

    return result
